# CLAUDE.md

This file documents the codebase for AI assistants working in this repository.

## Project Overview

**Zscaler Learning Dashboard** — an automated pipeline that collects Zscaler-related articles from RSS feeds and surfaces them in a filterable, searchable single-page web app deployed to GitHub Pages.

Two components:
1. **`scripts/fetch_articles.py`** — Python script that fetches and normalizes articles
2. **`index.html`** — Vanilla JS/CSS single-page dashboard that reads `data/articles.json`

A GitHub Actions workflow runs both on a daily schedule and deploys the result.

## Repository Structure

```
for_claude/
├── index.html                        # Single-page app (HTML + CSS + JS, self-contained)
├── scripts/
│   ├── fetch_articles.py             # RSS aggregation script
│   ├── build_help_docs.py            # help.zscaler.com → NotebookLM Markdown builder
│   ├── build_community_docs.py       # community.zscaler.com → NotebookLM Markdown builder
│   ├── certs/
│   │   └── community-zscaler-chain.pem   # Intermediate cert the community site omits
│   ├── sync_notebooklm.py            # Pushes the Markdown into a NotebookLM notebook
│   ├── weekly_release_digest.py      # Weekly release-notes digest → Gmail
│   ├── build_release_api.py          # Release notes → static JSON API (api/v1/releases/)
│   ├── build_mslearn_docs.py         # learn.microsoft.com → NotebookLM Markdown builder
│   ├── notify_mslearn_update.py      # Monthly MS Learn result mail (always sent)
│   ├── corpus_search.py              # Full-text search over the collected Markdown
│   ├── mcp_zscaler_docs.py           # MCP server exposing corpus_search over stdio
│   ├── test_release_api.py           # unittest for build_release_api.py
│   ├── test_corpus_search.py         # unittest for corpus_search.py
│   └── validate_repo.py              # Static checks run by pr-checks.yml
├── data/
│   ├── articles.json                 # Generated output — do not hand-edit
│   ├── help_docs_index.json          # Per-article state for build_help_docs.py
│   ├── help_bulletins.json           # "New & Improved Articles" snapshot
│   ├── community_docs_index.json     # Per-post state for build_community_docs.py
│   ├── notebooklm_sync_state.json    # Sync state for the help-docs notebook
│   ├── community_notebooklm_sync_state.json  # Sync state for the community notebook
│   ├── release_digest_seen.json      # Known release-note entry ids for the weekly digest
│   ├── release_notes_notebooklm_sync_state.json  # Sync state for the release-notes notebook
│   ├── mslearn_<docset>_index.json   # Per-page state for build_mslearn_docs.py
│   └── mslearn_<docset>_notebooklm_sync_state.json  # Sync state per MS Learn notebook
├── api/v1/releases/                  # Static release-notes API — published on Pages
│   ├── README.md                     # The API contract
│   ├── index.json                    # Discovery: weeks + products
│   ├── feed.json                     # JSON Feed 1.1
│   ├── weeks/<YYYY-MM-DD>.json       # One collection week (the storage)
│   └── products/<product>.json       # Per-product rolling list (derived)
├── notebooklm_docs/                  # help.zscaler.com Markdown — not published
│   ├── README.md                     # File list + word counts
│   └── <category>/<category>_partN.md
├── community_docs/                   # Zenith Community Markdown — not published
│   ├── README.md
│   └── <category>/community_<category>_partN.md
├── mslearn_docs/                     # Microsoft Learn Markdown — not published
│   └── <docset>/<category>/mslearn_<docset>_<category>_partN.md
├── android-app/                      # Kotlin + Compose ホームランチャー（独立プロジェクト）
│   ├── app/src/main/java/com/example/zlauncher/
│   └── tools/palette_check.py        # カテゴリー配色の検証（ΔE2000・CVD・コントラスト）
├── docs/
│   ├── notebooklm-setup.md           # One-time auth setup for the sync
│   └── mcp-corpus-setup.md           # Registering the MCP docs server
├── .mcp.json                         # Project-scoped MCP server (zscaler-docs)
├── .github/
│   └── workflows/
│       ├── android-build.yml         # Debug APK build + rolling pre-release
│       ├── daily-update.yml          # Scheduled fetch + GitHub Pages deploy
│       ├── notebooklm-weekly.yml     # Weekly help.zscaler.com doc refresh
│       ├── community-weekly.yml      # Weekly community.zscaler.com doc refresh
│       ├── weekly-release-digest.yml # Friday release-notes digest email
│       ├── mslearn-monthly.yml       # Monthly Microsoft Learn refresh + mail
│       └── pr-checks.yml             # Required status check for PRs
└── README.md
```

## Two independent NotebookLM pipelines

They share `sync_notebooklm.py` but nothing else. Keep them separate.

| | help docs | community |
|---|---|---|
| Source site | `help.zscaler.com` | `community.zscaler.com` (Zenith Community) |
| Builder | `build_help_docs.py` | `build_community_docs.py` |
| Output dir | `notebooklm_docs/` | `community_docs/` |
| Index | `data/help_docs_index.json` | `data/community_docs_index.json` |
| Sync state | `data/notebooklm_sync_state.json` | `data/community_notebooklm_sync_state.json` |
| Notebook | `Zscaler_help_docs` | `Zscaler_community` |
| Workflow | `notebooklm-weekly.yml` (Mon 02:30 UTC) | `community-weekly.yml` (Mon 03:30 UTC) |

Official documentation is reviewed; forum posts are not. Mixing them into one
notebook makes NotebookLM cite unvetted, sometimes years-old answers as
authoritative — that is why the notebooks are separate, and why every community
block carries a "not an official Zscaler statement" note plus its post date.

## Data Flow

```
RSS Feeds (9+ sources)
      │
      ▼
fetch_articles.py  →  data/articles.json
                              │
                              ▼
                         index.html  →  GitHub Pages
```

`data/articles.json` is the only interface between the Python backend and the HTML frontend. It is committed to the repo by the Actions bot on each successful run.

## Key Files

### `scripts/fetch_articles.py`

- **Runtime:** Python 3.11
- **Dependencies:** `feedparser`, `requests` — installed inline in CI, no `requirements.txt`
- **Output:** `data/articles.json` with shape:
  ```json
  {
    "last_updated": "2024-01-01T00:00:00Z",
    "total": 42,
    "articles": [
      {
        "id": "<sha256[:16] of url>",
        "title": "...",
        "url": "...",
        "summary": "<HTML-stripped, max 400 chars>",
        "date": "2024-01-01T00:00:00Z",
        "source": "Zscaler Product Blog",
        "category": "product_update | tech_blog | industry_news",
        "tags": ["ZIA", "ZPA", "ZDX"]
      }
    ]
  }
  ```

**Feed sources:**

| Constant | Description |
|---|---|
| `ZSCALER_FEEDS` | 3 Zscaler-owned feeds — all articles included unconditionally |
| `GENERAL_FEEDS` | 6 third-party security feeds — filtered by `ZSCALER_KEYWORDS` |

**Key constants** (`fetch_articles.py:18-90`):
- `MAX_ARTICLES = 200` — cap on total stored articles
- `MAX_SUMMARY_LEN = 400` — summary character limit
- `ZSCALER_KEYWORDS` — keyword list for filtering general feeds
- `PRODUCT_TAGS` — keyword→tag mapping for ZIA / ZPA / ZDX auto-tagging

**Key functions:**
- `fetch_feed(url)` — HTTP GET with 15 s timeout, returns feedparser dict or `None` on error
- `process_zscaler_feed(cfg)` — parses an owned feed, detects product tags
- `process_general_feed(cfg)` — parses a third-party feed, filters for relevance
- `_article_id(url)` — SHA-256 first 16 chars, used for deduplication
- `_clean_html(text)` — strips tags, collapses whitespace, truncates
- `_detect_tags(text)` — returns list of matching product tags
- `_is_zscaler_related(title, summary)` — keyword filter for general feeds

### `index.html`

Self-contained SPA — no build step, no external CDN dependencies, no framework.

**UI features:**
- Sticky header with full-text search (title + summary + source)
- Sidebar: category filter (product updates / tech blogs / industry news)
- Sidebar: product tag filter (ZIA / ZPA / ZDX)
- Sort by date ascending/descending
- Article count statistics
- Responsive layout (mobile/tablet breakpoints)
- Dark theme, blue/cyan accent palette
- Japanese UI labels

**Runtime behavior:** On load, fetches `data/articles.json` via `fetch()` and renders article cards. All filtering and sorting are client-side with no server calls.

### `.github/workflows/daily-update.yml`

- **Trigger:** `cron: "0 0 * * *"` (00:00 UTC = 09:00 JST) + `workflow_dispatch`
- **Permissions:** `contents: write`, `pages: write`, `id-token: write`
- **Steps:**
  1. Checkout → setup Python 3.11 → `pip install feedparser requests`
  2. `python scripts/fetch_articles.py`
  3. `git add data/articles.json` + commit only if file changed
  4. Configure Pages → upload artifact (entire repo root) → deploy
- **Commit message format:** `chore: daily article update YYYY-MM-DD`

### `scripts/build_help_docs.py`

Builds NotebookLM-ready Markdown from the **entire** `help.zscaler.com` documentation
set, and keeps it current on a weekly schedule.

**Why it does not scrape HTML:** `help.zscaler.com` is a React SPA. Every URL returns
the same ~4.7 KB shell, so `requests` + BeautifulSoup on the page HTML yields no body
text. The script calls the JSON API the SPA itself uses:

| Endpoint | Purpose |
|---|---|
| `/zapi/fetch-data?url_alias=<path>&view_type=full&…&_format=json` | One article's body as HTML, plus title, product, breadcrumbs, `nid` |
| `/zapi/bulletins?product_id=&limit=1000&…&_format=json` | The home page's **New & Improved Articles** list (~280 entries) |
| `/sitemap.xml` | All ~4,245 article URLs, each with `lastmod` |

