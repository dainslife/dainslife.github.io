# dainslife (paper)

A from-scratch rebuild of dainslife.github.io as **one Jekyll site**: hub, AI news and Human-Slop share one layout (`_layouts/default.html`), one masthead (`_includes/masthead.html`) and one stylesheet (`assets/paper.css`). The design borrows the grammar of business dailies: newsprint ground, black rules, a centred nameplate with a dateline, column rules, serif headlines, small sans labels, and the model ranking set as a market-data table.

## Map

| Path | What |
|---|---|
| `index.md`, `en/index.md`, `ja/index.md` | Front pages (`layout: front`) |
| `ai-news/{,en/,ja/}` | Section front, Human-Slop, archive, tags, tag pages, en/ja feeds |
| `apps.md`, `en/apps.md`, `ja/apps.md` | 만드는 것 / Things I make / 作っているもの |
| `_posts`, `_english`, `_japanese` | Content (ko / en / ja), same file names across languages |
| `_data/i18n.yml` | Every screen string and section URL, three languages |
| `_data/rankings.yml`, `make*.yml`, `*tags.yml` | Copied snapshots from the current repo |
| `_includes/extract.html` | Pulls headline/dek out of a digest's list items for the front page |

Public URLs match the live site (`/`, `/en/`, `/ai-news/…`, `/ai-news/<date>/`, `/ai-news/human-slop/<slug>/`, `/ai-news/tag/<slug>/`, feeds). New: `/ja/`, `/apps/`, `/en/apps/`, `/ja/apps/`.

## Build

```bash
export LANG=en_US.UTF-8 PATH="/opt/homebrew/opt/ruby@3.3/bin:$PATH"
bundle install && bundle exec jekyll build --future
python3 -m http.server 8790 -d _site
```

## Not wired yet

- Rankings, tags and the apps list are static copies; the refresh scripts of the current repo are not ported.
- Digest section headings were normalised from `**1. …**` to `## 1. …` so every issue renders the same way.
- `.github/workflows/deploy.yml` runs `scripts/check.py`, builds, leak-checks and deploys `_site` to Pages on every push to `main`.
