#!/usr/bin/env python3
"""収集済みドキュメントの全文検索。依存ライブラリなし。

このリポジトリは help.zscaler.com / community.zscaler.com / learn.microsoft.com を
Markdown に落として持っているが、出口が「NotebookLM に手で上げる」しか無かった。
ここはその出口のひとつで、MCP サーバー (mcp_zscaler_docs.py) とコマンドラインの
両方から使う。

インデックスは作らない。part ファイルを毎回走査する:

    EN よくある語     1.33s  (134 ファイル / 110MB のうち 33 を解析)
    JA (MS Learn)     1.26s
    語句              0.54s
    最悪 (全ファイル)  1.36s

インデックスを張れば速くはなるが、(1) 日本語が混ざるので unicode61 トークナイザ
が使えず trigram になって数百MB、(2) 週次ビルドで part ファイルが変わるたびに
作り直しが要り、ずれたときに黙って古い結果を返す。1.4 秒で済むうちは走査のほうが
正しい。速度を測らずにインデックス化しないこと。

使い方:
    python scripts/corpus_search.py "url filtering" --source help --limit 5
    python scripts/corpus_search.py --inventory
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

SNIPPET_CHARS = 300
DEFAULT_LIMIT = 10
MAX_LIMIT = 50


@dataclass(frozen=True)
class Source:
    id: str
    label: str
    glob: str
    marker: str
    official: bool
    note: str = ""
    # カテゴリーがパスの何階層目か (mslearn_docs/<docset>/<category>/)
    category_depth: int = 1


SOURCES: dict[str, Source] = {
    "help": Source(
        id="help",
        label="Zscaler Help (help.zscaler.com)",
        glob="notebooklm_docs/*/*_part*.md",
        marker="ZS-ARTICLE",
        official=True,
    ),
    "community": Source(
        id="community",
        label="Zenith Community (community.zscaler.com)",
        glob="community_docs/*/*_part*.md",
        marker="ZS-POST",
        official=False,
        note="ユーザー投稿であり Zscaler の公式見解ではない。投稿日を確認すること。",
    ),
    "mslearn": Source(
        id="mslearn",
        label="Microsoft Learn (learn.microsoft.com, ja-jp)",
        glob="mslearn_docs/*/*/*_part*.md",
        marker="MSL-PAGE",
        official=True,
        note="Microsoft による機械翻訳を含む日本語ページ。",
        category_depth=2,
    ),
}


class SearchError(ValueError):
    """呼び出し側の指定が誤っている。黙って空の結果を返さないため。"""


# ── クエリ ───────────────────────────────────────────────────────────────────
_PHRASE = re.compile(r'"([^"]+)"')


def parse_query(query: str) -> list[str]:
    """クエリを検索語に分ける。二重引用符でくくった部分はひとつの語として扱う。

    日本語は分かち書きしないので、部分一致でそのまま照合する (トークナイザを
    挟むと「条件付きアクセス」が引けなくなる)。
    """
    terms: list[str] = []
    rest = _PHRASE.sub(lambda m: (terms.append(m.group(1).strip().lower()) or " "), query)
    # 対にならなかった引用符は落とす。残すと '""' が「"" という語」の検索になり、
    # 0 件を「資料が無い」と読み違える
    terms += [t.strip('"') for t in rest.split()]
    terms = [t.lower() for t in terms if t.strip()]
    if not terms:
        raise SearchError("検索語が空です。")
    return terms


# ── part ファイル ────────────────────────────────────────────────────────────
def part_files(source: Source, root: Path = REPO_ROOT) -> list[Path]:
    return sorted(root.glob(source.glob))


def category_of(source: Source, path: Path, root: Path = REPO_ROOT) -> str:
    """part ファイルのパスからカテゴリーを取る。mslearn は <docset>/<category>。"""
    parts = path.relative_to(root).parts
    return "/".join(parts[1 : 1 + source.category_depth])


def categories(source: Source, root: Path = REPO_ROOT) -> list[str]:
    return sorted({category_of(source, p, root) for p in part_files(source, root)})


def _block_re(marker: str) -> re.Pattern[str]:
    return re.compile(
        rf"<!-- {re.escape(marker)} (\{{.*?\}}) -->\n(.*?)\n<!-- /{re.escape(marker)} -->",
        re.S,
    )


_META_LINE = re.compile(r"^- ([A-Za-z][A-Za-z ]*?): (.*)$")


def split_block(text: str) -> tuple[str, dict[str, str], str]:
    """ブロックを 見出し / メタ情報 / 本文 に分ける。

    どの part ファイルも「## タイトル」「- Key: value の並び」「空行」「本文」の
    順で書かれている。
    """
    lines = text.split("\n")
    title = ""
    i = 0
    if lines and lines[0].startswith("## "):
        title = lines[0][3:].strip()
        i = 1
    meta: dict[str, str] = {}
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = _META_LINE.match(line)
        if not m:
            break
        meta[m.group(1).strip().lower()] = m.group(2).strip()
        i += 1
    body = "\n".join(lines[i:]).strip()
    return title, meta, body


# ── 採点 ─────────────────────────────────────────────────────────────────────
TITLE_WEIGHT = 3.0
COVERAGE_WEIGHT = 100.0


def score_block(terms: list[str], title: str, meta_text: str, body: str) -> tuple[float, int]:
    """(点数, 当たった語数) を返す。

    語がいくつそろっているかを支配的にする。"zpa app connector" で三語そろった
    記事は、"app" だけが 50 回出てくる記事より常に上に来る。
    """
    title_l, meta_l, body_l = title.lower(), meta_text.lower(), body.lower()
    matched = 0
    weight = 0.0
    for term in terms:
        in_title = title_l.count(term)
        in_meta = meta_l.count(term)
        in_body = body_l.count(term)
        if in_title or in_meta or in_body:
            matched += 1
        weight += TITLE_WEIGHT * in_title + 0.5 * in_meta + math.log1p(in_body)
    return COVERAGE_WEIGHT * matched + weight, matched


def make_snippet(terms: list[str], body: str, title: str, meta: dict[str, str],
                 chars: int = SNIPPET_CHARS) -> str:
    """最初に当たった語のまわりを切り出す。本文に無ければ要約で代用する。"""
    haystack = body or meta.get("summary", "") or title
    low = haystack.lower()
    at = min((p for p in (low.find(t) for t in terms) if p >= 0), default=-1)
    if at < 0:
        text = meta.get("summary", "") or haystack
        snippet = re.sub(r"\s+", " ", text).strip()
        return snippet[:chars] + ("…" if len(snippet) > chars else "")
    start = max(0, at - chars // 3)
    end = min(len(haystack), start + chars)
    snippet = re.sub(r"\s+", " ", haystack[start:end]).strip()
    return ("…" if start > 0 else "") + snippet + ("…" if end < len(haystack) else "")


# ── 検索 ─────────────────────────────────────────────────────────────────────
@dataclass
class Hit:
    id: str
    source: str
    source_label: str
    official: bool
    category: str
    title: str
    url: str
    snippet: str
    score: float
    matched_terms: int
    note: str = ""
    meta: dict[str, str] = field(default_factory=dict)

    def as_dict(self) -> dict:
        out = {
            "id": self.id,
            "source": self.source,
            "source_label": self.source_label,
            "official": self.official,
            "category": self.category,
            "title": self.title,
            "url": self.url,
            "snippet": self.snippet,
            "matched_terms": self.matched_terms,
            "score": round(self.score, 2),
        }
        for key in ("summary", "last modified", "last activity", "article date", "type",
                    "product", "service", "path"):
            if key in self.meta:
                out[key.replace(" ", "_")] = self.meta[key]
        if self.note:
            out["note"] = self.note
        return out


def _absolute_url(source: Source, raw: str) -> str:
    if raw.startswith("http"):
        return raw
    if source.id == "help":
        return f"https://help.zscaler.com{raw}"
    if source.id == "mslearn":
        return f"https://learn.microsoft.com/ja-jp/{raw.lstrip('/')}"
    return raw


def _resolve(source_ids: list[str] | str | None) -> list[Source]:
    if source_ids is None:
        return list(SOURCES.values())
    if isinstance(source_ids, str):
        source_ids = [source_ids]
    chosen = []
    for sid in source_ids:
        if sid not in SOURCES:
            raise SearchError(
                f"source '{sid}' は未定義です。使えるのは: {', '.join(SOURCES)}"
            )
        chosen.append(SOURCES[sid])
    return chosen


def search(query: str, *, source: list[str] | str | None = None,
           category: str | None = None, limit: int = DEFAULT_LIMIT,
           snippet_chars: int = SNIPPET_CHARS, root: Path = REPO_ROOT) -> list[Hit]:
    terms = parse_query(query)
    sources = _resolve(source)
    limit = max(1, min(int(limit), MAX_LIMIT))

    if category is not None:
        known = {c for s in sources for c in categories(s, root)}
        if category not in known:
            raise SearchError(
                f"category '{category}' は見つかりません。"
                f"使えるのは: {', '.join(sorted(known)) or '(なし)'}"
            )

    hits: list[Hit] = []
    for src in sources:
        pattern = _block_re(src.marker)
        for path in part_files(src, root):
            cat = category_of(src, path, root)
            if category is not None and cat != category:
                continue
            text = path.read_text("utf-8", errors="replace")
            # ファイル全体にどの語も無ければ、解析せずに飛ばす (これが効くので速い)
            low = text.lower()
            if not any(t in low for t in terms):
                continue
            for match in pattern.finditer(text):
                try:
                    marker = json.loads(match.group(1))
                except ValueError:
                    marker = {}
                title, meta, body = split_block(match.group(2))
                meta_text = " ".join(meta.values())
                points, matched = score_block(terms, title, meta_text, body)
                if not matched:
                    continue
                raw_url = marker.get("url", "") or meta.get("source", "")
                hits.append(Hit(
                    id=f"{src.id}:{raw_url}",
                    source=src.id,
                    source_label=src.label,
                    official=src.official,
                    category=cat,
                    title=title,
                    url=_absolute_url(src, raw_url),
                    snippet=make_snippet(terms, body, title, meta, snippet_chars),
                    score=points,
                    matched_terms=matched,
                    note=src.note,
                    meta=meta,
                ))
    hits.sort(key=lambda h: (h.score, h.title), reverse=True)
    return hits[:limit]


def get_document(doc_id: str, *, root: Path = REPO_ROOT) -> dict:
    """検索結果の id からブロックの全文を返す。"""
    if ":" not in doc_id:
        raise SearchError("id は '<source>:<url>' の形です。検索結果の id をそのまま渡すこと。")
    sid, raw_url = doc_id.split(":", 1)
    src = _resolve(sid)[0]
    pattern = _block_re(src.marker)
    for path in part_files(src, root):
        text = path.read_text("utf-8", errors="replace")
        if raw_url not in text:
            continue
        for match in pattern.finditer(text):
            try:
                marker = json.loads(match.group(1))
            except ValueError:
                continue
            if marker.get("url") != raw_url:
                continue
            title, meta, body = split_block(match.group(2))
            return {
                "id": doc_id,
                "source": src.id,
                "source_label": src.label,
                "official": src.official,
                "category": category_of(src, path, root),
                "title": title,
                "url": _absolute_url(src, raw_url),
                "metadata": meta,
                "text": body,
                "part_file": str(path.relative_to(root)),
                **({"note": src.note} if src.note else {}),
            }
    raise SearchError(f"id '{doc_id}' に当たるものがありません。")


def inventory(root: Path = REPO_ROOT) -> dict:
    """何がどれだけ入っているか。ブロック数は正規表現を通さず数える (速いので)。"""
    out = {"root": str(root), "sources": []}
    for src in SOURCES.values():
        files = part_files(src, root)
        needle = f"<!-- {src.marker} "
        documents = 0
        by_category: dict[str, dict] = {}
        total_bytes = 0
        for path in files:
            size = path.stat().st_size
            total_bytes += size
            count = path.read_text("utf-8", errors="replace").count(needle)
            documents += count
            cat = by_category.setdefault(category_of(src, path, root),
                                         {"category": "", "files": 0, "documents": 0})
            cat["category"] = category_of(src, path, root)
            cat["files"] += 1
            cat["documents"] += count
        out["sources"].append({
            "id": src.id,
            "label": src.label,
            "official": src.official,
            "files": len(files),
            "documents": documents,
            "megabytes": round(total_bytes / 1_000_000, 1),
            "categories": sorted(by_category.values(),
                                 key=lambda c: c["documents"], reverse=True),
            **({"note": src.note} if src.note else {}),
        })
    out["total_documents"] = sum(s["documents"] for s in out["sources"])
    return out


# ── コマンドライン ───────────────────────────────────────────────────────────
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?", help='検索語。"..." でくくると語句として扱う')
    ap.add_argument("--source", action="append", choices=sorted(SOURCES),
                    help="絞り込む情報源 (複数指定可)")
    ap.add_argument("--category", help="絞り込むカテゴリー (例: zia, entra/authentication)")
    ap.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    ap.add_argument("--json", action="store_true", help="JSON で出す")
    ap.add_argument("--inventory", action="store_true", help="収録内容を表示して終わる")
    args = ap.parse_args()

    if args.inventory:
        inv = inventory()
        if args.json:
            print(json.dumps(inv, ensure_ascii=False, indent=1))
        else:
            for s in inv["sources"]:
                mark = "" if s["official"] else "  ※非公式"
                print(f"{s['label']}{mark}")
                print(f"  {s['documents']:,} 件 / {s['files']} ファイル / {s['megabytes']} MB")
                print("  " + ", ".join(f"{c['category']} {c['documents']}"
                                       for c in s["categories"][:12]))
            print(f"\n合計 {inv['total_documents']:,} 件")
        return 0

    if not args.query:
        ap.error("検索語か --inventory が要ります")
    try:
        hits = search(args.query, source=args.source, category=args.category, limit=args.limit)
    except SearchError as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps([h.as_dict() for h in hits], ensure_ascii=False, indent=1))
        return 0
    if not hits:
        print("該当なし")
        return 0
    for i, h in enumerate(hits, 1):
        flag = "" if h.official else " [非公式]"
        print(f"\n{i}. {h.title}{flag}")
        print(f"   {h.url}")
        print(f"   {h.source} / {h.category} / 語 {h.matched_terms}/{len(parse_query(args.query))}")
        print(f"   {h.snippet}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
