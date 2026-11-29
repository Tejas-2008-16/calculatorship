#!/usr/bin/env python3
"""
Phase 10: Sovereign Treasury & Editorial Reference Redesign (v7.0)
Guided by frontend-design SKILL.md:
- Eliminates warm-cream + generic green SaaS box-soup defaults.
- Deploys Daylight Paper (#FFFFFF) + Cool Mist Bands (#F3F6FA) + Deep Sovereign Navy Masthead (#0B2545).
- Adds .has-overlap on .calc-hero above .calc-switcher-wrapper so switcher & workbench anchor onto the navy masthead.
- Removes AI template chrome: trailing '->' / '→' arrows on links/CTAs, ALL-CAPS CSS transforms, and middle-dot metadata chains.
- Preserves ALL protected AdSense, GSC, and gated GA4 tags verbatim against audit/baseline-snippets.json.
"""

import glob
import json
import os
import re
from bs4 import BeautifulSoup

with open("audit/baseline-snippets.json", encoding="utf-8") as f:
    BASELINE = json.load(f)

CRITICAL_CSS_V7 = (
    '<style id="critical-css">'
    "@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url('/fonts/inter-regular.woff2') format('woff2'),url('/fonts/inter.woff2') format('woff2')}"
    "@font-face{font-family:'Inter';font-style:normal;font-weight:600 700;font-display:swap;src:url('/fonts/inter-semibold.woff2') format('woff2'),url('/fonts/inter.woff2') format('woff2')}"
    ":root{--bg-page:#FFFFFF;--bg-band:#F3F6FA;--bg-surface:#FFFFFF;--bg-card:#FFFFFF;--bg-subtle:#EEF2F7;--hero-bg:#0B2545;--hero-text:#FFFFFF;--hero-muted:#CBD8E6;--text-primary:#0D1B2A;--text-secondary:#334155;--text-muted:#5B6B7C;--accent:#0E4D7B;--accent-hover:#093657;--accent-soft:#EBF3FA;--gain:#047857;--border-soft:#DCE3EB;--border-medium:#BCC7D4;--font-sans:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}"
    '[data-theme="dark"]{--bg-page:#09111A;--bg-band:#0E1924;--bg-surface:#121F2D;--bg-card:#121F2D;--bg-subtle:#182839;--hero-bg:#050C14;--hero-text:#F8FAFC;--hero-muted:#9FB2C6;--text-primary:#F1F5F9;--text-secondary:#CBD5E1;--text-muted:#93A5B8;--accent:#38BDF8;--accent-hover:#7DD3FC;--accent-soft:rgba(56,189,248,0.12);--gain:#34D399;--border-soft:#1E3246;--border-medium:#2E4760}'
    "*,*::before,*::after{box-sizing:border-box}"
    "body{margin:0;padding:0;background:var(--bg-page);color:var(--text-primary);font-family:var(--font-sans);font-size:clamp(1rem,.96rem + .16vw,1.0625rem);line-height:1.66;overflow-x:hidden}"
    ".site-header{position:sticky;top:0;z-index:1000;min-height:62px;background:var(--bg-page);border-bottom:1px solid var(--border-soft)}"
    ".header-inner{max-width:1200px;margin:0 auto;padding:0 clamp(14px,2.5vw,28px);min-height:62px;display:flex;align-items:center;justify-content:space-between;gap:16px}"
    ".brand img{height:31px;width:auto;display:block}.main-nav{display:flex;align-items:center;gap:20px}.nav-dropdown-menu{display:none}.nav-toggle{display:none}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}"
    ".article-header,.calc-hero{background:var(--hero-bg);color:var(--hero-text);padding:28px 28px;border-bottom:3px solid var(--accent)}"
    "@media(max-width:960px){.main-nav{display:none}.nav-toggle{display:inline-flex}}"
    "</style>\n"
    '<link href="/style.css?v=7.0" media="print" onload="this.media=\'all\'" rel="stylesheet"/>\n'
    '<noscript><link href="/style.css?v=7.0" rel="stylesheet"/></noscript>'
)