`robots.txt` allows all product paths (only `/admin`, `/search`, `/user/*` and Drupal
internals are disallowed).

**Output layout** — one directory per functional category, split into parts:

```
notebooklm_docs/<category>/<category>_part1.md, _part2.md, …
```

Each article is wrapped in marker comments so an incremental run can take existing
part files apart and put them back together:

```markdown
<!-- ZS-ARTICLE {"url":"/zia/about-url-filtering","lastmod":"…","nid":"…"} -->
## About URL Filtering
- Source / Product / Path / Last modified / Summary
…body markdown…
<!-- /ZS-ARTICLE -->
```

The part files are therefore both the deliverable and the storage — there is no
second copy of the text in the repo.

**Categories** (`CATEGORIES` in the script) — 15 buckets covering all sitemap paths,
anything unmatched lands in `other`:
`zia`, `zpa`, `zdx`, `zcc`, `api`, `deception`, `data_security`, `exposure_mgmt`,
`branch`, `partners`, `soc_workbench`, `platform`, `ai_security`, `browser`,
`operations`.

**Key constants:**
- `MAX_CHARS_PER_PART = 1_200_000` — ≈180k words, safely under NotebookLM's 500k
  word per-source limit
- `DEFAULT_WORKERS = 5`, `DEFAULT_DELAY = 0.2` — request pacing

**Change detection** (weekly run, no `--full`): an article is refetched when it is new
to `data/help_docs_index.json`, when its sitemap `lastmod` differs from the recorded
one, or when it newly appears in **New & Improved Articles**. Articles that dropped
out of the sitemap are removed from their part file.

**Content conversion:** custom HTML→Markdown (`html_to_md`) preserving headings,
nested lists, GFM tables, links and code. API reference articles come back as
`view_type=swagger_article` with an empty `content` and a `file_url` pointing at an
OpenAPI 3 JSON — `openapi_to_md` renders those into endpoint/parameter/response
tables.

### `scripts/build_community_docs.py`

Builds NotebookLM-ready Markdown from `community.zscaler.com` (Zenith Community) —
the user forum, **not** the help documentation.

**Why it does not scrape HTML:** the site is a Salesforce Experience Cloud (Aura)
SPA. Every URL returns the same ~576 KB shell with zero body text — verified: the
shell for `/s/` and for an individual question are byte-identical.

**Content inventory** from `/s/sitemap.xml` (robots.txt is `Allow: /`):

| Sitemap | Count | URL shape |
|---|---|---|
| `question` | ~2,766 | `/s/question/<id>/<slug>` |
| `zenith_article__c` | ~426 | `/s/Articles/<id>/<slug>` |
| `zenith_guide__c` | ~406 | `/s/Guides/<id>/<slug>` |
| `zenith_blog__c` | ~388 | `/s/Blogs/<id>/<slug>` |

`topic` / `tag__c` / `collaborationgroup` / `view` are listing pages and are skipped.

**Two fetch modes** (`--fetch-mode`), because neither is strictly better:

- **`api`** — calls the Aura endpoint `/s/sfsites/aura` as a guest, the
  same API the SPA uses. `fwuid` is re-read from the shell on every run because it
  changes with each Salesforce release; hardcoding it breaks silently.
  **Hard limits, all verified against the live site:**
  - `FeedComment` (answer bodies) → *"Object FeedComment is not supported in UI API"*
  - the `FeedComments` related list → *"The related lists UI API currently does not
    support this related list"*
  - `Zenith_Article__c` / `_Guide__c` / `_Blog__c` → guest field-level security
    exposes only system fields (`Id`, `Name`, dates); no body field is visible

  So this mode yields **question bodies and metadata only** — no answers, no
  articles/guides/blogs. Those are counted and reported as "本文取得不可".
- **`prerender`** (default) — reads the server-side-rendered page Salesforce returns to
  search engines, which contains the question, every answer (with author role and
  date), and the custom-object bodies. It is only returned to recognised crawler
  UAs (Googlebot/bingbot verified; Chrome and a custom UA both get the empty
  shell), so using it means **claiming to be Googlebot**. The script prints a
  warning on every run. It is the default because `api` mode collects no answer
  text at all: when a reply lands, the incremental run refetches the thread and
  the only thing that changes in the part file is `Answers: 2` → `Answers: 3`.

  **Do not flip the default back to `api` casually.** A `--fetch-mode` change is
  treated as a full refetch, so the next run would discard every prerendered body.

**TLS gotcha:** `community.zscaler.com` serves its leaf certificate without the
DigiCert intermediate. Browsers recover via AIA fetching; `requests`/OpenSSL do
not, so certifi alone fails with `unable to get local issuer certificate` — in CI
too. `scripts/certs/community-zscaler-chain.pem` is committed for this, and
`build_session()` concatenates it with certifi (plus any existing
`REQUESTS_CA_BUNDLE`, so proxied environments keep working).

**Categories** — the community's own topic taxonomy is unusable directly: it mixes
product topics with autogenerated junk (`ffffff`, `0064b4`, `pr1`, `validate`), and
has no API topic at all. Instead `CATEGORIES` maps curated keyword sets, matched
against title + slug first and the body only as a fallback:
`zcc`, `zpa`, `zdx`, `zia`, `api`, `branch`, `data_security`, `deception`,
`platform`, plus `other`.

**Exclusions** — `EXCLUDE_PATTERNS` drops marketing/event/community-ops posts
(webinars, Zenith Live, discounts, newsletters, member spotlights). Most of
`Guides` and `Blogs` is this kind of content; leaving it in dilutes NotebookLM's
answers.

**Change detection** — the sitemap carries per-URL `lastmod`, and a thread's
`lastmod` advances when a new reply is posted, so incremental runs pick up new
answers. There are also `*-weekly.xml` sitemaps (a few dozen entries) confirming
the site changes slowly. Posts that drop out of the sitemap are removed from their
part file. Switching `--fetch-mode` forces a full refetch, since the two modes
produce different body text.

`index["unavailable"]` records the URL+`lastmod` of every post whose body could not
be retrieved, so the ~1,150 articles/guides/blogs that `api` mode can never read are
not re-requested every week. Without it a weekly run costs 1,157 requests instead of
about 4. `--full` and a `--fetch-mode` change both clear the record.

**`--recategorize`** re-buckets the already-fetched part files against the current
`CATEGORIES` and `EXCLUDE_PATTERNS` with **no network access** — the blocks stored in
the part files are the only copy of the text, so tuning keywords does not require
re-crawling the site. Use it after editing either constant.

**Part filenames carry a `community_` prefix** (`community_zia_part1.md`). This is
load-bearing, not cosmetic: NotebookLM uses the filename as the source title and
matches sources by it, so a bare `zia_part1.md` would collide with the help-docs
notebook. `part_name()` / `part_glob()` are the single source of truth — earlier the
glob in `parse_existing()` disagreed with the writer, which silently made every
incremental run drop all previously fetched content.

### `scripts/sync_notebooklm.py`

Pushes the generated Markdown into NotebookLM. **One fixed notebook, only changed
files replaced** — a new notebook per run would re-upload all ~29 MB every week and
throw away the notebook's chat history, saved notes and custom instructions.

