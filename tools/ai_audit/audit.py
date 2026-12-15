#!/usr/bin/env python3
"""AI / search visibility audit of audiocustom.pl (technical part, section A).

Stdlib only. Read-only: sends GET/HEAD requests to the live site, writes results locally.

Usage (from the repo root):
    python3 tools/ai_audit/audit.py --out .work/ai-visibility-YYYY-MM
    python3 tools/ai_audit/audit.py --site https://audiocustom.pl --delay 1.0 --out DIR

Writes to DIR:
    fetch_matrix.csv   page x user agent: status, bytes, visible text length, sha256, TTFB
    pages.json         per-page SEO facts (h1, title, meta, canonical, og, twitter, JSON-LD, images, links)
    site.json          robots.txt per bot, sitemap check, llms.txt, redirects, 404, og:image sizes
    summary.md         criteria table (OK / do poprawy) generated from the data above
    raw/               raw HTML per page x UA (to diff later)

Repeat monthly with a new --out directory and compare summary.md files.
"""
import argparse
import csv
import hashlib
import html
import json
import os
import re
import ssl
import struct
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

UAS = {
    "browser": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "googlebot": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "bingbot": "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "gptbot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.2; +https://openai.com/gptbot",
    "chatgpt-user": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot",
    "oai-searchbot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot",
    "claudebot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)",
    "perplexitybot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
}
# robots.txt tokens checked (some bots only matter for robots, not fetched)
ROBOT_TOKENS = ["Googlebot", "Bingbot", "GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot",
                "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended",
                "Applebot-Extended", "CCBot"]
DEFAULT_PAGES = ["/", "/space-echo-re-201-panel/", "/chorus-echo-re-301-panel/", "/mpc2000xl-enclosure/",
                 "/makers/", "/parts/", "/waitlist/", "/privacy/"]
TEXT_MIN = 300


def _ssl_context():
    """Default CA store; python.org builds on macOS ship without one, so fall back to the system bundle."""
    ctx = ssl.create_default_context()
    if not ctx.get_ca_certs():
        for f in (os.environ.get("SSL_CERT_FILE"), "/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
            if f and os.path.exists(f):
                ctx.load_verify_locations(f)
                break
    return ctx


CTX = _ssl_context()


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER_NR = urllib.request.build_opener(NoRedirect, urllib.request.HTTPSHandler(context=CTX))
OPENER = urllib.request.build_opener(urllib.request.HTTPSHandler(context=CTX))
_last = [0.0]
DELAY = [1.0]


def fetch(url, ua="browser", method="GET", follow=True, rng=None):
    """Returns dict(status, headers, body, ttfb, total, final_url, error)."""
    wait = DELAY[0] - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    hdrs = {"User-Agent": UAS.get(ua, ua), "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
            "Accept-Language": "en,pl;q=0.8"}
    if rng:
        hdrs["Range"] = rng
    req = urllib.request.Request(url, headers=hdrs, method=method)
    t0 = time.time()
    out = {"url": url, "ua": ua, "status": None, "headers": {}, "body": b"", "ttfb": None, "total": None,
           "final_url": url, "error": None}
    try:
        resp = (OPENER if follow else OPENER_NR).open(req, timeout=20)
    except urllib.error.HTTPError as e:
        resp = e
    except Exception as e:  # noqa
        out["error"] = repr(e)
        _last[0] = time.time()
        return out
    out["ttfb"] = round(time.time() - t0, 3)
    out["status"] = resp.status if hasattr(resp, "status") else resp.code
    out["headers"] = {k.lower(): v for k, v in resp.headers.items()}
    try:
        out["body"] = resp.read() if method == "GET" else b""
    except Exception as e:  # noqa
        out["error"] = repr(e)
    out["total"] = round(time.time() - t0, 3)
    out["final_url"] = resp.geturl() if hasattr(resp, "geturl") else url
    _last[0] = time.time()
    return out


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text = []
        self.skip = 0
        self.title = ""
        self._in_title = False
        self._title_done = False
        self._in_body = False
        self.h1 = []
        self._h1 = None
        self.h2 = 0
        self.meta = {}
        self.links_rel = []
        self.a = []
        self.imgs = []
        self.lang = None
        self.jsonld = []
        self._script = None
        self.forms = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        if tag in ("script", "style", "noscript", "template"):
            self.skip += 1
            if tag == "script" and a.get("type") == "application/ld+json":
                self._script = []
        if tag == "title" and not self._title_done and not self._in_body:
            self._in_title = True
        if tag == "body":
            self._in_body = True
        if tag == "h1":
            self._h1 = []
        if tag == "h2":
            self.h2 += 1
        if tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta.setdefault(key.lower(), a.get("content", ""))
        if tag == "link":
            self.links_rel.append(a)
        if tag == "a" and "href" in a:
            self.a.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
        if tag == "form":
            self.forms += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "template"):
            self.skip = max(0, self.skip - 1)
            if tag == "script" and self._script is not None:
                self.jsonld.append("".join(self._script))
                self._script = None
        if tag == "title" and self._in_title:
            self._in_title = False
            self._title_done = True
        if tag == "h1" and self._h1 is not None:
            self.h1.append(re.sub(r"\s+", " ", "".join(self._h1)).strip())
            self._h1 = None

    def handle_data(self, d):
        if self._script is not None:
            self._script.append(d)
        if self._in_title:
            self.title += d
        if self.skip:
            return
        if self._h1 is not None:
            self._h1.append(d)
        self.text.append(d)

    def visible_text(self):
        return re.sub(r"\s+", " ", " ".join(self.text)).strip()


