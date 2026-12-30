#!/usr/bin/env python3
"""収集済みドキュメントを MCP で引けるようにする (stdio)。

NotebookLM には公開 API が無く、週次ビルドの成果物は手でアップロードするしか
出口が無かった。このサーバーはもうひとつの出口で、Claude から
help.zscaler.com / Zenith Community / Microsoft Learn の収録ぶんを直接検索・
引用できるようにする。無料枠の 50 ソース制限も手作業のアップロードも関係ない。

**ここは薄いアダプタに留めること。** 検索の中身は corpus_search.py にあり、
あちらは依存ライブラリなしで単体テストできる。MCP SDK は版によって API が
変わる (1.x の FastMCP は 2.x で MCPServer に改名された) ので、SDK に触る面を
小さくしておくと、壊れてもここだけで済む。

必要なもの:
    pip install 'mcp>=2'

Claude Code への登録 (.mcp.json か ~/.claude.json):
    {
      "mcpServers": {
        "zscaler-docs": {
          "command": "python3",
          "args": ["/path/to/for_claude/scripts/mcp_zscaler_docs.py"]
        }
      }
    }

動作確認:
    python scripts/mcp_zscaler_docs.py --self-test
"""

from __future__ import annotations

import functools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus_search as cs  # noqa: E402

INSTRUCTIONS = """\
Zscaler と Microsoft Entra のドキュメントを、このリポジトリが収集した本文から
検索する。約 12,700 件。

情報源は3つあり、扱いが違う:
  help      — help.zscaler.com の公式ドキュメント
  community — Zenith Community のユーザー投稿。**Zscaler の公式見解ではない**。
              回答が古いことがあるので、引用するときは必ず投稿日を添え、
              公式ドキュメントと食い違う場合は help を優先すること。
  mslearn   — Microsoft Learn (ja-jp)。機械翻訳を含む。

まず search_docs で探し、本文が必要なら結果の id を get_document に渡す。
収録範囲が知りたいときは corpus_inventory。
"""


def _build_server():
    from mcp.server.mcpserver import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    def guard(fn):
        """SearchError を ToolError に替える。

        SDK は知らない例外を UnexpectedToolError で包み、クライアントには
        「Error executing tool search_docs」としか伝わらない。それでは
        「source に何を渡せばいいのか」が分からず、直しようがない。ToolError は
        メッセージをそのまま届ける。
        """
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            try:
                return fn(*args, **kwargs)
            except cs.SearchError as e:
                raise ToolError(str(e)) from e
        return wrapper

    server = MCPServer(name="zscaler-docs", version="1.0.0", instructions=INSTRUCTIONS)

    @server.tool(
        description=(
            "収集済みの Zscaler / Microsoft Entra ドキュメントを全文検索する。"
            "日本語でも英語でも引ける (部分一致)。"
            '語句として扱いたいときは "..." でくくる。'
        )
    )
    @guard
    def search_docs(query: str, source: str | None = None, category: str | None = None,
                    limit: int = 10) -> dict:
        """検索する。

        Args:
            query: 検索語。空白区切りで複数指定でき、語がそろっているものほど上に来る。
            source: 情報源の絞り込み (help / community / mslearn)。省略すると全部。
            category: カテゴリーの絞り込み (zia, zpa, entra/authentication など)。
            limit: 返す件数 (最大 50)。
        """
        hits = cs.search(query, source=source, category=category, limit=limit)
        return {
            "query": query,
            "terms": cs.parse_query(query),
            "returned": len(hits),
            "results": [h.as_dict() for h in hits],
        }

    @server.tool(
        description="search_docs が返した id を渡して、その記事・投稿の本文を全文取得する。"
    )
    @guard
    def get_document(id: str) -> dict:  # noqa: A002 - MCP 側の引数名に合わせる
        """本文を取る。

        Args:
            id: search_docs の結果に入っている id (例: help:/zia/about-url-filtering)。
        """
        return cs.get_document(id)

    @server.tool(
        description="収録している情報源・カテゴリー・件数を返す。何が引けるかを確かめるときに使う。"
    )
    @guard
    def corpus_inventory() -> dict:
        """収録内容を返す。"""
        return cs.inventory()

    return server


def self_test() -> int:
    """SDK を起動せずに、公開している3つのツールが通ることだけ確かめる。"""
    print("== corpus_inventory ==")
    inv = cs.inventory()
    for s in inv["sources"]:
        print(f"  {s['id']:10} {s['documents']:>6,} 件  {s['megabytes']:>5} MB"
              f"  {'公式' if s['official'] else '非公式'}")
    print(f"  合計 {inv['total_documents']:,} 件")

    print("\n== search_docs ==")
    for query, src in (("url filtering policy", "help"),
                       ("条件付きアクセス", "mslearn"),
                       ("ssl inspection", "community")):
        hits = cs.search(query, source=src, limit=1)
        if not hits:
            print(f"  [FAIL] {src}: '{query}' が 0 件")
            return 1
        print(f"  {src:10} {query!r} -> {hits[0].title[:60]}")

    print("\n== get_document ==")
    doc = cs.get_document(cs.search("about url filtering", source="help", limit=1)[0].id)
    print(f"  {doc['title']} / {len(doc['text']):,} 文字 / {doc['part_file']}")

    print("\n== 想定した失敗 ==")
    for bad in (lambda: cs.search("x", source="nope"),
                lambda: cs.get_document("nope"),
                lambda: cs.search("  ")):
        try:
            bad()
        except cs.SearchError as e:
            print(f"  SearchError: {str(e)[:70]}")
        else:
            print("  [FAIL] エラーになるべきものが通った")
            return 1

    try:
        _build_server()
    except Exception as e:  # noqa: BLE001
        print(f"\n[FAIL] MCP サーバーを組み立てられません: {e}")
        print("  pip install 'mcp>=2'")
        return 1
    print("\n[OK] ツール3つと MCP サーバーの組み立てを確認しました")
    return 0


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()
    _build_server().run("stdio")
    return 0


if __name__ == "__main__":
    sys.exit(main())
