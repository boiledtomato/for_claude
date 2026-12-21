# NotebookLM 用 Zscaler ヘルプドキュメント

`help.zscaler.com` の全記事（sitemap.xml 掲載分）を機能カテゴリごとに
Markdown へまとめたものです。NotebookLM に読み込ませる用途を想定しています。

- 生成: `scripts/build_help_docs.py`
- 更新: `.github/workflows/notebooklm-weekly.yml`（毎週月曜 09:00 JST）
- 記事数: **4,279**
- ファイル数: **35** / 総語数: **4,232,778**
- 最終更新: 2026-12-21T09:35:38Z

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
| `zia/zia_part1.md` | ZIA — Internet & SaaS | 166,535 | 1,168 KB |
| `zia/zia_part2.md` | ZIA — Internet & SaaS | 171,716 | 1,169 KB |
| `zia/zia_part3.md` | ZIA — Internet & SaaS | 166,570 | 1,167 KB |
| `zia/zia_part4.md` | ZIA — Internet & SaaS | 167,813 | 1,171 KB |
| `zia/zia_part5.md` | ZIA — Internet & SaaS | 164,715 | 1,132 KB |
| `zia/zia_part6.md` | ZIA — Internet & SaaS | 175,620 | 1,171 KB |
| `zia/zia_part7.md` | ZIA — Internet & SaaS | 148,520 | 1,002 KB |
| *(ZIA — Internet & SaaS 記事数: 870)* | | | |
| `zpa/zpa_part1.md` | ZPA — Private Access | 161,302 | 1,150 KB |
| `zpa/zpa_part2.md` | ZPA — Private Access | 162,296 | 1,166 KB |
| `zpa/zpa_part3.md` | ZPA — Private Access | 156,275 | 1,169 KB |
| `zpa/zpa_part4.md` | ZPA — Private Access | 61,202 | 422 KB |
| *(ZPA — Private Access 記事数: 530)* | | | |
| `zdx/zdx_part1.md` | ZDX — Digital Experience Monitoring | 112,789 | 772 KB |
| *(ZDX — Digital Experience Monitoring 記事数: 124)* | | | |
| `zcc/zcc_part1.md` | ZCC — Zscaler Client Connector | 155,398 | 1,164 KB |
| `zcc/zcc_part2.md` | ZCC — Zscaler Client Connector | 58,566 | 424 KB |
| *(ZCC — Zscaler Client Connector 記事数: 266)* | | | |
| `api/api_part1.md` | API / SDK | 148,556 | 1,155 KB |
| `api/api_part2.md` | API / SDK | 143,643 | 1,087 KB |
| `api/api_part3.md` | API / SDK | 163,857 | 1,153 KB |
| `api/api_part4.md` | API / SDK | 59,501 | 391 KB |
| *(API / SDK 記事数: 320)* | | | |
| `deception/deception_part1.md` | Zscaler Deception | 161,284 | 1,165 KB |
| `deception/deception_part2.md` | Zscaler Deception | 16,479 | 118 KB |
| *(Zscaler Deception 記事数: 325)* | | | |
| `data_security/data_security_part1.md` | Data Security — DSPM | 170,292 | 1,171 KB |
| `data_security/data_security_part2.md` | Data Security — DSPM | 14,645 | 103 KB |
| *(Data Security — DSPM 記事数: 201)* | | | |
| `exposure_mgmt/exposure_mgmt_part1.md` | Risk & Exposure Management | 171,053 | 1,168 KB |
| `exposure_mgmt/exposure_mgmt_part2.md` | Risk & Exposure Management | 87,748 | 601 KB |
| *(Risk & Exposure Management 記事数: 317)* | | | |
| `branch/branch_part1.md` | Branch / Cellular / Cloud Connector | 168,130 | 1,168 KB |
| `branch/branch_part2.md` | Branch / Cellular / Cloud Connector | 84,099 | 677 KB |
| *(Branch / Cellular / Cloud Connector 記事数: 289)* | | | |
| `partners/partners_part1.md` | Technology Partners | 28,282 | 272 KB |
| *(Technology Partners 記事数: 147)* | | | |
| `platform/platform_part1.md` | Unified Platform / Admin / Logs | 162,410 | 1,170 KB |
| `platform/platform_part2.md` | Unified Platform / Admin / Logs | 159,926 | 1,159 KB |
| `platform/platform_part3.md` | Unified Platform / Admin / Logs | 39,809 | 279 KB |
| *(Unified Platform / Admin / Logs 記事数: 491)* | | | |
| `ai_security/ai_security_part1.md` | AI Security | 74,170 | 498 KB |
| *(AI Security 記事数: 92)* | | | |
| `browser/browser_part1.md` | Zero Trust Browser | 29,537 | 231 KB |
| *(Zero Trust Browser 記事数: 67)* | | | |
| `operations/operations_part1.md` | Deployment / Operations / Terms | 167,845 | 1,153 KB |
| `operations/operations_part2.md` | Deployment / Operations / Terms | 118,997 | 855 KB |
| *(Deployment / Operations / Terms 記事数: 157)* | | | |
| `other/other_part1.md` | Other | 33,198 | 243 KB |
| *(Other 記事数: 83)* | | | |

## 注意

- 本ディレクトリは Zscaler の著作物の複製です。社内・個人利用の範囲で扱い、
  再配布しないでください。GitHub Pages の配信対象からは除外しています。
- 各記事は `<!-- ZS-ARTICLE {...} -->` マーカーで区切られています。差分更新が
  このマーカーを利用するため、ファイルを手で編集しないでください。
