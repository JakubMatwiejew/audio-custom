# AI / search visibility audit

Monthly, read-only measurement of how audiocustom.pl looks to search engines and AI assistants.
First run and full method: `.work/ai-visibility-2026-12.md` (on branch `audit/ai-visibility-2026-12`).

## 1. Technical measurement (stdlib Python, ~3 min, ≥1 s between requests)

```sh
python3 tools/ai_audit/audit.py --out .work/ai-visibility-$(date +%Y-%m)
```

Fetches every page (default list + sitemap) as a browser, Googlebot, Bingbot, GPTBot, ChatGPT-User,
OAI-SearchBot, ClaudeBot and PerplexityBot, without JavaScript. Writes `summary.md`, `fetch_matrix.csv`,
`pages.json`, `site.json` and `raw/` into the output folder. On python.org builds for macOS the script
falls back to `/etc/ssl/cert.pem` for TLS roots.

## 2. Lighthouse (optional, outside the repo)

```sh
T=$(mktemp -d) && (cd $T && npm i lighthouse@12 --silent)
for p in "" space-echo-re-201-panel/ mpc2000xl-enclosure/ waitlist/; do
  n=${p%/}; $T/node_modules/.bin/lighthouse "https://audiocustom.pl/$p" --quiet \
    --chrome-flags="--headless=new" --only-categories=performance,seo,accessibility,best-practices \
    --output=json --output-path=".work/ai-visibility-$(date +%Y-%m)/lighthouse/${n:-home}.json"
done
```

## 3. Search panel and assistant test

Run every query in `queries.txt` through web search, note the date and time, the top 10 domains and
whether audiocustom.pl appears. Then repeat the assistant test (section C of the report) with the
same buyer intents, so months can be compared.
