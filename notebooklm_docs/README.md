# NotebookLM 用 Zscaler ヘルプドキュメント

`help.zscaler.com` の全記事（sitemap.xml 掲載分）を機能カテゴリごとに
Markdown へまとめたものです。NotebookLM に読み込ませる用途を想定しています。

- 生成: `scripts/build_help_docs.py`
- 更新: `.github/workflows/notebooklm-weekly.yml`（毎週月曜 09:00 JST）
- 記事数: **4,275**
- ファイル数: **35** / 総語数: **4,250,051**
- 最終更新: 2026-12-07T12:05:52Z

## NotebookLM への読み込み

### 自動（推奨）

```bash
python scripts/sync_notebooklm.py --dry-run   # 差分の確認
python scripts/sync_notebooklm.py             # 実行
```

`Zscaler_help_docs` ノートブックに対し、内容が変わったファイルのソースだけを
差し替えます。初回の認証設定は `docs/notebooklm-setup.md` を参照してください。
GitHub Actions の Secret を登録すれば週次で自動同期されます。

### 手動

1. NotebookLM で新規ノートブックを作成する
2. 「ソースを追加」→「ファイルをアップロード」
3. 下表の `.md` ファイルを選択する（カテゴリ単位でも全件でも可）

NotebookLM の制限は「1ノートブックあたりのソース数」と「1ソースあたり
50万語」です。本スクリプトは 1ファイル約18万語で分割するため、どのファイルも
単体で1ソースに収まります。ソース数を節約したい場合は、必要なカテゴリだけを
アップロードしてください。

## ファイル一覧

| ファイル | カテゴリ | 語数 | サイズ |
|---|---|---|---|
| `zia/zia_part1.md` | ZIA — Internet & SaaS | 170,578 | 1,169 KB |
| `zia/zia_part2.md` | ZIA — Internet & SaaS | 169,677 | 1,172 KB |
| `zia/zia_part3.md` | ZIA — Internet & SaaS | 168,346 | 1,165 KB |
| `zia/zia_part4.md` | ZIA — Internet & SaaS | 164,782 | 1,168 KB |
| `zia/zia_part5.md` | ZIA — Internet & SaaS | 170,247 | 1,150 KB |
| `zia/zia_part6.md` | ZIA — Internet & SaaS | 169,824 | 1,141 KB |
| `zia/zia_part7.md` | ZIA — Internet & SaaS | 136,759 | 917 KB |
| `zia/zia_part8.md` | ZIA — Internet & SaaS | 65,902 | 440 KB |
| *(ZIA — Internet & SaaS 記事数: 887)* | | | |
| `zpa/zpa_part1.md` | ZPA — Private Access | 160,931 | 1,149 KB |
| `zpa/zpa_part2.md` | ZPA — Private Access | 158,247 | 1,144 KB |
| `zpa/zpa_part3.md` | ZPA — Private Access | 156,042 | 1,168 KB |
| `zpa/zpa_part4.md` | ZPA — Private Access | 53,328 | 362 KB |
| *(ZPA — Private Access 記事数: 523)* | | | |
| `zdx/zdx_part1.md` | ZDX — Digital Experience Monitoring | 112,827 | 772 KB |
| *(ZDX — Digital Experience Monitoring 記事数: 125)* | | | |
| `zcc/zcc_part1.md` | ZCC — Zscaler Client Connector | 154,723 | 1,161 KB |
| `zcc/zcc_part2.md` | ZCC — Zscaler Client Connector | 58,471 | 424 KB |
| *(ZCC — Zscaler Client Connector 記事数: 268)* | | | |
| `api/api_part1.md` | API / SDK | 148,763 | 1,157 KB |
| `api/api_part2.md` | API / SDK | 143,475 | 1,086 KB |
| `api/api_part3.md` | API / SDK | 163,382 | 1,149 KB |
| `api/api_part4.md` | API / SDK | 58,959 | 387 KB |
| *(API / SDK 記事数: 320)* | | | |
| `deception/deception_part1.md` | Zscaler Deception | 161,268 | 1,165 KB |
| `deception/deception_part2.md` | Zscaler Deception | 16,475 | 118 KB |
| *(Zscaler Deception 記事数: 325)* | | | |
| `data_security/data_security_part1.md` | Data Security — DSPM | 170,292 | 1,171 KB |
| `data_security/data_security_part2.md` | Data Security — DSPM | 14,645 | 103 KB |
| *(Data Security — DSPM 記事数: 201)* | | | |
| `exposure_mgmt/exposure_mgmt_part1.md` | Risk & Exposure Management | 171,053 | 1,168 KB |
| `exposure_mgmt/exposure_mgmt_part2.md` | Risk & Exposure Management | 163,968 | 1,160 KB |
| *(Risk & Exposure Management 記事数: 407)* | | | |
| `branch/branch_part1.md` | Branch / Cellular / Cloud Connector | 163,725 | 1,140 KB |
| `branch/branch_part2.md` | Branch / Cellular / Cloud Connector | 82,407 | 666 KB |
| *(Branch / Cellular / Cloud Connector 記事数: 282)* | | | |
| `partners/partners_part1.md` | Technology Partners | 28,003 | 269 KB |
| *(Technology Partners 記事数: 146)* | | | |
| `platform/platform_part1.md` | Unified Platform / Admin / Logs | 162,706 | 1,171 KB |
| `platform/platform_part2.md` | Unified Platform / Admin / Logs | 118,363 | 835 KB |
| *(Unified Platform / Admin / Logs 記事数: 397)* | | | |
| `ai_security/ai_security_part1.md` | AI Security | 71,238 | 479 KB |
| *(AI Security 記事数: 92)* | | | |
| `browser/browser_part1.md` | Zero Trust Browser | 27,733 | 218 KB |
| *(Zero Trust Browser 記事数: 66)* | | | |
| `operations/operations_part1.md` | Deployment / Operations / Terms | 167,651 | 1,151 KB |
| `operations/operations_part2.md` | Deployment / Operations / Terms | 114,426 | 824 KB |
| *(Deployment / Operations / Terms 記事数: 155)* | | | |
| `other/other_part1.md` | Other | 30,835 | 226 KB |
| *(Other 記事数: 81)* | | | |

## 注意

- 本ディレクトリは Zscaler の著作物の複製です。社内・個人利用の範囲で扱い、
  再配布しないでください。GitHub Pages の配信対象からは除外しています。
- 各記事は `<!-- ZS-ARTICLE {...} -->` マーカーで区切られています。差分更新が
  このマーカーを利用するため、ファイルを手で編集しないでください。
