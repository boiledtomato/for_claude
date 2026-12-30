#!/usr/bin/env python3
"""Zscaler リリースノート API を静的 JSON として書き出す。

weekly_release_digest.py が毎週集めている構造化データ (製品 / バージョン /
機能 id / クラウドごとの展開日) は、これまでメールと NotebookLM 用の Markdown に
なるだけで捨てられていた。それを GitHub Pages から配信できる JSON にする。

保存場所は週ファイルそのもので、index / products / feed はそこから組み立て
直す (notebooklm_docs の part ファイルと同じ考え方 — 本文の第二の置き場所を
作らない)。だから --rebuild はネットワークに触れずに走る。

公開するのは「何が・いつ・どのクラウド (または OS) に出たか」と原文への
リンク、それに短い抜粋だけ。本文を全文載せると、notebooklm_docs を Pages から
除外しているのと同じ著作権上の問題が API 側で起きる。--full-text は手元で
全文入りを作るためのもので、生成物をリポジトリにコミットしないこと。
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

API_ROOT = Path("api/v1/releases")
API_VERSION = "1.0"

def _default_site_url() -> str:
    """公開 URL を GITHUB_REPOSITORY から組み立てる。

    所有者名を直書きすると、リポジトリを移した・フォークしたときに feed.json が
    他人の URL を指したまま配信される。CI では常に設定されている。
    """
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    if "/" in repo:
        owner, name = repo.split("/", 1)
        return f"https://{owner}.github.io/{name}"
    return ""


# feed.json の home_page_url / feed_url に入る公開 URL。分からなければ入れない
SITE_URL = (os.environ.get("RELEASE_API_SITE_URL") or _default_site_url()).rstrip("/")

HELP_BASE = "https://help.zscaler.com"

SUMMARY_CHARS = 300   # 抜粋の長さ。全文は載せない
FEED_LIMIT = 50       # feed.json に載せる件数
PRODUCT_LIMIT = 300   # products/<id>.json に載せる件数


# ── 整形 ─────────────────────────────────────────────────────────────────────
def plain_text(html_text: str, limit: int = SUMMARY_CHARS) -> str:
    """HTML を 1 行の平文にして切り詰める。

    weekly_release_digest.plain_text と同じ処理だが、あちらを import すると
    循環参照になる (digest 側がこのモジュールを読み込む) ので持っている。
    """
    t = re.sub(r"<[^>]+>", " ", html_text or "")
    t = re.sub(r"\s+", " ", html.unescape(t)).strip()
    # タグを空白に替えた跡が句読点の前に残る ("… About URL Filtering ." のように)
    t = re.sub(r"\s+([.,;:!?)])", r"\1", t)
    if limit and len(t) > limit:
        t = t[: limit - 1].rstrip() + "…"
    return t


def axis_for(category_label: str) -> str:
    """展開先がクラウドか OS か。ZCC のページだけ OS 別になっている。"""
    return "os" if "OS" in (category_label or "") else "cloud"


def week_id(window) -> str:
    """週の識別子。ISO 週ではなく締め日 (金曜) を使う。

    digest の集計期間は土〜金で ISO 週とずれるので、2026-W52 のような表記は
    嘘になる。締め日そのものなら曖昧さがない。
    """
    return window[1].isoformat()


# ── 1 件分 ───────────────────────────────────────────────────────────────────
def build_entry(item: dict, *, product: str, product_name: str, axis: str,
                url: str, body_markdown: str | None = None) -> dict:
    """digest の item 1 件を API のレコードにする。

    url は呼び出し側 (digest の deep_link) が作ったものを受け取る。深いリンクの
    組み立て規則を二重に持たないため。
    """
    deps = sorted(
        (
            {
                "target": d["category"],
                "target_id": str(d.get("category_id") or ""),
                "date": d["date"],
            }
            for d in item["deployments"]
        ),
        key=lambda d: (d["date"], d["target"]),
    )
    dates = [d["date"] for d in deps]
    entry = {
        "id": f"{item['path']}#{item['id']}",
        "entry_id": str(item["id"]),
        "product": product,
        "product_name": product_name,
        "title": item.get("title") or "",
        "version": item.get("version") or "",
        "kind": item.get("kind") or "",
        "status": item.get("status") or "",
        "status_label": item.get("status_label") or "",
        "axis": axis,
        "targets": sorted({d["target"] for d in deps if d["target"] and d["target"] != "-"}),
        "deployments": deps,
        "first_deployed": dates[0] if dates else "",
        "last_deployed": dates[-1] if dates else "",
        "late": bool(item.get("late")),
        "url": url,
        "source_page": {"path": item["path"], "title": item.get("page_title") or ""},
        "summary": plain_text(item.get("description") or "") or plain_text(item.get("extra") or ""),
    }
    if body_markdown is not None:
        entry["body_markdown"] = body_markdown
    return entry


def collect_entries(services: dict, window, *, deep_link, to_markdown=None,
                    full_text: bool = False) -> list[dict]:
    """digest の services 構造から API レコードの一覧を作る。

    deep_link(path, item, window) と to_markdown(html) は digest 側の関数を
    受け取る (このモジュールから digest を import しないため)。
    """
    axis_by_path = {
        meta["path"]: axis_for(meta.get("category_label", ""))
        for svc in services.values()
        for meta in svc.get("pages", [])
    }
    out: list[dict] = []
    for stem, svc in services.items():
        for item in svc.get("items", []):
            body = None
            if full_text and to_markdown and item.get("description"):
                body = to_markdown(item["description"])
            out.append(
                build_entry(
                    item,
                    product=stem,
                    product_name=svc.get("name", stem),
                    axis=axis_by_path.get(item["path"], "cloud"),
                    url=deep_link(item["path"], item, window),
                    body_markdown=body,
                )
            )
    return out


# ── 文書 ─────────────────────────────────────────────────────────────────────
def _product_totals(entries: list[dict]) -> list[dict]:
    seen: dict[str, dict] = {}
    for e in entries:
        p = seen.setdefault(e["product"], {"id": e["product"], "name": e["product_name"], "total": 0})
        p["total"] += 1
    return list(seen.values())


def week_document(window, entries: list[dict]) -> dict:
    start, end = window
    return {
        "api_version": API_VERSION,
        "week": {"id": week_id(window), "start": start.isoformat(), "end": end.isoformat()},
        "total": len(entries),
        "products": _product_totals(entries),
        "entries": sorted(entries, key=lambda e: (e["last_deployed"], e["product"], e["title"]),
                          reverse=True),
    }


def week_path(window, root: Path = API_ROOT) -> Path:
    return root / "weeks" / f"{week_id(window)}.json"


def load_weeks(root: Path = API_ROOT) -> list[dict]:
    """コミット済みの週ファイルを読む。壊れたファイルは飛ばす。"""
    weeks = []
    for path in sorted((root / "weeks").glob("*.json")):
        try:
            doc = json.loads(path.read_text("utf-8"))
        except (OSError, ValueError) as e:  # noqa: PERF203
            print(f"  [SKIP] {path} — {e}")
            continue
        if isinstance(doc, dict) and isinstance(doc.get("week"), dict):
            weeks.append(doc)
    return sorted(weeks, key=lambda w: w["week"]["end"])


def merge_entries(weeks: list[dict]) -> list[dict]:
    """全週のレコードを id で畳む。

    ひとつの機能は、別のクラウドに展開された週に再登場する。後の週のレコード
    ほど展開先が増えているので、展開先の多いもの (同数なら後の週) を採る。
    """
    best: dict[str, dict] = {}
    for wk in weeks:
        for e in wk.get("entries", []):
            cur = best.get(e["id"])
            if cur is None or len(e.get("deployments", [])) >= len(cur.get("deployments", [])):
                best[e["id"]] = e
    return sorted(best.values(), key=lambda e: (e["last_deployed"], e["product"], e["title"]),
                  reverse=True)


def _product_order(weeks: list[dict]) -> list[str]:
    """新しい週に出てくる順を優先する。

    digest が並べた順 (zia, zpa, zdx, zcc, あとは名前順) がそのまま入っている
    ので、SERVICE_ORDER をこちらに写さずに同じ並びが再現できる。
    """
    order: list[str] = []
    for wk in reversed(weeks):
        for p in wk.get("products", []):
            if p["id"] not in order:
                order.append(p["id"])
    return order


def product_documents(weeks: list[dict]) -> dict[str, dict]:
    merged = merge_entries(weeks)
    names = {e["product"]: e["product_name"] for e in merged}
    docs: dict[str, dict] = {}
    for stem in sorted({e["product"] for e in merged}):
        items = [e for e in merged if e["product"] == stem]
        docs[stem] = {
            "api_version": API_VERSION,
            "product": {"id": stem, "name": names.get(stem, stem)},
            "total": len(items),
            "returned": min(len(items), PRODUCT_LIMIT),
            "last_deployed": items[0]["last_deployed"] if items else "",
            "entries": items[:PRODUCT_LIMIT],
        }
    return docs


def index_document(weeks: list[dict]) -> dict:
    merged = merge_entries(weeks)
    order = _product_order(weeks)
    totals = {p["id"]: p for p in _product_totals(merged)}
    products = []
    for stem in order + sorted(set(totals) - set(order)):
        if stem not in totals:
            continue
        last = max((e["last_deployed"] for e in merged if e["product"] == stem), default="")
        products.append({
            "id": stem,
            "name": totals[stem]["name"],
            "total": totals[stem]["total"],
            "last_deployed": last,
            "path": f"products/{stem}.json",
        })
    return {
        "api_version": API_VERSION,
        "generated": "",
        "title": "Zscaler Release Notes API",
        "description": "Machine-readable Zscaler release notes, per product and per cloud, "
                       "built from help.zscaler.com. Metadata and excerpts only — follow "
                       "each entry's url for the full text.",
        "source": HELP_BASE,
        "license": "Entry text is excerpted from Zscaler documentation and remains theirs; "
                   "this index is a derived work for personal use.",
        "endpoints": {
            "index": "index.json",
            "feed": "feed.json",
            "week": "weeks/{YYYY-MM-DD}.json",
            "product": "products/{product}.json",
        },
        "total_entries": len(merged),
        "weeks": [
            {
                "id": w["week"]["id"],
                "start": w["week"]["start"],
                "end": w["week"]["end"],
                "total": w.get("total", len(w.get("entries", []))),
                "path": f"weeks/{w['week']['id']}.json",
            }
            for w in reversed(weeks)
        ],
        "products": products,
    }


def feed_document(weeks: list[dict]) -> dict:
    items = []
    for e in merge_entries(weeks)[:FEED_LIMIT]:
        tags = [e["product_name"]]
        if e.get("status"):
            tags.append(e["status"])
        tags += e.get("targets", [])
        item = {
            "id": e["id"],
            "url": e["url"],
            "title": f"[{e['product_name']}] {e['title']}",
            "content_text": e.get("summary") or e["title"],
            "tags": tags,
        }
        if e.get("last_deployed"):
            item["date_published"] = f"{e['last_deployed']}T00:00:00Z"
        items.append(item)
    feed = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": "Zscaler Release Notes",
        "description": "Every Zscaler service's release notes, with the date each feature "
                       "reached each cloud.",
        "items": items,
    }
    if SITE_URL:
        feed["home_page_url"] = f"{SITE_URL}/"
        feed["feed_url"] = f"{SITE_URL}/api/v1/releases/feed.json"
    return feed


# ── 書き出し ─────────────────────────────────────────────────────────────────
def write_json(path: Path, payload: dict) -> bool:
    """中身が変わったときだけ書く。戻り値は書いたかどうか。"""
    text = json.dumps(payload, ensure_ascii=False, indent=1) + "\n"
    if path.exists() and path.read_text("utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, "utf-8")
    return True


def write_index(weeks: list[dict], root: Path = API_ROOT) -> bool:
    """index.json を書く。generated 以外に差が無ければ触らない。

    毎週 generated だけが変わるファイルをコミットすると、差分が「何か変わった」
    の役に立たなくなる。
    """
    doc = index_document(weeks)
    path = root / "index.json"
    if path.exists():
        try:
            old = json.loads(path.read_text("utf-8"))
        except (OSError, ValueError):
            old = None
        if isinstance(old, dict):
            if {k: v for k, v in old.items() if k != "generated"} == \
               {k: v for k, v in doc.items() if k != "generated"}:
                return False
    doc["generated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return write_json(path, doc)


def rebuild(root: Path = API_ROOT) -> list[Path]:
    """週ファイルから index / products / feed を作り直す。ネットワーク不要。"""
    weeks = load_weeks(root)
    changed: list[Path] = []

    docs = product_documents(weeks)
    for stem, doc in docs.items():
        path = root / "products" / f"{stem}.json"
        if write_json(path, doc):
            changed.append(path)
    # 消えた製品のファイルは残さない
    for stale in (root / "products").glob("*.json"):
        if stale.stem not in docs:
            stale.unlink()
            changed.append(stale)

    if write_json(root / "feed.json", feed_document(weeks)):
        changed.append(root / "feed.json")
    if write_index(weeks, root):
        changed.append(root / "index.json")
    return changed


def publish(services: dict, window, *, deep_link, to_markdown=None,
            full_text: bool = False, root: Path = API_ROOT) -> list[Path]:
    """その週ぶんを書いてから全体を組み立て直す。digest から呼ばれる入口。"""
    entries = collect_entries(services, window,
                              deep_link=deep_link, to_markdown=to_markdown, full_text=full_text)
    changed: list[Path] = []
    if entries:
        path = week_path(window, root)
        if write_json(path, week_document(window, entries)):
            changed.append(path)
    changed += rebuild(root)
    return changed


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rebuild", action="store_true",
                    help="コミット済みの週ファイルから index / products / feed を作り直す")
    ap.add_argument("--root", default=str(API_ROOT), help=f"出力先 (既定: {API_ROOT})")
    args = ap.parse_args()

    root = Path(args.root)
    if not args.rebuild:
        ap.error("--rebuild を指定してください (週ぶんの書き出しは weekly_release_digest.py から)")

    weeks = load_weeks(root)
    changed = rebuild(root)
    print(f"[REBUILD] 週 {len(weeks)} 件 / 記事 {len(merge_entries(weeks))} 件")
    for path in changed:
        print(f"  [WRITE] {path}")
    if not changed:
        print("  変更なし")
    return 0


if __name__ == "__main__":
    sys.exit(main())