def parse(body):
    p = Page()
    p.feed(body.decode("utf-8", "replace"))
    return p


def image_size(data):
    """(w, h) for PNG/JPEG/WebP/GIF bytes, else None."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", data[6:10])
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        if data[12:16] == b"VP8X":
            return (int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1)
        return None
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            m = data[i + 1]
            if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return (w, h)
            seg = struct.unpack(">H", data[i + 2:i + 4])[0]
            i += 2 + seg
    return None


def jsonld_types(obj, acc):
    if isinstance(obj, dict):
        t = obj.get("@type")
        if t:
            acc.append({"type": t, "id": obj.get("@id"), "keys": sorted(obj.keys())})
        for v in obj.values():
            jsonld_types(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            jsonld_types(v, acc)


def norm_path(site, href, base):
    u = urllib.parse.urljoin(base, href)
    pu = urllib.parse.urlparse(u)
    if pu.scheme not in ("http", "https") or pu.netloc not in (urllib.parse.urlparse(site).netloc,):
        return None
    return pu.path or "/"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="https://audiocustom.pl")
    ap.add_argument("--out", required=True)
    ap.add_argument("--delay", type=float, default=1.0)
    ap.add_argument("--uas", default=",".join(UAS))
    args = ap.parse_args()
    DELAY[0] = max(1.0, args.delay)
    site = args.site.rstrip("/")
    host = urllib.parse.urlparse(site).netloc
    out = args.out
    os.makedirs(os.path.join(out, "raw"), exist_ok=True)
    started = time.strftime("%Y-%m-%d %H:%M:%S %Z")
    log = lambda *m: print(*m, file=sys.stderr, flush=True)  # noqa

    # ---- site-level: robots, sitemap, llms
    site_info = {"site": site, "started": started}
    r = fetch(site + "/robots.txt")
    if r["error"]:
        sys.exit(f"cannot fetch {site}/robots.txt: {r['error']}")
    robots_txt = r["body"].decode("utf-8", "replace")
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines())
    site_info["robots"] = {"status": r["status"], "body": robots_txt,
                           "sitemaps": rp.site_maps() or [],
                           "allowed": {t: rp.can_fetch(t, site + "/") for t in ROBOT_TOKENS}}
    sm = fetch(site + "/sitemap.xml")
    sm_body = sm["body"].decode("utf-8", "replace")
    locs = re.findall(r"<loc>(.*?)</loc>", sm_body)
    page_locs = [l for l in locs if not re.search(r"\.(jpe?g|png|webp|gif)$", l)]
    img_locs = [l for l in locs if l not in page_locs]
    lastmods = re.findall(r"<lastmod>(.*?)</lastmod>", sm_body)
    sm_checks = []
    for l in locs:
        x = fetch(l, method="HEAD", follow=False)
        sm_checks.append({"loc": l, "status": x["status"], "location": x["headers"].get("location")})
    site_info["sitemap"] = {"status": sm["status"], "urls": len(page_locs), "images": len(img_locs),
                            "lastmod_count": len(lastmods), "lastmods": sorted(set(lastmods)),
                            "checks": sm_checks,
                            "bad": [c for c in sm_checks if c["status"] != 200]}
    for name in ("llms.txt", "llms-full.txt", ".well-known/security.txt", "humans.txt"):
        x = fetch(f"{site}/{name}")
        site_info.setdefault("extra_files", {})[name] = {
            "status": x["status"], "content_type": x["headers"].get("content-type"),
            "bytes": len(x["body"])}
    # redirects
    redir = []
    bare = host[4:] if host.startswith("www.") else host
    tests = [f"http://{bare}/", f"https://www.{bare}/", f"http://www.{bare}/",
             f"https://www.{bare}/makers/", f"{site}/makers", f"{site}/space-echo-re-201-panel",
             f"{site}/index.html", f"{site}/this-page-does-not-exist-audit/"]
    for u in tests:
        x = fetch(u, method="GET", follow=False)
        redir.append({"url": u, "status": x["status"], "location": x["headers"].get("location"),
                      "hsts": x["headers"].get("strict-transport-security"), "error": x["error"]})
    site_info["redirects"] = redir

    # ---- pages
    pages = list(DEFAULT_PAGES)
    for l in page_locs:
        p = urllib.parse.urlparse(l).path
        if p not in pages:
            pages.append(p)
    site_info["pages_not_in_sitemap"] = [p for p in DEFAULT_PAGES if site + p not in page_locs]
    uas = [u for u in args.uas.split(",") if u]
    matrix = []
    pages_info = {}
    for p in pages:
        url = site + p
        hashes = {}
        for ua in uas:
            log("GET", p, ua)
            x = fetch(url, ua=ua)
            body = x["body"]
            fn = os.path.join(out, "raw", (p.strip("/").replace("/", "_") or "home") + f"__{ua}.html")
            with open(fn, "wb") as fh:
                fh.write(body)
            pg = parse(body) if body else None
            tl = len(pg.visible_text()) if pg else 0
            h = hashlib.sha256(body).hexdigest()[:16]
            hashes[ua] = h
            matrix.append({"page": p, "ua": ua, "status": x["status"], "bytes": len(body), "text_len": tl,
                           "text_ok": tl > TEXT_MIN, "sha256_16": h, "ttfb_s": x["ttfb"],
                           "server": x["headers"].get("server"), "cache": x["headers"].get("x-cache"),
                           "error": x["error"]})
            if ua == "browser":
                base_body, base_pg, base_hdr = body, pg, x["headers"]
        pg = base_pg
        info = {"url": url, "same_html_all_uas": len(set(hashes.values())) == 1, "hashes": hashes,
                "bytes": len(base_body), "content_encoding": base_hdr.get("content-encoding"),
                "cache_control": base_hdr.get("cache-control")}
        if pg:
            ld_blocks, ld_errors, ld_types = [], [], []
            for b in pg.jsonld:
                try:
                    j = json.loads(b)
                    ld_blocks.append(j)
                    jsonld_types(j, ld_types)
                except Exception as e:  # noqa
                    ld_errors.append(repr(e))
            canon = [l.get("href") for l in pg.links_rel if "canonical" in l.get("rel", "").split()]
            alts = [{"hreflang": l.get("hreflang"), "href": l.get("href")} for l in pg.links_rel
                    if "alternate" in l.get("rel", "").split() and l.get("hreflang")]
            internal = sorted({q for q in (norm_path(site, h, url) for h in pg.a) if q})
            external = sorted({h for h in pg.a if h.startswith("http") and host not in h})
            imgs = [{"src": i.get("src"), "alt": i.get("alt"), "has_alt": "alt" in i,
                     "width": i.get("width"), "height": i.get("height"), "loading": i.get("loading"),
                     "fetchpriority": i.get("fetchpriority")} for i in pg.imgs]
            text = pg.visible_text()
            info.update({
                "lang": pg.lang, "title": html.unescape(pg.title.strip()), "title_len": len(pg.title.strip()),
                "description": pg.meta.get("description"), "description_len": len(pg.meta.get("description") or ""),
                "robots_meta": pg.meta.get("robots"),
                "h1": pg.h1, "h1_count": len(pg.h1), "h2_count": pg.h2,
                "canonical": canon, "hreflang": alts,
                "og": {k: v for k, v in pg.meta.items() if k.startswith("og:")},
                "twitter": {k: v for k, v in pg.meta.items() if k.startswith("twitter:")},
                "jsonld_blocks": len(pg.jsonld), "jsonld_errors": ld_errors, "jsonld_types": ld_types,
                "jsonld": ld_blocks,
                "internal_links": internal, "external_links": external,
                "images": imgs, "forms": pg.forms,
                "text_len": len(text), "text_head": text[:600],
                "mentions": {k: bool(re.search(v, text, re.I)) for k, v in {
                    "price": r"(€|eur\b|pln|zł|\$|usd|price)", "shipping": r"ship", "lead_time": r"(week|day|lead time)",
                    "email": r"@[a-z0-9-]+\.[a-z]", "poland": r"poland|polska", "waitlist": r"waitlist",
                    "contact": r"contact"}.items()},
            })
        pages_info[p] = info

    # ---- link graph from / (no JS)
    graph = {p: pages_info[p].get("internal_links", []) for p in pages_info}
    seen, todo = {"/"}, ["/"]
    while todo:
        cur = todo.pop()
        for q in graph.get(cur, []):
            if q in graph and q not in seen:
                seen.add(q)
                todo.append(q)
    site_info["reachable_from_home"] = sorted(seen)
    site_info["unreachable_from_home"] = sorted(set(graph) - seen)
    site_info["links_to_waitlist"] = sorted(p for p in graph if "/waitlist/" in graph[p])
    site_info["waitlist_links_to"] = graph.get("/waitlist/", [])

    # ---- og images + page images weight
    og_seen, img_meta = {}, {}
    for p, info in pages_info.items():
        u = (info.get("og") or {}).get("og:image")
        if u and u not in og_seen:
            x = fetch(u)
            og_seen[u] = {"status": x["status"], "bytes": len(x["body"]),
                          "size": image_size(x["body"]) if x["body"] else None,
                          "type": x["headers"].get("content-type")}
        for im in info.get("images", []):
            src = urllib.parse.urljoin(info["url"], im["src"] or "")
            if src and src not in img_meta:
                x = fetch(src)
                img_meta[src] = {"status": x["status"], "bytes": len(x["body"]),
                                 "size": image_size(x["body"]) if x["body"] else None}
            im["abs"] = src
            im.update({"bytes": img_meta[src]["bytes"], "natural": img_meta[src]["size"],
                       "status": img_meta[src]["status"]})
        info["img_bytes_total"] = sum(i.get("bytes", 0) for i in info.get("images", []))
    site_info["og_images"] = og_seen

    # ---- write
    with open(os.path.join(out, "fetch_matrix.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(matrix[0].keys()))
        w.writeheader()
        w.writerows(matrix)
    with open(os.path.join(out, "pages.json"), "w") as fh:
        json.dump(pages_info, fh, indent=2, ensure_ascii=False)
    site_info["finished"] = time.strftime("%Y-%m-%d %H:%M:%S %Z")
    with open(os.path.join(out, "site.json"), "w") as fh:
        json.dump(site_info, fh, indent=2, ensure_ascii=False)
    with open(os.path.join(out, "summary.md"), "w") as fh:
        fh.write(summary(site, matrix, pages_info, site_info))
    log("done ->", out)


def summary(site, matrix, pages, s):
    L = [f"# Audit {site} — {s['started']}", ""]
    L.append("## Fetch matrix (status / visible text chars)")
    uas = sorted({m["ua"] for m in matrix}, key=list(UAS).index)
    L.append("| page | " + " | ".join(uas) + " | same HTML |")
    L.append("|---|" + "---|" * (len(uas) + 1))
    for p in pages:
        row = {m["ua"]: m for m in matrix if m["page"] == p}
        cells = [f"{row[u]['status']} / {row[u]['text_len']}{'' if row[u]['text_ok'] else ' ⚠'}" for u in uas]
        L.append(f"| {p} | " + " | ".join(cells) + f" | {'tak' if pages[p]['same_html_all_uas'] else 'NIE'} |")
    L += ["", "## Per page", "| page | H1 | title (len) | desc len | canonical | lang | og:image | twitter | JSON-LD types | imgs no alt | img KB |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for p, i in pages.items():
        types = sorted({t["type"] if isinstance(t["type"], str) else "/".join(t["type"]) for t in i.get("jsonld_types", [])})
        noalt = sum(1 for im in i.get("images", []) if not im["has_alt"])
        L.append(f"| {p} | {i.get('h1_count')} | {i.get('title')} ({i.get('title_len')}) | {i.get('description_len')} | "
                 f"{'ok' if i.get('canonical') == [site + p] else i.get('canonical')} | {i.get('lang')} | "
                 f"{'ok' if (i.get('og') or {}).get('og:image') else '—'} | {(i.get('twitter') or {}).get('twitter:card', '—')} | "
                 f"{', '.join(types) or '—'} | {noalt} | {i.get('img_bytes_total', 0) // 1024} |")
    L += ["", "## Site", f"- robots.txt {s['robots']['status']}, sitemaps: {s['robots']['sitemaps']}",
          "- bots allowed: " + ", ".join(f"{k}={'yes' if v else 'NO'}" for k, v in s['robots']['allowed'].items()),
          f"- sitemap: {s['sitemap']['urls']} pages, lastmod {s['sitemap']['lastmods']}, non-200: {s['sitemap']['bad']}",
          f"- pages missing from sitemap: {s['pages_not_in_sitemap']}",
          "- extra files: " + ", ".join(f"{k}={v['status']}" for k, v in s['extra_files'].items()),
          f"- unreachable from / without JS: {s['unreachable_from_home']}",
          f"- pages linking to /waitlist/: {s['links_to_waitlist']}",
          "- og:image: " + "; ".join(f"{u.rsplit('/', 1)[-1]} {v['status']} {v['size']} {v['bytes'] // 1024}KB" for u, v in s['og_images'].items()),
          "", "## Redirects", "| url | status | location | HSTS |", "|---|---|---|---|"]
    for r in s["redirects"]:
        L.append(f"| {r['url']} | {r['status']} | {r['location'] or ''} | {'yes' if r['hsts'] else 'no'} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