NotebookLM has no public consumer API. This uses the community library
[`notebooklm-py`](https://github.com/teng-lin/notebooklm-py), which drives Google's
**undocumented internal API** — it can break without notice. When it does, the
fallback is uploading `notebooklm_docs/` by hand; nothing else in the pipeline depends
on it.

| | |
|---|---|
| Notebook title | `Zscaler_help_docs` (`--notebook-title` / `NOTEBOOKLM_NOTEBOOK_TITLE`) |
| Auth | Playwright `storage_state.json`; path via `NOTEBOOKLM_STORAGE_STATE`, else the library's default profile |
| Docs dir | `notebooklm_docs` (`--docs-dir` / `NOTEBOOKLM_DOCS_DIR`) |
| State | `data/notebooklm_sync_state.json` (`--state-file` / `NOTEBOOKLM_STATE_FILE`) — notebook id + per-file `sha256` and `source_id` |
| Source naming | The md filename (`zia_part1.md`) is the NotebookLM source title — that is how local files and remote sources are matched |

**Pointing it at a second doc set:** pass `--docs-dir`, `--state-file` and
`--notebook-title` together. Two rules, both load-bearing:

- **Never share a state file between doc sets.** Deletion is driven by "recorded in
  state but not present locally", so a shared state file makes each run delete the
  other notebook's sources.
- **Filenames must not collide across doc sets**, because the filename *is* the
  source title used for matching. `build_community_docs.py` therefore emits
  `community_<category>_partN.md`.

**Sync algorithm:** hash every `notebooklm_docs/*/*_part*.md`; skip files whose hash
matches the recorded one *and* whose source still exists; otherwise delete the old
source and re-add the file. A remote source with no corresponding local file is deleted
**only when the state file says this script uploaded it** — sources it does not know
about are left alone and reported as `[KEEP]`, so pointing the sync at a notebook that
already holds other material does not wipe it. Deletion is skipped entirely under
`--only`, which only sees a subset of the local files.

Flags: `--dry-run` (report adds/updates/deletes without touching anything),
`--only <category…>`, `--wait-timeout`, `--docs-dir`, `--state-file`, `--glob`,
`--mode mirror|append`, `--max-sources` (append only).

**Security:** `storage_state.json` holds live Google session cookies — effectively full
account access. Prefer a dedicated Google account for this notebook rather than a
personal one.

### `.github/workflows/notebooklm-weekly.yml`

- **Trigger:** `cron: "30 2 * * 1"` (Monday 02:30 UTC = 11:30 JST) + `workflow_dispatch`
  with `mode` (`incremental` / `full`) and `categories` inputs
- **Trigger inputs:** also `sync` (`enabled` / `dry-run` / `skip`)
- **Permissions:** `contents: write` only — this workflow does not deploy Pages
- **Timeout:** 330 min (a `--full` rebuild of all ~4,200 articles takes ~2 h)
- Writes a job summary listing every changed article
- **Commit message format:** `docs: Zscaler ヘルプドキュメント週次更新 YYYY-MM-DD`
- **Steps:** build → commit docs → sync to NotebookLM → commit sync state. Docs are
  committed *before* the sync so a sync failure never loses the fetched content.
- The sync steps are skipped entirely when the `NOTEBOOKLM_STORAGE_STATE_JSON` secret
  is absent; the job summary then says to upload by hand. Note that `secrets` cannot be
  referenced in a step `if:`, so it is lifted to a job-level `env` for that test — and
  because `workflow_dispatch` inputs are empty on scheduled runs, the conditions test
  `inputs.sync != 'dry-run' && inputs.sync != 'skip'` rather than `== 'enabled'`.

### `.github/workflows/community-weekly.yml`

Same shape as `notebooklm-weekly.yml`, with the doc-set-specific values.

- **Trigger:** `cron: "30 3 * * 1"` (Monday 03:30 UTC = 12:30 JST) + `workflow_dispatch`
  with `mode`, `fetch_mode` (`api` / `prerender`), `categories`, `sync` inputs
- **Deliberately one hour after `notebooklm-weekly.yml`** — both workflows commit and
  push to the same branch, so overlapping runs would collide on push
- **Timeout:** 180 min (`--full` in `api` mode takes ~20 min)
- **Commit message format:** `docs: Zenith Community 週次更新 YYYY-MM-DD`
- Syncs with `--docs-dir community_docs --state-file
  data/community_notebooklm_sync_state.json --notebook-title Zscaler_community`

### `scripts/weekly_release_digest.py` / `.github/workflows/weekly-release-digest.yml`

Every Friday morning (`cron: "0 23 * * 4"` = Thursday 23:00 UTC = Friday 08:00 JST;
the cron day is Thursday because of the UTC offset) collects the release notes of
**every** Zscaler service deployed in the week Saturday–Friday (JST) and mails a
digest to `ciderred1239@gmail.com` (override with the `NOTIFY_EMAIL_TO` secret).

- **Pages are discovered, not listed.** Every sitemap URL matching
  `/<service>/*release[-upgrade]-summary-<year>` is fetched (27 pages for 2026 —
  release-upgrade summaries plus ZCC app, ZDX module, App Connector, PSE, Endpoint DLP …).
  A new product's release notes are picked up without a code change.
- **Data comes from `body.release_notes` of `/zapi/fetch-data`**, not the page HTML.
  It is shaped `entries[date][kind][status] = [{version, title, entries: [{id, title,
  description}]}]`, and its values are sometimes JSON *strings* — decode with `_j()`.
  The response only covers one cloud (or OS); each page is refetched per
  `applicable_category=<id>` from `mainCategories`, and entries are merged by `id`
  so one feature shows every cloud it rolled out to with its date. Clouds roll out
  on different days (`zscalerthree.net` often a week after `zscaler.net`), so a
  feature reappears in the week it reaches another cloud — that is intended.
- **Grouping is by the first URL segment** — all three ZCC pages land in one ZCC file.
- **Output per service:** `<service>_<YYYYMMDD>.md` (original text via
  `build_help_docs.html_to_md`) and `<service>_<YYYYMMDD>.html` (Japanese summary).
  Both are attached; the mail body is an overview table. Written to
  `output/release_digest/<end-date>/` (gitignored) and uploaded as a workflow artifact.
- **The HTML is translated into Japanese with the Claude API** (`claude-opus-5-5`,
  structured output, streaming, `fallbacks: "default"`) when the `ANTHROPIC_API_KEY`
  secret is set: per item a Japanese title, a 1–2 sentence summary and a **full
  translation** of the body, plus a per-service overview. Items are sent in chunks of
  `TRANSLATE_CHUNK_CHARS` (ZCC fix lists get long); a failed chunk leaves only those
  items in English and the header says `日本語訳 n/m 件`. The English original is
  kept under a collapsed `<details>`. Without the key the HTML shows the original text.
  The `.md` files are always the untranslated original.
- **Late-posted entries:** `data/release_digest_seen.json` records every entry id seen.
  An unseen entry whose deployment dates are all before the window is included as
  「遅れて掲載」 — that Friday's own deployments are usually not posted yet at 08:00 JST,
  so they normally arrive in the following week's mail this way. A missing state
  file disables this for one run. The state is saved only after the mail is sent.
- **A mail is sent every week, even with zero updates**, and lists any page that
  failed to fetch — silence must never be mistaken for "nothing changed".
- **NotebookLM:** one combined file per week, `Zscaler_release_<start>-<end>.md`
  (every service's original text, headings shifted down one level; not written for a
  week with no updates), is added to the `Zscaler_release_notes` notebook with
  `sync_notebooklm.py --mode append --glob "Zscaler_release_*.md"` — one source per
  week, so 90 sources hold ~1¾ years. The per-service `.md` files are for the mail
  only. In append mode, recorded sources that no longer match `--glob` (the
  per-service files the first run uploaded) are deleted as an obsolete naming scheme
  (state:
  `data/release_notes_notebooklm_sync_state.json`). Unlike the mirror mode the help /
  community notebooks use, past weeks are kept; when the notebook would exceed
  `NOTEBOOKLM_MAX_SOURCES` (90) the oldest sources this workflow uploaded are deleted
  first — by the `YYYYMMDD` in the filename, then `added_at`, because one run uploads
  several files in the same second. Manually added sources count but are never deleted.
  Skipped when `NOTEBOOKLM_STORAGE_STATE_JSON` is unset. The sync reads
  `output/release_digest/*/Zscaler_release_*.md`, so every week directory a run
  produced is picked up.
- **Backfill:** `workflow_dispatch` input `backfill_from` (→ `--backfill-from`) fetches
  the pages once and writes one weekly file per Saturday–Friday week from that date
  through `end_date`'s week; the first week is clipped to start on `backfill_from`
  (`Zscaler_release_20260401-20260403.md`). It sends no mail, never touches
  `release_digest_seen.json`, and aborts if any page fails to fetch, so a gap in the
  history cannot go unnoticed. Weeks with no updates produce no file.

### `scripts/build_release_api.py`

Publishes the structured release-note data the weekly digest already collects as a
**static JSON API on GitHub Pages** (`api/v1/releases/`). Until this existed, the
digest parsed every service's release notes into records — product, version, feature
id, and the date each feature reached each cloud — mailed them, and kept only the entry
ids in `release_digest_seen.json`; the structure itself was discarded. Zscaler offers
nothing machine-readable, so a feed carrying *when a feature reached `zscalerthree.net`
versus `zscaler.net`* does not otherwise exist.

| | |
|---|---|
| Endpoints | `index.json` (discovery), `feed.json` (JSON Feed 1.1, 50 newest), `weeks/<YYYY-MM-DD>.json`, `products/<product>.json` (300 newest) |
| Entry point | `publish(services, window, deep_link=…)`, called from `weekly_release_digest.py` |
| Rebuild | `python scripts/build_release_api.py --rebuild` — no network |
| Tests | `scripts/test_release_api.py` (29 cases), run by `validate_repo.py` |

- **The week files are the storage.** `index.json`, `feed.json` and `products/*.json`
  are all derived from `weeks/*.json`, the same way `notebooklm_docs/` part files are
  both the deliverable and the store — so `--rebuild` works offline and there is no
  second copy to drift. `--backfill-from` populates history through the same path.
- **No body text is published, deliberately.** Entries carry a ≤300-char `summary` and
  a deep link, never the release note itself. `notebooklm_docs/` is kept off Pages
  because it reproduces Zscaler's copyrighted documentation in full; publishing bodies
  here would be the same thing through a different door. `--full-text` exists for local
  use and **its output must not be committed** — `validate_repo.py` fails the build if
  any `api/**/*.json` contains `body_markdown`, because nothing else would notice.
- **Weeks are named by their Friday, not an ISO week.** The collection window is
  Saturday–Friday JST and does not line up with ISO weeks, so `2026-W52` would be a lie.
- **The same feature reappears in later weeks** as it reaches more clouds, so
  `merge_entries` keeps the record with the most `deployments` (ties → the later week).
  Keeping the first one instead silently loses every cloud after the first.
- **The owner is never hardcoded.** `feed.json`'s absolute URLs come from
  `GITHUB_REPOSITORY` (`RELEASE_API_SITE_URL` overrides); with neither, the URL fields
  are omitted rather than guessed, so a fork does not serve a feed pointing at someone
  else's site.
- **Unchanged files are not rewritten**, and `index.json`'s `generated` stamp does not
  move on its own — a diff under `api/` always means a real change. The digest commits
  `api/` in the *same* push as `release_digest_seen.json`, since a separate step would
  add one more chance to collide with the other workflows.
- `axis` is `cloud` for most products and `os` for ZCC, whose release notes are keyed by
  operating system; it is read off the page's own `category_label`.

### `scripts/build_mslearn_docs.py` / `.github/workflows/mslearn-monthly.yml`

Builds NotebookLM-ready Markdown from Microsoft Learn — `DEFAULT_DOCSETS: "entra
security_network"`, Japanese `ja-jp`; Entra alone is ~4,800 pages — and refreshes it **monthly** (`cron: "30 4 1 * *"`,
1st of the month 13:30 JST). Same marker/part-file design as `build_help_docs.py`.

- **Page list:** `/_sitemaps/sitemapindex.xml` → every `<docset>_<locale>_N.xml`.
  Decode sitemap bytes with `utf-8-sig` — `resp.text` mis-guesses the charset and
  turns the BOM into `ï»¿`, which breaks the XML parse.
- **Body:** `<page>?accept=text/markdown` — Learn's own Markdown (front matter + body),
  so there is no HTML scraping. `convert_body()` drops the H1, shifts headings down one
  level, replaces images with `[Image: alt]`, absolutizes relative links and strips
  the `toc=`/`bc=` query noise.
- **Every run refetches every page** and compares a hash of the rendered block —
  sitemap `lastmod` is not trusted (it moves on rebuilds, and MT re-translations change
  text without it). Blocks deliberately omit `lastmod`/`updated_at` and part files carry
  no timestamp, and unchanged files are not rewritten, so the mirror sync only re-uploads
  sources whose content actually changed.
- **Safety:** a page that fails to fetch keeps its previous block (reported as
  取得失敗); pages are removed only when they leave the sitemap; if the sitemap has
  < 50 % of the recorded pages the run aborts without touching anything; > 20 % fetch
  failures fail the step.
- **Collections (`"sources"`):** a `DOCSETS` entry with `sources` is not a sitemap
  name but a hand-picked bundle from several sitemaps — `(sitemap, [path prefixes])`,
  empty prefixes = the whole sitemap. Its category prefixes are **full paths**
  (`windows/win32/fwp`), not docset-relative. `security_network` (notebook
  `MSLearn_security_network`, ~3,000 pages) bundles every Defender docset with the WFP
  guide + API reference, Windows Firewall and the Windows Server networking / AD
  troubleshooting pages — one notebook because NotebookLM cannot search across
  notebooks and questions like "Defender vs. Zscaler Client Connector on WFP" span both.
  Every source sitemap must yield ≥ 1 page or the run aborts, so a vanished sitemap
  cannot be read as "every page removed". Whole `windows` / `azure` docsets (130k /
  84k pages) never fit one notebook (~5,000 pages ≈ 85 sources ≈ the 100-source cap).
- **Categories:** `DOCSETS[<docset>]["categories"]` — `(stem, 表示名, [path prefixes])`,
  first match wins (so `identity/` catch-all sits after the specific `identity/*`
  entries). A docset not in `DOCSETS` is bucketed by its first path segment, so adding
  one to `DEFAULT_DOCSETS` in the workflow works without code changes.
- **Part size:** `MAX_CHARS_PER_PART = 500_000` — Japanese has no spaces, so this stays
  under NotebookLM's 500k-word limit even if every character counted as a word. Entra
  comes to ~83 sources, 27 of them `saas_apps` (above the free plan's 50 per notebook).
- **Notebook:** `MSLearn_<docset>`, mirror mode, state
  `data/mslearn_<docset>_notebooklm_sync_state.json`; filenames are prefixed
  `mslearn_<docset>_` so they never collide with the Zscaler notebooks.
- **Mail:** `notify_mslearn_update.py` runs under `if: always()` and sends **every
  run** — first run (「初回登録」), no changes, build failure (no `report.json`) and
  sync failure alike. It reads `output/mslearn/<docset>/report.json` (from the builder)
  and `sync.json` (from `sync_notebooklm.py --report-json`) and attaches `changes.md`.
- `--limit N` runs mark the index `partial`, so the first full run after a test is
  still reported as 初回登録.

### `scripts/corpus_search.py` / `scripts/mcp_zscaler_docs.py`

The **second exit** for the collected Markdown. NotebookLM has no public API, so until
these existed the only way to use `notebooklm_docs/`, `community_docs/` and
`mslearn_docs/` — about 12,700 documents, 110 MB — was uploading them by hand, capped at
50 sources per notebook on the free plan. `corpus_search.py` searches them directly;
`mcp_zscaler_docs.py` exposes that over MCP so Claude can search and cite them in a
session. See `docs/mcp-corpus-setup.md`.

| | |
|---|---|
| Tools | `search_docs(query, source?, category?, limit?)`, `get_document(id)`, `corpus_inventory()` |
| Sources | `help` (4,131), `community` (3,855, **not official**), `mslearn` (4,766) |
| Dependency | `corpus_search.py` has **none**; `mcp_zscaler_docs.py` needs `mcp>=2`, imported inside `_build_server()` so `py_compile` and the tests run without it |
| Check | `python scripts/mcp_zscaler_docs.py --self-test` |
| Tests | `scripts/test_corpus_search.py` (36 cases) against a fake corpus in a temp dir |

- **No index, on purpose.** Every query re-scans the part files: measured 1.33 s for a
  common English term, 1.26 s for Japanese, 1.36 s worst case over all 134 files — a
  cheap per-file substring prefilter skips most files before any parsing. SQLite FTS5
  would be faster but (1) the corpus is part Japanese, so `unicode61` is useless and
  `trigram` means a few hundred MB of index, and (2) the weekly builds rewrite part
  files, so a stale index returns old results **without erroring**. Do not switch to an
  index without measuring first; the numbers are recorded in both files.
- **Japanese is matched as a substring, never tokenized** — 「条件付きアクセス」 has no
  spaces, and any tokenizer in the path makes it unfindable.
- **Term coverage dominates term frequency.** A document matching all three words of
  `zpa app connector` always outranks one that repeats `app` fifty times
  (`COVERAGE_WEIGHT = 100` versus a log-damped frequency). Both weights are pinned by
  tests that were *verified to fail* when the weight is zeroed — the first versions of
  both tests passed against a zeroed weight, because the fixture had no competing
  document for them to outrank.
- **`community` results carry `official: false`, the "not an official Zscaler statement"
  note and the post date**, for the same reason the NotebookLM notebooks are kept
  separate: mixed in, an unvetted answer from years ago gets cited as authoritative.
  The server's `instructions` say to prefer `help` on any conflict.
- **A misspelled `source` or `category` raises, listing the valid names** rather than
  returning zero hits — an empty result reads as "there is nothing on this", which is a
  different and wrong answer.
- **`SearchError` is translated to the SDK's `ToolError`** in the adapter. Anything else
  is wrapped as `UnexpectedToolError`, and the client then sees only
  "Error executing tool search_docs" — with no way to learn what `source` accepts.
- Keep `mcp_zscaler_docs.py` a thin adapter. The SDK renames things between majors
  (1.x's `FastMCP` became 2.x's `MCPServer`), so everything worth keeping lives in the
  dependency-free module next to it.

### `.github/workflows/pr-checks.yml`

The only `pull_request`-triggered workflow, and the repository's single required
status check. It exists so auto-merge has something to gate on — GitHub refuses to
arm auto-merge on a PR that is already mergeable, so without a required check every
PR is "clean" and auto-merge cannot be enabled at all.

Runs `scripts/validate_repo.py`, which touches no network and finishes in under a
minute:

| Check | What it catches |
|---|---|
| Workflow YAML parses, has `on:` and `jobs:` | A malformed workflow that would silently never run |
| `bash -n` on every `run:` block | Unbalanced `if`/`fi`, quotes, heredocs |
| `py_compile` on `scripts/**/*.py` | Syntax errors |
| `json.load` on `data/*.json` and `api/**/*.json` | A truncated or corrupt state file |
| No `body_markdown` in `api/**/*.json` | A `--full-text` API payload committed by mistake |
| `python -m unittest` over `scripts/test_*.py` | A broken pure function (`build_release_api`, `corpus_search`) |

`${{ … }}` expressions are substituted out before `bash -n`, since they are not valid
shell. Generated directories (`notebooklm_docs/`, `community_docs/`) are deliberately
not inspected — tens of MB, and their correctness belongs to the build scripts.
`api/` *is* inspected: it is small, it is published, and the one thing that must never
appear there (full article bodies) raises no error on its own.

**This is a syntax gate, not a review.** It cannot tell whether a change is correct,
only whether it parses. Requiring it for auto-merge means a PR can reach `main`
without anyone reading it.

## Android launcher app (`android-app/`)

An independent Gradle project — it shares nothing with the Python/HTML pipeline and is
not deployed by any workflow. Kotlin + Jetpack Compose home launcher (`HOME` intent
filter) with three screens: **the console is the home screen** (left rail with an `Apps`
entry, pinned apps and user-created categories; panes for live device metrics, Web
Insights, placed widgets, or a category's apps), an app drawer (`ui/apps/`: search, the
auto-sorted app grid, the favourites dock) opened from the rail, and a widget picker.
The all-apps grid used to be the home screen itself, which buried everything this app is
actually about and split "where widgets are placed" from "where widgets are added".
Work profile apps appear in the drawer grid with badged icons.

- Build: `cd android-app && ./gradlew assembleDebug` (needs an Android SDK with
  compileSdk 36; `local.properties` is git-ignored). The Gradle wrapper is committed
- `android-build.yml` builds the debug APK on every push touching `android-app/` and
  replaces the asset on the rolling `android-debug-latest` pre-release, so the download
  URL never changes — that is how the APK reaches a phone without a PC
- `keystore/debug.keystore` is committed on purpose: without a fixed debug key every
  build environment produces a differently-signed APK that cannot be installed over the
  previous one. Never use it for a release build
- Debug builds carry `applicationIdSuffix ".debug"` so they coexist with the device's
  real launcher — **do not set a debug build as the default home until it is verified**
- Console cards read real device metrics (`DeviceMetricsRepository`, polled every 1s while the console is open, single sampling coroutine via `stateIn`); the only permission used is `ACCESS_NETWORK_STATE`
- The console's Insights pane is **Web Insights**: per-category traffic logs over 1H/24H/7D from `NetworkStatsManager` (`data/insights/`), shown as three views — Chart (stacked-by-category timeline, connection/direction splits), Apps (ranked, with inline series), Log (raw rows). Every timeline carries a `TimeAxis` built from the same Row structure as the bars (per-bucket `weight(1f)`, 2dp gaps) — an evenly-spaced label row drifts off the bars and makes the hour unreadable; ticks are thinned to 3-4, the first is start-aligned, the last eighth is left to the `now` label, and the detail overlay reads out a tapped bar's window and volume — searchable, filterable by time bucket and category, with tap-through detail for a category or app, and exportable as CSV via FileProvider. It needs usage access (`PACKAGE_USAGE_STATS`, signature|appop — granted in Settings, never by a runtime dialog); everything else works without it. URLs/hostnames are not obtainable without running a VPN service and are deliberately out of scope
- **Colour tokens are theme-aware.** `ZColors.X` reads `LocalZColors` (a `ZColorScheme`), so call sites are unchanged but the values differ between the dark and light schemes — and they cannot be read outside composition (a `DrawScope` must be handed the colour). The light scheme is taken from the Zscaler Experience Center console (nav blue `#1D56CE`, white page, `#E3E8EF` rules). The mode (`ThemeMode`, default SYSTEM) is persisted and picked in the **Appearance** dialog on the rail's bottom button (it used to cycle on tap); `MainActivity` re-applies `enableEdgeToEdge` so the status bar icons follow, since the user can pin light while the device is dark
- There are 15 category colour slots per theme, and `CategoryChartColors` is a darker sibling of the identity `CategoryColors` (hue drift <=18 degrees per slot). `tools/palette_check.py` measures every pair — ΔE2000 for normal vision and for Viénot-simulated protan/deutan, plus contrast against the surface — and prints the floors; run it after any palette edit and update the table in `android-app/README.md`. Measured: dark identity 12.8 / 3.6, dark chart 12.6 / 4.9, light identity 20.1 / 8.7, light chart 19.0 / 8.0. **On the dark surface 15 categorical colours cannot meet the 15/8 floors** — a computational limit, not an oversight; on white there is room and the light palettes clear both. It works anyway because colour is never the only cue: the rail always shows the name, and charts colour at most 4 series (rest fold into a neutral `Other`) with a legend carrying names and byte values. Never eyeball a palette change. (The older figures in this file — 12.1/6.5 and 9.8/5.3 — came from a throwaway script that was never committed; the colours did not change, the measurement did.)
- Console rail categories are built from Zscaler's predefined URL category CSV, bundled at `assets/zscaler_url_categories.csv` and re-fetched every 90 days by `CatalogSyncWorker` (`data/catalog/`). The picker groups sub-categories under collapsible super-category headers. The `Advanced Security` (ATP-only) and `Microsoft Office 365` (SSL-inspection-only) super-categories are dropped at parse time, leaving 28 supers / 109 sub-categories. `AppClassifier` suggests which apps belong in a category (declared `ApplicationInfo.category`, a keyword table, then token overlap) but never applies them — the picker shows candidates with their reason and the user confirms; `AppMatchingTest` pins the short-keyword guard. The CSV URL carries a revision date so it cannot be hardcoded — the updater reads the help article via `zapi/fetch-data` and extracts the current `.csv` link with `CatalogArticle.csvPath()`, which unescapes the JSON body first: the response carries `href=\u0022\/downloads\/…csv\u0022`, so a plain `/downloads/…` regex never matches and the app just reports "The help article no longer links a CSV" — `CatalogArticleTest` pins the real shape. Diffs are never applied silently (the CSV has no stable ID column, so renames are inferred); the user reviews them. `UrlCategoryCsvTest` parses the real bundled file — keep it passing.
- UI strings are English throughout. Console cards reorder by drag **only in Layout mode** (dragging at all times moved cards when the user meant to touch their content), as do widgets. Every drag reorder (console cards, widgets) commits through `ReorderGate`: the dragged centre must reach the middle 40% of a neighbour, hold there 140ms, and no second swap fires for 220ms — judging on plain rect overlap swapped on a 1px touch and cascaded several places while the finger passed by. The wait is returned to the caller and re-checked on a timer, or holding still over a target would never commit; `ReorderGateTest` pins the boundaries, so move its expectations when tuning the feel. The rail separates the fixed panes from the user's categories with a divider and a collapsible `Categories` header (same tab pattern as `Pinned`), and the categories themselves reorder by long-press drag. The reorder commits on release, not per swap — reordering mid-gesture re-keys the row's `pointerInput` and kills the drag; `RailReorder` does the maths against measured row heights (names wrap to two lines, so a fixed step is off by one next to a long name) and `RailReorderTest` pins it. Removing apps from a category is its own mode: long-press a tile to enter it (targets jiggle, corners round off, each icon gets a top-left `−`), select any number, then a bottom **Remove from category** bar (danger pink, white text) asks Yes/No before anything is removed — back exits the mode first, and the removal is one write, not one per app. Cancelling the app picker that opens right after creating a category discards that category — the dialog says `Discard`, and only there is click-outside dismissal disabled. All motion timings live in `core/designsystem/Motion.kt` (`ZMotion`) and every tappable uses `springyClick`
- **The widget picker lists both profiles.** `getInstalledProvidersForProfile` returns one profile's providers despite the plural name, so it is called per profile and the results concatenated; binding uses the `bindAppWidgetIdIfAllowed` overload that takes a `UserHandle`, and the consent intent carries `EXTRA_APPWIDGET_PROVIDER_PROFILE` — without either, both assume the caller's user and a work-profile widget cannot be placed. An app installed in both profiles exposes the **identical** `ComponentName`, so the row key mixes in the user; keyed on the provider alone, selecting one profile's widget marks the other selected too. The rows are told apart by a badged icon, a trailing `Work`, and the search term `work`; `ProviderItemProfileTest` pins it, since none of this shows up on a device without a work profile
- The widget picker searches by widget name, provider app name and package, and adds a multi-selection in one pass — the bind consent and configure activities cannot overlap, so the queue runs one at a time: a denied consent aborts the rest, a closed configure screen skips just that widget. The queue's `LaunchedEffect` key includes the queue index because a cancelled widget's id is freed and can be handed straight back, which would leave the key unchanged and stall the queue
- Placed widgets live on **sheets you flick between** (`HorizontalPager` in `WidgetsPane`): one column that keeps growing downward put the widgets at the bottom out of reach. Sheets are added with an **`Add sheet` button in the pane**, next to the page dots at the bottom — not by flicking onto a trailing add-page, and not from the header, which already carries `Layout` and `Add widget` and has under 300dp to work with once the 84dp rail is subtracted. Pressing it creates a sheet and pages to it, using **the sheet count captured at press time** as the destination: the `sheets` list is still the old one at that moment, so reading `lastIndex` would page back to the sheet you are already on. The button works from an empty sheet too. A sheet left empty is dropped when you flick off it — `pruneEmptySheets(keep)` always keeps the sheet you are standing on, or a sheet would vanish the moment it was created — and two rules keep that cleanup from eating the sheet you just made. First, **the settle effect must not key on `sheets`**: keyed on it, every add rebuilt the effect and `snapshotFlow` immediately re-emitted the page the pager had not left yet, so the prune deleted the new empty sheet within a frame (on device: pressing Add added nothing and went nowhere). It reads the list through `rememberUpdatedState` and lives as long as the `pagerState`. Second, **the settle that comes from the add skips the prune once**, so adding from an empty sheet does not delete the one behind it and leave the count unchanged. `WidgetSheetsTest` pins the hazard by asserting what a stale `keep` does. The English "Add a widget sheet?" Yes/No prompt appears **only when there are no sheets and no widgets at all**, and a No is not asked again while the pane stays open. Paging is disabled in Layout mode (`userScrollEnabled = !editing`) because the width grab handle drags along the same axis, and `beyondViewportPageCount = 0` keeps off-screen provider views from rendering. `WidgetPlacement.sheetId` holds the assignment; **pre-sheets data has a blank id** and is folded onto the first sheet on load by `WidgetSheets.normalize`. Reordering (`moveTo`) and the `◀`/`▶` buttons are sheet-scoped — the sheet-local index is mapped back onto the global list's slots — and all of that arithmetic is pure in `WidgetSheets`, pinned by `WidgetSheetsTest`
- Within a sheet, widgets flow into a **4-column grid** (`WidgetFlow.rows`): each carries a `widthSpan` (1-4) and `heightDp`, and only a widget that does not fit the remaining columns starts a new row, so two narrow ones share a row. A gap is left as a gap — pulling a later widget up would move something the user placed. The starting span comes from the provider's own `minWidth`, which is declared as `70dp × cells − 30dp`: `spanForWidthDp` adds the 30 back before dividing, or every 2×1 widget collapses to one column (`WidgetFlowTest` pins it). Sizing happens only in the pane's **Layout** mode, on the selected widget, from a full-width bar **pinned above the scrolling list** — a widget can be one column (~60dp) wide, so controls inside its own frame would always overflow. That bar has moved twice: as the list's first item it scrolled away, forcing a trip back up for every widget below the fold; rendered directly beneath the selected row it stayed in reach but **broke the read of the row order** the `◀`/`▶` buttons operate on. Outside the scroll it does neither, and the same frame holds the hint while nothing is selected. The list takes `weight(1f)`, not `fillMaxSize`, or it overflows by the bar's height — plus grab handles on the selected widget's right edge (width, one column per half-column of travel) and bottom edge (height). In Layout mode a veil covers the widget so the provider app never sees the touch; selection taps and the long-press drag are handled by the veil, not the widget. Height is 72-560dp (`WidgetPlacement.clampHeight`) via the bar or a handle shown only while selected; `updateAppWidgetSize` must be called with the measured width or the widget keeps its first-chosen layout **Widgets are also removed in bulk by long-pressing one** — that enters a removal mode (pink border, jiggle, top-left `−`, same shapes as the category one), further widgets are added by tapping, and a floating `Remove N` sits at the **bottom right** (a full-width bar would permanently hide the last row; the list's bottom padding grows to match). The long press is intercepted **in the View layer, not in Compose** (`ui/widgets/LongPressHostLayout.kt`, a FrameLayout hosting the `AppWidgetHostView`): a veil over an un-edited widget would stop the provider app working, and a Compose gesture missed the press on a real device because the widget's own View eats the stream — `onInterceptTouchEvent` always runs before children get anything, which is how every launcher does it. It claims the gesture only after the finger holds still past the long-press timeout, and drops it when the child calls `requestDisallowInterceptTouchEvent` (a widget scrolling inside itself). `LongPressHostLayoutTest` dispatches **real `MotionEvent`s through an attached ViewGroup** — Compose's test input enters at Compose's own entry point and cannot reproduce View-layer dispatch, which is exactly how the first broken version passed its tests; the view also has to be attached to an Activity or `postDelayed` never runs. **A widget that scrolls inside itself has to claim the gesture at `ACTION_DOWN`**, which is why a mail widget's list could not be scrolled at all: `AndroidView` hands a hosted View its *movement* events only on `PointerEventPass.Final`, so the pane's `LazyColumn` saw the vertical drag first, consumed it, and `PointerInteropFilter` sent the widget `ACTION_CANCEL` instead. The list cannot rescue itself — `AbsListView` calls `requestDisallowInterceptTouchEvent` only once it has started scrolling, and it is never given the events that would start it. So the host asks its parent to keep out on the DOWN (which flips the filter to dispatching moves on `Initial`), but only when a view under the finger reports `canScrollVertically` — judged by behaviour, not by type, so a list whose content fits, and clocks and weather, leave the pane scrolling as before; Compose clears the request on every lift, so it is re-made on every DOWN. `WidgetScrollClaim` (pure, `WidgetScrollClaimTest`) then hands it back mid-gesture: sideways to the sheet pager, since a tall mail widget would otherwise block flicking between sheets, and a list that has hit its end to the pane, since a finger with nothing moving under it reads as broken — after which the list is not allowed to take it back, or what moves under the finger swaps mid-drag. All of it lives in `dispatchTouchEvent`, not `onInterceptTouchEvent`: once a child disallows interception the latter is never called again, so the hand-back could not be judged there. The deletion is one write (`WidgetRepository.remove(Collection)`), since writing per widget re-renders the list once per removal
- **Colour adjustment is a user setting.** The rail's bottom button opens **Appearance**: the light/dark mode plus a saturation (0-1.6x) and a brightness (0.6-1.4x) slider, persisted as `ColorAdjust` and applied to every token by `ZColorScheme.adjusted()`. Hue is never moved (it would break the identity/chart colour pairing), and **text is not simply multiplied**: surfaces are computed first, then each text token's contrast is re-measured against the worst of them and its *lightness alone* pushed away until it clears its floor (4.5 body / 4.0 secondary / 3.0 dim and the danger bar, which is large text and is only 3.53:1 in the stock dark palette anyway). The maths lives in `core/color/ColorMath.kt` (Android-free: HSL, luminance, contrast) and `ColorAdjustmentsTest` sweeps **both schemes across the whole slider range** rather than trusting a look — the only way this feature breaks is surface and text drifting to the same side. A neutral setting short-circuits and returns the measured stock palette untouched. Sliders commit to DataStore on release, not per pixel
- **App icons carry their own colour adjustment**, separate from the interface one: the same two sliders under **App icons** in the Appearance dialog, stored as `iconAdjust`. Icons are art the apps ship, not tokens this project designed, so they do not move with the surfaces. They are not rewritten — a 4x5 colour matrix (`core/color/IconColorMatrix.kt`, pure Kotlin, pinned by `IconColorMatrixTest`) is applied at draw time, so the icon cache is untouched; alpha is deliberately left alone (touching it muddies rounded edges and adaptive-icon padding), and a neutral setting attaches no filter at all. Every icon goes through `AppIconTile`, which reads `LocalIconAdjust`, so that is the only call site; the dialog previews real installed icons with the local overridden to the pending value, because the effect depends entirely on each icon's own colours
- **No OTP feature remains, by the user's decision.** Reading another app's codes or embedding its screen in a widget is impossible on Android (no API for either, and the seeds live in that app's sandbox); the launcher's own TOTP implementation and the "open Microsoft Authenticator" shortcut widget were both removed — the first because the user keeps using Microsoft Authenticator, the second because a widget that only launches an app is no better than its icon. Do not rebuild either. If Microsoft ships its own widget it simply appears in the picker
- **The home screen does not rotate**: `MainActivity` declares `screenOrientation="nosensor"`, and since that one activity draws every screen (console, drawer, widget picker), locking it there covers all of them. `nosensor` rather than `portrait` — the point is to stop rotation, not to force portrait, so a device whose natural orientation is landscape keeps it. The `orientation|screenSize` entries in `configChanges` stay: split-screen and foldables still raise configuration changes, and that flag is about not recreating the activity, not about rotation. It does **not** hold on large screens: at targetSdk 36 Android 16 ignores an app's orientation request on displays 600dp wide or more, which is what lint's `DiscouragedApi` reports — phones still honour it, the large-screen case is accepted rather than worked around, and the warning is suppressed with `tools:ignore` at the activity
- **The launcher publishes two widgets of its own, for NotebookLM / Gemini Notebook** —
  `Notebooks (open)` (a row opens that notebook) and `Notebook info` (title, emoji, role,
  shared, last viewed). This is the only place this app is the widget *provider* rather than
  the host, so its own two appear in its own picker. **The boundaries are the point here:**
  consumer NotebookLM has no public API, so the **Enterprise** source (a Google Cloud
  project plus a Gemini Enterprise licence) sees only that project's notebooks, never the
  ones `sync_notebooklm.py` maintains on a consumer account. The **Pipeline** source — the
  default, because it needs no setup at all — goes around that wall: the notebook id, title,
  source count and last sync are all written into `data/<name>_sync_state.json`, which is
  served on GitHub Pages, so the real notebooks (`Zscaler_help_docs`, `Zscaler_community`,
  `Zscaler_updates`, `MSLearn_entra`) list with no auth and the id makes each row open.
  The file list comes from the GitHub contents API rather than a constant, or a fifth
  notebook would be silently dropped; `FALLBACK_STATE_FILES` only covers the API being
  rate-limited. `NotebookPipelineTest` parses **the real published files**, since their
  shape is decided in Python and a renamed key would otherwise surface only on a device. Notes and chat history inside a notebook are
  not reachable at all (only the undocumented internal API gets there, and it needs live
  Google session cookies — effectively full account access, which is not going into a home
  launcher), and no API posts a question, so "create a chat" is *open the notebook you want
  to ask in*. Source counts are impossible too: nothing lists a notebook's sources, so
  showing `0` would be a lie. `notebooks:listRecentlyViewed` is the only listing (no plain
  list) and returns at most 500, capped at 25 here. Fetching is a `NotebookRefreshWorker`
  job, never the widget update — `onUpdate` and `onDataSetChanged` get too little time, and
  HTTP there is a frozen widget; the worker writes `NotebookCacheStore` (its own DataStore,
  so a refresh does not rewrite the whole launcher-state blob) **including the line to
  display**, and the widget only arranges what it finds. A failed fetch never clears the
  cached list — a widget that suddenly empties reads as broken — only the one-line reason
  changes, and `NotebookFetch` keeps those reasons apart (401 authorization, 403/404 API
  enablement *or* licence *or* project number, 429 preview throttling) because "could not
  load" names nothing the user can fix. Traps, all of which fail silently: the service
  **must** declare `BIND_REMOTEVIEWS` or the list stays permanently empty with no error; the
  `setRemoteAdapter` intent is distinguished by its `data`, not its extras, so without a
  per-widget URI the second widget placed reuses the first one's rows; row taps go through
  `NotebookWidgetClickActivity` because a collection's template `PendingIntent` cannot vary
  its component; and whether the NotebookLM app claims `notebooklm.google.com` as an App
  Link is decided at runtime in `NotebookOpen` (hardcoding `setPackage` makes a button that
  does nothing on a device that does not claim it) by subtracting the packages that answer
  any https URL — the browsers — from those that answer this one. There is no `strings.xml`
  in this project (`app_name` comes from `resValue`), so widget text is set from Kotlin, and
  widget colours are a hand-copied duplicate of the design tokens in `res/values/colors.xml`
  and `values-night/` because `ZColors.X` reads a CompositionLocal that `RemoteViews` cannot:
  **change the palette and both must be edited**, and the Appearance saturation/brightness
  sliders do not reach widgets at all. The endpoint, the preview JSON shape (tolerant: one
  bad row never drops the good ones, a row with no id is dropped rather than shown blank),
  the status wording and the relative-time text are all pure and pinned by
  `NotebookEndpointTest`, `NotebookJsonTest`, `NotebookFetchStatusTest`, `NotebookStatusTest`
  and `NotebookWidgetTextTest`, because none of the live path can be exercised without an
  enterprise account. **The look is selectable** (Appearance in the dialog: text colour,
  font, the rule under each row, icons on/off) and applies the moment it is tapped, since
  nothing is refetched. Colour and font ride in as spans — `ForegroundColorSpan` and
  `TypefaceSpan` are `ParcelableSpan`, so they survive the trip to the launcher process the
  way notification styling does, and one layout covers every combination; `RemoteViews` has
  no dependable way to set a typeface otherwise, and a layout per font multiplies the XML.
  Only generic families are offered because a bundled font cannot be handed across
  processes. **The dashed and dotted rules do not use `stroke`'s `dashWidth`**: a
  `PathEffect` can be ignored under hardware rendering and a widget cannot drop to a
  software layer, so `divider_dashed.xml`/`divider_dotted.xml` lay the dashes out as
  explicit vector rects — no effect involved, still crisp at any size — stretched `fitXY`
  from a 100-unit viewport, and the last row gets none so the list does not end on a
  stranded line. Icons are matched from the notebook title by `NotebookIcons.kindFor`
  (pure, `NotebookIconsTest`), where **order is load-bearing**: `Zscaler_community` matches
  both "zscaler" and "community", so the narrower test runs first or the forum notebook
  wears the docs shield. **No vendor logo is bundled** — this repo is public and ships an
  APK, so a third-party trademark in it would be distribution; the marks are drawn here and
  swapping in official brand assets is a matter of replacing `ic_notebook_*.xml`.
  `NotebookWidgetStyle` stores *which choice*, never a hex colour, because a colour picked
  for the dark surface is unreadable on the light one; `NotebookRowStyle` maps the enum to a
  resource id so night mode still resolves it.
- **The rail's size comes from the window width, not a constant.** It was a fixed 84dp,
  which is ~23% of a phone but drops to ~10% once a foldable opens and the window roughly
  doubles — on a Galaxy Z Fold (about 830dp open) the names truncated to "Generative AI and
  ML Applic…" and the targets stayed small. `core/ui/RailMetrics.kt` maps the window width
  to a whole set of sizes and **holds real dp/sp values rather than a multiplier**, because
  a multiplier scatters "what is this actually" back across the call sites, which is the
  problem being fixed. Past the 600dp mark (Android's own large-screen boundary, and the
  one where this app's orientation request is ignored) the rail doubles to 168dp with
  13.5sp labels, 20dp marks and 64dp pins. **Measure the window, never the screen**: open
  but split-screen gives each half ~415dp, which is as narrow as folded, so a
  `BoxWithConstraints` at `ConsoleScreen`'s root feeds `LocalRailMetrics` (a
  CompositionLocal like `LocalZColors`, since a dozen rail parts each need one or two
  sizes and threading them as parameters turns every caller into a courier). **The folded
  look is unchanged to the pixel** — the user reported it was fine folded, so `COMPACT`
  holds exactly the old numbers and `RailMetricsTest` pins that every phone width still
  yields it. Text grows 1.35x rather than 2x (matching the width would make a rail label
  larger than the pane's own heading) and a width of 0 or less falls back to compact,
  since the frame before measurement reports 0 and starting wide makes the layout jump.
  `TileGrid.MAX_COLUMNS` deliberately stays at 4: whether a wide pane should add columns is
  a separate taste question from absorbing a narrow one.
- **Multi-window stays available, and the orientation lock does not fight it** — in
  multi-window mode the OS ignores `screenOrientation` outright, since the window's
  dimensions decide the orientation. Three manifest declarations hold it up, all of which
  break invisibly (build, tests and lint stay green; the symptom is only "this home screen
  cannot be put in split screen" on a device), so `MultiWindowManifestTest` pins them:
  `resizeableActivity="true"` (the targetSdk 24+ default, declared anyway — `false` removes
  multi-window support entirely on compact screens), `configChanges` carrying
  `screenSize|smallestScreenSize|screenLayout|density` (or dragging the split divider
  recreates the activity and throws away the open pane and any dialog), and **no
  `<layout minWidth/minHeight>`**: declaring a floor looks like the right way to refuse a
  too-narrow window, but from Android 12 on, a compact screen decides multi-window support
  by whether that floor fits the split allocation — a value larger than half a phone
  deletes the split screen it was meant to protect. Narrow windows are absorbed in the UI
  instead: **icon columns are counted from the measured width** (`core/ui/TileGrid.kt`),
  because a split or freeform pane's width is unrelated to the device's screen width and
  `GridCells.Fixed(4)` puts 56dp icons in 32.5dp cells at a 240dp window. `GridCells.Adaptive`
  is the wrong tool — counting by minimum size alone *grows* to 5 or 6 columns on wide
  devices, changing the full-screen layout — so the count is capped at 4 with a 60dp floor
  per column, which keeps 4 columns on every real phone (360dp lands at 62.5dp per column)
  and first drops to 3 at 320dp. `TileGridTest` pins both the phone widths and the window
  widths. Dialogs sized to their content (`ConfirmDialog`, `CategoryEditDialog`,
  `AppearanceDialog`) scroll, or a short window pushes the buttons off-screen and leaves a
  confirmation that cannot be answered; the full-window ones hold a `LazyColumn` already.
  Entering split screen is not this app's business — system Recents owns it, so a
  third-party home does not change that path.
- **The drawer's long-press menu can uninstall.** `LauncherApps` has no delete API (`DELETE_PACKAGES` is signature-level), so it opens the system uninstaller with `ACTION_DELETE`; that screen takes the confirmation, so the launcher deliberately does not ask first and instead colours the item `ZColors.Danger`. **The manifest must declare `REQUEST_DELETE_PACKAGES`** (a normal permission, no runtime prompt): without it, at targetSdk 28 and above the uninstaller finishes the moment it starts and the caller sees success — on device this read as the button doing nothing at all, and no `try`/`catch` can see it. `UninstallPermissionTest` pins the declaration to the code path that needs it, because a build missing the permission is green everywhere except a real phone. The item is hidden where it could only fail or misfire: a preinstalled app (`FLAG_SYSTEM`) cannot be removed, though one carrying updates (`FLAG_UPDATED_SYSTEM_APP`) shows **`Uninstall updates`** instead; and **work profile apps never show it**, because the intent carries only a package name with no way to name the user, so a work app's uninstall could take the personal copy of the same package — those go through `App info`, whose `startAppDetailsActivity` does take a `UserHandle`. The rule is pure on `AppEntry.canUninstall` and pinned by `AppEntryUninstallTest`, since the failure mode is deleting the wrong app. `isSystem`/`hasSystemUpdate` are read from `LauncherActivityInfo.applicationInfo.flags`, not `PackageManager`, which cannot see across profiles; the list refreshes itself through the existing `LauncherApps` callback
- **An app moves between categories by being carried there.** Press an icon and slide it
  **sideways** and it lifts; drop it on a rail category to move it. The same icon also
  launches on a tap and enters removal mode on a press-and-hold, so all three are decided
  in **one** handler (`core/ui/AppDragGesture.kt`): layering `combinedClickable` over a
  drag detector runs two long-press clocks, and the hold fires while the finger is already
  carrying. The rule itself is pure in `core/ui/PressGesture.kt` (`PressGestureTest`), and
  after a long press wins the handler **eats the rest of the stream** — leave it and the
  release also registers as a tap, launching the app you just marked for removal. **Only
  horizontal movement starts a carry**: vertical is left to the grid's own scrolling, or a
  category past 4 columns could never be scrolled again, and the drop targets are on the
  left rail anyway. Coordinates are **window-based** — the icon is grabbed in the right-hand
  pane and dropped on the left rail, which have different parents — so `ConsoleScreen` owns
  the state (`ui/console/AppDragState.kt`) and the hit test is pure in `DropTargets.hit`
  (`DropTargetsTest`), with the source category excluded so dropping on itself does nothing
  and the catch-all not registered at all (its membership is derived, so a drop there would
  be undone by the next computation). The dropped app is not moved until an English Yes/No
  confirms it, and `CategoryRepository.moveApp` writes the removal and the addition in one
  update — two writes show the app belonging to neither for a frame.
- **Categories cannot share a name**, and one of them can collect what the others do not. `CategoryRules.nameTaken` compares names trimmed and case-folded — `Work` and `work ` as separate rows are indistinguishable on the rail — and is enforced in the add/rename dialog (inline error, Save dimmed), in `CategoryRepository.create`/`rename` as the last line of defence, and in the catalog bulk-add; a rename never collides with itself. The **Collect uncategorized apps** toggle in the Overview settings card adds a `Miscellaneous / Unknown` category whose membership is **derived, never stored**: `CategoryRules.catchAllPackages` computes "installed minus everything the other categories claim" on every emission, so putting an app elsewhere drops it from the list and taking it out puts it back, with no second write to keep in step — stored membership would need that write and would show the app in two places when it was missed. Because of that the catch-all hides `Select apps` and `Remove apps` and is marked `Automatic`; renaming, recolouring and deleting it still work (deleting flips the toggle off). Enabling it promotes an existing same-named category rather than adding a second one. `CategoryRulesTest` pins both rules, since neither failure raises an error — they just look like a duplicate row or an app in two places. **Web Insights reads the catch-all through `InsightCategories`, not through `packages`** — the flip side of derived membership is that a traffic-to-category map built from `AppCategory.packages` matches nothing for that category, which is how the log came to record those apps under a separate `Uncategorized` name while the toggle was on. The rules are pure: the catch-all is excluded from the explicit owner map (stale stored `packages` included), unclaimed rows take the catch-all itself as their bucket — its rail name and colour, a rename carried through — and `Uncategorized` is used only when the toggle is off; the fallback bucket always sorts last, or it buries the deliberate categories under the pile. `InsightCategoriesTest` pins it, since nothing throws: the only symptom is the name on a log row
- **The home-app row must not request a role it already holds.** `createRequestRoleIntent(ROLE_HOME)` for a role the app already has resolves, starts and finishes with no dialog, so on device the `Open home app settings` row did nothing at all. `DefaultLauncher.requestIntent` now returns `Settings.ACTION_HOME_SETTINGS` when `isDefault` is true, and `ConsoleViewModel.openHomeSettings` falls back to that screen and reports into the settings card rather than swallowing the failure — that row is the way back out when a broken build is the default home, so it failing silently is the worst case
- The category colour swatches are **one `CategoryColorPicker`** (`ConsoleDialogs.kt`) used by both the add dialog and rename/recolor. They used to be two implementations and the rename one was a plain `Row`: 15 swatches at 28dp do not fit on one line, so everything past the dialog's width was simply clipped and the colours looked fewer when changing than when adding. The `FlowRow` wrap is what makes all 15 reachable, not a cosmetic choice
- **The Party pane is a handheld-RPG-style game layered on normal use**: each rail category has one companion that gains EXP whenever one of that category's apps is launched *from the launcher* (`ConsoleViewModel.launch`, `AppDrawerViewModel.launch`, `GameViewModel.launch` — recorded only when `LauncherAppsDataSource.launch` returns true). Lv. n needs n³ EXP, evolution at 16/36, HP drains to "fainted" after 7 idle days and one launch revives it, the first 6 met companions form the party, the rest sit in the BOX, the status screen lists up to 4 of the category's apps as "moves" that launch them, and the trainer card's HP is the real battery level. **No real-game assets, names or type names** — they are someone else's IP; names come from a syllable table and sprites are generated from the category id (`domain/model/game/MonsterSpecies.kt`, `MonsterSprite.kt`), so neither is stored and a rename keeps the same companion. State lives in its **own DataStore** (`data/game/GameRepository.kt`, `game`) because it is written on every launch; membership is derived from the stored categories via `GameRules.categoriesOf` (catch-all included) rather than the installed-apps Flow, which reads empty while nothing subscribes. All rules are pure and pinned by `GameRulesTest` / `MonsterSpeciesTest`
- See `android-app/README.md` for the placement model, the Japanese app-name sorting
  limitation, and the launcher-specific manifest flags

`daily-update.yml` excludes `android-app/` (and `ios-app/`) from the Pages staging tar —
app sources are not published.

## Development Workflows

### Running the fetch script locally

```bash
pip install feedparser requests
python scripts/fetch_articles.py
```

Output is written to `data/articles.json`. The script prints per-feed counts and a total.

### Previewing the dashboard locally

Open `index.html` directly in a browser — no dev server required. If `data/articles.json` is empty or stale, run the fetch script first.

Some browsers block `fetch()` from `file://` URLs. To work around:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

### Triggering the workflow manually

Use the GitHub Actions UI → "Daily Zscaler Update & Deploy" → "Run workflow", or:

```bash
gh workflow run daily-update.yml
```

### Rebuilding the NotebookLM documentation set

```bash
pip install requests beautifulsoup4 lxml

# Weekly-equivalent incremental run — only changed articles are refetched
python scripts/build_help_docs.py

# Full rebuild of everything (~2 h, ~4,200 requests)
python scripts/build_help_docs.py --full

# One category, and a small slice for a quick sanity check
python scripts/build_help_docs.py --full --categories zdx --limit 8
```

Then upload the `notebooklm_docs/<category>/*.md` files as NotebookLM sources.
NotebookLM has no public API, so that upload step is manual — see
`notebooklm_docs/README.md`.

### Rebuilding the Zenith Community documentation set

```bash
pip install requests beautifulsoup4 lxml certifi

# Weekly-equivalent incremental run
python scripts/build_community_docs.py

# Full rebuild (~3,800 posts, ~20 min in api mode)
python scripts/build_community_docs.py --full

# Include answers and article bodies — reads the crawler-facing prerender,
# which means presenting a Googlebot UA. Read the warning first.
python scripts/build_community_docs.py --full --fetch-mode prerender

# Quick sanity check
python scripts/build_community_docs.py --full --categories zia --limit 5

# After tuning CATEGORIES / EXCLUDE_PATTERNS — re-buckets without re-crawling
python scripts/build_community_docs.py --recategorize
```

Current split of the 2,649 collected posts: `zia` 727, `other` 715, `zcc` 655,
`zpa` 230, `platform` 208, `api` 39, `branch` 36, `zdx` 28, `data_security` 6,
`deception` 5. The `other` bucket is genuinely cross-cutting forum chatter; tune
`CATEGORIES` and re-run `--recategorize` if it grows.

Then sync with the community-specific flags (see `docs/notebooklm-setup.md`) or
upload `community_docs/<category>/*.md` by hand — into the **`Zscaler_community`
notebook, not the help-docs one**.

### Adding a category to the documentation set

1. Add an entry to `CATEGORIES` in `build_help_docs.py`: `stem: (display name, [url prefixes])`
2. Run `python scripts/build_help_docs.py --full --categories <stem>` to build it
3. Articles matching no prefix fall into `other` — check that bucket after
   Zscaler adds a new product area to the sitemap

For `build_community_docs.py` the shape is `stem: (display name, [keywords])` and
matching is on title/slug/body rather than URL prefix, since community URLs carry
no product path. Order matters — the first matching category wins, so put the more
specific product (e.g. `zcc`) above the broader one (`zia`).

## Conventions

### Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/) prefixes:

```
feat:   new feature
fix:    bug fix
chore:  maintenance (deps, data updates, tooling)
docs:   documentation only
refactor: code restructure without behaviour change
```

Commit bodies may be written in Japanese.

### Python style

- No formatter or linter configured — follow the existing style in `fetch_articles.py`
- Type hints on function signatures where present; keep them
- Prefer `pathlib.Path` over `os.path`
- Error handling in feed fetching: catch broadly, print `[SKIP]`, return `None`/`[]` — do not raise

### Adding a new RSS feed

1. Determine if it is Zscaler-owned or third-party
2. Add to `ZSCALER_FEEDS` or `GENERAL_FEEDS` in `fetch_articles.py` with the correct `source`, `category`, and (for Zscaler feeds) `default_tags`
3. Run locally to verify articles appear and are categorised correctly

### Adding a new product tag

1. Add a new key to `PRODUCT_TAGS` in `fetch_articles.py` with associated keywords
2. Update the sidebar filter in `index.html` to include the new tag
3. Update `ZSCALER_FEEDS` `default_tags` entries if appropriate

### Modifying article schema

`data/articles.json` is the API contract between the Python script and the frontend. If you add or remove fields:
- Update `process_zscaler_feed` and `process_general_feed` in `fetch_articles.py`
- Update the card rendering and filter logic in `index.html`
- Regenerate `data/articles.json` locally and commit the updated file

## Constraints and Gotchas

- **No requirements.txt** — dependencies (`feedparser`, `requests`) are installed inline in the workflow. If adding new Python dependencies, update the `pip install` line in `daily-update.yml`.
- **`.gitignore` covers only `__pycache__/`, `_site/` and `output/`** — everything else in the repo is tracked. Avoid creating ephemeral files without adding them to `.gitignore` first.
- **`data/articles.json` is auto-committed** by the Actions bot. Avoid manually editing it; changes will be overwritten on the next run.
- **Deduplication is URL-based** via SHA-256 ID. Changing a feed's URL for an existing article will cause it to appear as a new entry.
- **General feeds are noisy** — `ZSCALER_KEYWORDS` and `PRODUCT_TAGS` keywords must stay conservative to avoid unrelated articles.
- **GitHub Pages serves a staged copy of the repo root** — `daily-update.yml` copies
  everything except `.git`, `_site`, `notebooklm_docs`, `community_docs` and
  `mslearn_docs` into
  `_site/` and publishes that. Do not place sensitive files at the top level, and keep
  both doc directories excluded: `notebooklm_docs` is a full-text reproduction of
  Zscaler's copyrighted documentation, and `community_docs` reproduces user posts
  including author display names. Neither may be served publicly (nor may
  `mslearn_docs`, a full-text copy of Microsoft Learn). **Adding a new doc
  directory means adding a matching `--exclude` to that `tar` command.** `api/` is the
  one generated directory published on purpose, which is why it carries excerpts and
  links only.
- **Every workflow that commits must push through `push_with_retry`** — a bare
  `git push` (or a retry loop whose last command is `sleep`) exits 0 when the push was
  rejected, so the job would stay green while the commit was silently dropped.
  `push_with_retry` rebases onto `origin/main` between attempts (a rejection is almost
  always another workflow having pushed first, which plain retries can never resolve)
  and returns 1 when it gives up. This is a latent hazard that was fixed before it
  ever bit: no commit has actually been lost — `main`'s ref chain is continuous from
  2026-07-19 onward and the activity API records no force push.
- **A shallow clone makes `git log` look like history is missing.** The container
  clones at limited depth, so commits outside that window simply are not present and a
  date-ranged `git log` shows a hole that does not exist. Run
  `git fetch --deepen=2000 origin main` (or `--unshallow`) before concluding anything
  about older history. Related trap: `git merge-base --is-ancestor <sha> origin/main`
  exits **128** when the object is not present locally, which is indistinguishable from
  the **1** that means "not an ancestor" — check `git cat-file -e <sha>` first, or an
  absent object reads as deleted history.
- **Scheduled pushes must not share a start minute** — `daily-update.yml` fires at
  `0 0 * * *`, so the weeklies were moved to 02:30 /
  03:30 UTC. GitHub also starts scheduled runs 1–4 hours late under load, so treat the
  cron as "no earlier than", never as a guaranteed time.
- **`notebooklm_docs/*.md` are machine-managed** — the `<!-- ZS-ARTICLE {…} -->` markers
  are how `build_help_docs.py` locates and replaces individual articles on an
  incremental run. Hand-editing a part file will be silently overwritten, and removing
  a marker orphans that article. `community_docs/*.md` works the same way with
  `<!-- ZS-POST {…} -->` markers.
- **The community `api` fetch mode cannot see answers** — Salesforce UI API excludes
  `FeedComment` and the custom objects' body fields from guest access. A question
  block will show `Answers: 5` with no answer text. This is a platform limit, not a
  bug; only `--fetch-mode prerender` closes it, at the cost of presenting a crawler
  User-Agent. `prerender` is therefore the default.
- **Article/Guide/Blog pages return a generic `<title>`** (`Article Details`), so the
  real title has to be read out of the rendered body — the line two after
  `posted an Article`. Falling back to the slug loses Japanese titles.
- **Sitemap slugs are percent-encoded** — `unquote()` them or Japanese titles arrive as
  `%E5%B9%B4…` and neither `CATEGORIES` nor `EXCLUDE_PATTERNS` match them.
- **`community.zscaler.com` omits its TLS intermediate** — certifi alone fails with
  `unable to get local issuer certificate`, in CI as well as locally. The fix is the
  committed `scripts/certs/community-zscaler-chain.pem`; do not work around it by
  disabling verification.
- **Aura `fwuid` rotates with every Salesforce release** — `AuraClient.bootstrap()`
  re-reads it from the shell HTML on each run. Never hardcode it.
- **NotebookLM cannot be automated** — it has no public API. The weekly workflow keeps
  the Markdown current; re-uploading the changed files into the notebook is a manual
  step. Read the job summary of `notebooklm-weekly.yml` to see which categories changed.
- **`view_type` matters** — `/zapi/fetch-data` returns `status: 301` with a valid body for
  relocated articles (accept it), and `swagger_article` with an empty `content` for API
  reference pages (follow `file_url` to the OpenAPI JSON). Listing pages such as
  `/bulletins` legitimately have no body and are skipped.