def compile_assets():
    css_src = open("style.src.css", encoding="utf-8").read()
    css_min = re.sub(r"/\*.*?\*/", "", css_src, flags=re.DOTALL)
    css_min = re.sub(r"\s+", " ", css_min)
    css_min = re.sub(r"\s*([{:;,}])\s*", r"\1", css_min).strip()
    with open("style.css", "w", encoding="utf-8") as f:
        f.write(css_min + "\n")

    js_src = open("theme.src.js", encoding="utf-8").read()
    lines = []
    in_block = False
    for ln in js_src.splitlines():
        st = ln.strip()
        if st.startswith("/*"):
            if "*/" not in st:
                in_block = True
            continue
        if in_block:
            if "*/" in st:
                in_block = False
            continue
        if st.startswith("//"):
            continue
        if st:
            lines.append(st)
    with open("theme.js", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Compiled v7.0 style.css ({len(css_min)} bytes) & theme.js ({sum(len(x) for x in lines)} bytes).")


def check_and_save(fname, text):
    entry = BASELINE.get(fname)
    if entry:
        for key in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
            for snip in entry.get(key, []):
                if snip not in text:
                    raise AssertionError(f"PROTECTED SNIPPET DRIFT in {fname} ({key}): {snip[:70]}")
    with open(fname, "w", encoding="utf-8") as f:
        f.write(text)


def strip_ai_arrows_from_links(soup):
    changed = 0
    for a in soup.find_all("a"):
        if a.string and "→" in a.string:
            new_s = re.sub(r"\s*→\s*$", "", a.string).strip()
            if new_s != a.string:
                a.string = new_s
                changed += 1
        elif a.find(string=True) and len(list(a.children)) == 1:
            txt = a.get_text()
            if txt.rstrip().endswith("→"):
                a.string = re.sub(r"\s*→\s*$", "", txt).strip()
                changed += 1
    return changed


def polish_page(fn):
    raw = open(fn, encoding="utf-8").read()
    head_end = raw.find("</head>")
    assert head_end != -1, f"Missing </head> in {fn}"
    head_part = raw[:head_end + len("</head>")]
    tail_part = raw[head_end + len("</head>"):]

    head_part = re.sub(
        r'<style id="critical-css">.*?</style>\s*(?:<link[^>]+style\.css[^>]*>\s*)?(?:<noscript>\s*<link[^>]+style\.css[^>]*>\s*</noscript>)?',
        CRITICAL_CSS_V7,
        head_part,
        count=1,
        flags=re.DOTALL,
    )
    head_part = re.sub(r'/style\.css(?:\?v=[^"\']*)?', "/style.css?v=7.0", head_part)
    head_part = re.sub(r'/theme\.js(?:\?v=[^"\']*)?', "/theme.js?v=7.0", head_part)

    # Update theme-color meta cleanly if present
    head_part = re.sub(
        r'(<meta\s+content=["\'])#[A-Fa-f0-9]{6}(["\']\s+name=["\']theme-color["\']\s*/?>)',
        r'\g<1>#0B2545\2',
        head_part,
    )

    scripts_saved = []
    def _stash(m):
        idx = len(scripts_saved)
        s_html = re.sub(r'/theme\.js(?:\?v=[^"\']*)?', "/theme.js?v=7.0", m.group(0))
        scripts_saved.append(s_html)
        return f'<div data-cs-script="{idx}"></div>'

    tail_stashed = re.sub(r'<script\b[^>]*>.*?</script>', _stash, tail_part, flags=re.DOTALL | re.IGNORECASE)
    soup = BeautifulSoup(tail_stashed, "lxml")

    # Add .has-overlap on .calc-hero right before .calc-switcher-wrapper
    hero = soup.find("div", class_="calc-hero")
    if hero:
        cls = list(hero.get("class") or [])
        if soup.find("div", class_="calc-switcher-wrapper") and "has-overlap" not in cls:
            cls.append("has-overlap")
            hero["class"] = cls

    # Remove trailing '→' arrow tell on links & buttons cleanly across nav, hubs, featured guides, blog
    arrows_removed = strip_ai_arrows_from_links(soup)

    # Fix inline colors like #006B47 in table rows or callouts on calculator bodies inside result value spans
    for el in soup.select(".result-val"):
        st = el.get("style", "")
        if "#006b47" in st.lower():
            el["style"] = re.sub(r"#006b47", "var(--gain)", st, flags=re.IGNORECASE)

    # Remove inline color/font overrides inside navy masthead (.article-header / .calc-hero)
    for hero_box in soup.select(".article-header, .calc-hero"):
        for sub in hero_box.select("p, span, a, .lead, .article-byline, .article-disclaimer-note"):
            if sub.has_attr("style"):
                del sub["style"]

    # Upgrade index.html companion guides grid cleanly to match architectural .featured-guides-grid
    if fn == "index.html":
        for sec in soup.select(".info-section-card"):
            h2 = sec.find("h2")
            if h2 and "Companion Calculators" in h2.get_text():
                grid = sec.find("div", recursive=False)
                if grid:
                    grid["class"] = ["featured-guides-grid"]
                    if grid.has_attr("style"):
                        del grid["style"]
                    for c in grid.find_all("div", recursive=False):
                        c["class"] = ["guide-feature-card"]
                        if c.has_attr("style"):
                            del c["style"]
                        for tag in c.find_all(["h3", "p", "a"]):
                            if tag.has_attr("style"):
                                del tag["style"]

    # Make Table of Contents heading natural Sentence Case if "Table of Contents" / clear phrasing
    for toc_h in soup.select(".toc-box h2, .toc-card h2"):
        if toc_h.get_text(strip=True).lower() == "table of contents":
            toc_h.string = "In this guide"
            if toc_h.has_attr("style"):
                del toc_h["style"]

    body_out = str(soup.body) if soup.body else tail_stashed
    for idx, s_html in enumerate(scripts_saved):
        body_out = body_out.replace(f'<div data-cs-script="{idx}"></div>', s_html)

    check_and_save(fn, f"{head_part}\n{body_out}\n</html>\n")
    return arrows_removed


def main():
    compile_assets()
    all_files = sorted(set(glob.glob("*.html")) | {p.replace("\\", "/") for p in glob.glob("guides/*.html")})
    arrows_total = 0
    for fn in all_files:
        arrows_total += polish_page(fn)
    print(f"Transformed {len(all_files)} pages to v7.0 Sovereign Treasury layout ({arrows_total} trailing arrow links normalized).")


if __name__ == "__main__":
    main()
