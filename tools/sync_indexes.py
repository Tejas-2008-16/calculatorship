#!/usr/bin/env python3
"""Sync blog.html cards, sitemap.xml and search-index.json with article pages.
Usage: python3 tools/sync_indexes.py <slug> [<slug> ...] [--dry-run]
Existing entries are updated; missing ones are added. Never weaken."""
import sys, re, json
from datetime import datetime
from bs4 import BeautifulSoup

dry = "--dry-run" in sys.argv
slugs = [a.replace(".html", "") for a in sys.argv[1:] if not a.startswith("--")]
blog = open("blog.html", encoding="utf-8").read()
sm = open("sitemap.xml", encoding="utf-8", newline="").read()
idx_text = open("search-index.json", encoding="utf-8").read()
idx = json.loads(idx_text)
changes = {"blog_updated": 0, "blog_added": 0, "sitemap_updated": 0, "sitemap_added": 0, "index_updated": 0, "index_added": 0}

def nice(d): return datetime.strptime(d, "%Y-%m-%d").strftime("%-d %b %Y")
def esc(s): return s.replace("<", "&lt;")

for slug in slugs:
    s = BeautifulSoup(open(f"{slug}.html", encoding="utf-8").read(), "html.parser")
    art = s.find("article", class_="article-main")
    title = s.title.get_text(strip=True)
    h1 = art.find("h1").get_text(" ", strip=True)
    summary = art.find(class_="article-summary").get_text(" ", strip=True)
    cat = art.find(class_="article-cat").get_text(strip=True)
    times = [t["datetime"] for t in art.find(class_="byline").find_all("time")]
    pub, upd = times[0], times[-1]
    label = f"Updated {nice(upd)}" if upd != pub else f"Published {nice(pub)}"
    lastmod = upd
    pat = re.compile(r'(<article class="v3-article-row" data-blog-cat=")[^"]*("><span class="v3-row-cat">)[^<]*(</span><div class="v3-row-main"><h3><a href="/%s">).*?(</a></h3><p>).*?(</p></div><span class="v3-row-date">)[^<]*(</span></article>)' % re.escape(slug), re.S)
    if pat.search(blog):
        blog = pat.sub(lambda m: f"{m[1]}{cat}{m[2]}{cat}{m[3]}{esc(h1)}{m[4]}{esc(summary)}{m[5]}{label}{m[6]}", blog, count=1)
        changes["blog_updated"] += 1
    else:
        card = f'<article class="v3-article-row" data-blog-cat="{cat}"><span class="v3-row-cat">{cat}</span><div class="v3-row-main"><h3><a href="/{slug}">{esc(h1)}</a></h3><p>{esc(summary)}</p></div><span class="v3-row-date">{label}</span></article>'
        i = blog.index('<article class="v3-article-row"')
        blog = blog[:i] + card + blog[i:]
        changes["blog_added"] += 1
    sp = re.compile(r"(<loc>https://www\.calculatorship\.in/%s</loc><lastmod>)[^<]*(</lastmod>)" % re.escape(slug))
    if sp.search(sm):
        sm = sp.sub(lambda m: f"{m[1]}{lastmod}{m[2]}", sm, count=1); changes["sitemap_updated"] += 1
    else:
        entry = f"  <url><loc>https://www.calculatorship.in/{slug}</loc><lastmod>{lastmod}</lastmod></url>\r\n"
        locs = list(re.finditer(r"  <url><loc>https://www\.calculatorship\.in/([^<]*)</loc>", sm))
        pos = next((m.start() for m in locs if m.group(1) and m.group(1) > slug), sm.index("</urlset>"))
        sm = sm[:pos] + entry + sm[pos:]; changes["sitemap_added"] += 1
    desc = (s.find("meta", attrs={"name": "description"}) or {}).get("content", summary)
    hit = next((e for e in idx if e["url"] == f"/{slug}"), None)
    if hit:
        hit.update({"title": title, "h1": h1, "description": desc}); changes["index_updated"] += 1
    else:
        idx.append({"title": title, "h1": h1, "url": f"/{slug}", "category": "Guide", "description": desc,
                    "tags": [w for w in re.findall(r"[a-z0-9]+", h1.lower()) if len(w) > 2][:6]}); changes["index_added"] += 1

print(changes)
if not dry:
    open("blog.html", "w", encoding="utf-8").write(blog)
    open("sitemap.xml", "w", encoding="utf-8", newline="").write(sm)
    open("search-index.json", "w", encoding="utf-8").write(json.dumps(idx, indent=2) + "\n")
