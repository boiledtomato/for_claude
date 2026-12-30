# Zscaler Release Notes API (v1)

A static, machine-readable feed of **every Zscaler service's release notes**, with the
date each feature reached each cloud. Zscaler publishes release notes as pages in a
React SPA; nothing official is queryable. This is built from the same
`help.zscaler.com` data `scripts/weekly_release_digest.py` already collects for the
weekly mail, which until now was discarded after sending.

Served from GitHub Pages — no auth, no rate limit, no server:

```
https://<owner>.github.io/<repo>/api/v1/releases/
```

(The owner is never hardcoded: `feed.json` builds its absolute URLs from
`GITHUB_REPOSITORY`, so a fork or a move does not leave the feed pointing at someone
else's site. Override with `RELEASE_API_SITE_URL`.)

## Endpoints

| Path | What it holds |
|---|---|
| `index.json` | Discovery: every week and product, with counts and `last_deployed` |
| `feed.json` | [JSON Feed 1.1](https://jsonfeed.org/version/1.1) — the 50 most recent entries, readable in any feed reader |
| `weeks/<YYYY-MM-DD>.json` | One collection week, all products |
| `products/<product>.json` | One product's 300 most recent entries, newest first |

`<YYYY-MM-DD>` is the week's **Friday**, not an ISO week number: the collection window
is Saturday–Friday JST and does not line up with ISO weeks, so `2026-W52` would be a
lie. `<product>` is the first segment of the help-site path (`zia`, `zpa`, `zdx`,
`zscaler-client-connector`, …) — the same key `index.json` lists.

## Entry schema

Every entry, in every file, has this shape:

```json
{
  "id": "/zia/release-upgrade-summary-2026#12345",
  "entry_id": "12345",
  "product": "zia",
  "product_name": "ZIA (Internet & SaaS)",
  "title": "URL Filtering Policy Enhancements",
  "version": "6.2",
  "kind": "new-features",
  "status": "available",
  "status_label": "GA",
  "axis": "cloud",
  "targets": ["zscaler.net", "zscalerthree.net"],
  "deployments": [
    {"target": "zscaler.net",      "target_id": "128", "date": "2026-12-22"},
    {"target": "zscalerthree.net", "target_id": "130", "date": "2026-12-25"}
  ],
  "first_deployed": "2026-12-22",
  "last_deployed": "2026-12-25",
  "late": false,
  "url": "https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=…&deployment_date=…&id=12345",
  "source_page": {"path": "/zia/release-upgrade-summary-2026", "title": "…"},
  "summary": "One-line excerpt, max 300 characters, plain text."
}
```

- **`deployments` is the point of this API.** Clouds roll out on different days —
  `zscalerthree.net` often a week behind `zscaler.net` — so one feature carries one
  deployment record per cloud it has reached, sorted by date. `axis` is `cloud` for
  most products and `os` for ZCC, whose release notes are keyed by operating system
  instead.
- **`id` is stable** (`<page path>#<entry id>`) and is what to deduplicate on. The same
  feature reappears in a later week when it reaches another cloud; the later record is
  the fuller one.
- **`late: true`** means the entry was published after its deployment date had already
  passed — Friday's own deployments usually appear the following week this way.
- **`url`** deep-links to the exact entry on the help site, with its cloud and date.

## What is deliberately not here

**No body text.** Entries carry a ≤300-character `summary` and a link, never the full
release note. `notebooklm_docs/` is excluded from GitHub Pages because it reproduces
Zscaler's copyrighted documentation in full; publishing release-note bodies here would
be the same thing through a different door. `build_release_api.py --full-text` can
generate bodies for local use, and `validate_repo.py` fails the build if such a file is
ever committed.

No translations either — the Japanese summaries the weekly mail carries are generated
per-send and are not part of the contract.

## How it is built

The **week files are the storage**, not a cache: `index.json`, `feed.json` and
`products/*.json` are all derived from them, the same way `notebooklm_docs/` part files
are both the deliverable and the store. So the derived files can be rebuilt with no
network access:

```bash
python scripts/build_release_api.py --rebuild
```

`weekly_release_digest.py` writes the current week and then rebuilds, on every Friday
run. `--backfill-from` populates history the same way. Pass `--no-api` to skip.

Files are only rewritten when their content actually changes, and `index.json`'s
`generated` timestamp does not move on its own, so a diff on this directory always
means a real change.

## Stability

`api_version` is `1.0`. Fields may be **added** without a version bump; a removal or a
meaning change gets `api/v2/`. `index.json`'s `weeks` and `products` arrays are ordered
(newest week first; products in the weekly digest's own order), but treat ordering as a
convenience, not a guarantee.
