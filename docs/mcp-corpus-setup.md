# 収集済みドキュメントを MCP で引く

このリポジトリが集めている約 12,700 件の本文を、Claude から直接検索・引用できる
ようにする。NotebookLM には公開 API が無く、これまで成果物の出口は「手でアップ
ロードする」しか無かった。

| 情報源 | 件数 | 扱い |
|---|---|---|
| `help` — help.zscaler.com | 約 4,100 | 公式ドキュメント |
| `community` — Zenith Community | 約 3,900 | **ユーザー投稿。公式見解ではない** |
| `mslearn` — Microsoft Learn (ja-jp) | 約 4,800 | 機械翻訳を含む |

## 必要なもの

```bash
pip install 'mcp>=2'
```

検索そのもの (`scripts/corpus_search.py`) は依存ライブラリなしで動く。`mcp` が
要るのは MCP サーバーとして喋るときだけで、インポートもその関数の中でしている
ので、入れなくてもコマンドラインからは使える。

## 動作確認

```bash
python scripts/mcp_zscaler_docs.py --self-test
```

収録件数、3つの情報源それぞれの検索、本文取得、想定した失敗、MCP サーバーの
組み立てまでを通す。

## Claude Code への登録

リポジトリ直下の `.mcp.json` に入れてあるので、このリポジトリを開けば
`zscaler-docs` として出てくる（初回は承認を聞かれる）。

ほかの場所から使う、あるいは `python3` でない環境では、`~/.claude.json` に絶対
パスで書く:

```json
{
  "mcpServers": {
    "zscaler-docs": {
      "command": "python3",
      "args": ["/path/to/for_claude/scripts/mcp_zscaler_docs.py"]
    }
  }
}
```

Windows では `command` を `python` にする。スクリプトは自分の位置から
リポジトリの場所を求めるので、作業ディレクトリは問わない。

## 使えるツール

| ツール | 引数 | 返るもの |
|---|---|---|
| `search_docs` | `query`, `source?`, `category?`, `limit?` | 順位付きの抜粋。各件に `id` が付く |
| `get_document` | `id` | その記事・投稿の本文全文 |
| `corpus_inventory` | なし | 情報源・カテゴリー・件数 |

`query` は空白区切りで複数語を指定でき、**語がそろっているものほど上に来る**。
`"..."` でくくれば語句として扱う。日本語は分かち書きせず部分一致で照合するので、
「条件付きアクセス」がそのまま引ける。

`category` は `zia`, `zpa`, `entra/authentication` のように指定する。綴りが
違うときは 0 件ではなくエラーになり、使える名前を返す（0 件だと「資料が無い」と
読み違えるため）。

## コマンドラインから

MCP を介さずにそのまま使える:

```bash
python scripts/corpus_search.py "zpa app connector upgrade" --limit 5
python scripts/corpus_search.py "条件付きアクセス" --source mslearn --json
python scripts/corpus_search.py --inventory
```

## community の扱い

`community` の結果には `official: false` と「Zscaler の公式見解ではない」という
注記、それに投稿日が必ず付く。公式ドキュメントと食い違う場合は `help` を優先
すること。NotebookLM 側でノートブックを分けているのと同じ理由で、ここでも
区別している（混ぜると、検証されていない何年も前の回答が公式のように引用される）。

## インデックスを張っていない理由

part ファイルを毎回走査している。実測:

| クエリ | 時間 |
|---|---|
| 英語のよくある語 | 1.33s |
| 日本語 (MS Learn) | 1.26s |
| 語句 | 0.54s |
| 最悪 (全 134 ファイル) | 1.36s |

SQLite FTS5 を使えば速くはなるが、(1) 日本語が混ざるので `unicode61` トークナ
イザが使えず `trigram` になり、110MB の本文に対して数百 MB のインデックスになる、
(2) 週次ビルドで part ファイルが変わるたびに作り直しが要り、ずれていても
エラーにならず黙って古い結果を返す。1.4 秒で済むうちは走査のほうが正しい。
**速度を測らずにインデックス化しないこと。**
