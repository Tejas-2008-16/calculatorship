#!/usr/bin/env python3
"""
Phase 8: Calculatorship v6.0 Editorial Design & UX Overhaul.
- Compiles style.src.css -> style.css and theme.src.js -> theme.js (v=6.0).
- Fixes 6 unclosed <div class="calc-hero"> wrappers constraining desktop width.
- Strips legacy hardcoded light-mode inline styles (#f8fafc, #1e293b, #2563eb, etc.)
  into theme CSS variables so both Light and Dark mode achieve high contrast.
- Fixes invisible footer/dark-mode brand logos via /logo-light.svg <-> /logo-dark.svg sync.
- Adds Search modal trigger in header + live filters on /blog and /calculators.
- Removes double <ol> TOC numbers (81 files), duplicate Published labels (76 files),
  redundant dual calculator disclaimers, and blog.html duplicate text & minmax(360px) bug.
- Preserves ALL baseline-snippets.json AdSense/GSC/GA4 tags verbatim.
"""

import glob
import json
import os
import re
from bs4 import BeautifulSoup, Comment

with open("audit/baseline-snippets.json", encoding="utf-8") as f:
    BASELINE = json.load(f)

CRITICAL_CSS_V6 = (
    '<style id="critical-css">'
    "@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url('/fonts/inter-regular.woff2') format('woff2'),url('/fonts/inter.woff2') format('woff2')}"
    "@font-face{font-family:'Inter';font-style:normal;font-weight:600 700;font-display:swap;src:url('/fonts/inter-semibold.woff2') format('woff2'),url('/fonts/inter.woff2') format('woff2')}"
    ":root{--bg-page:#F7F6F2;--bg-surface:#FFFFFF;--bg-card:#FFFFFF;--bg-subtle:#F1F3EF;--text-primary:#141B18;--text-secondary:#3F4A45;--text-muted:#5C6862;--accent:#0B5D3B;--accent-hover:#08472D;--accent-soft:#EBF4EF;--border-soft:#E4E6E1;--border-medium:#C8CEC6;--font-sans:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}"
    '[data-theme="dark"]{--bg-page:#0C110F;--bg-surface:#151C19;--bg-card:#151C19;--bg-subtle:#1B2420;--text-primary:#F1F5F3;--text-secondary:#C7D1CC;--text-muted:#93A19A;--accent:#34D399;--accent-hover:#10B981;--accent-soft:rgba(52,211,153,0.12);--border-soft:#26312C;--border-medium:#36453E}'
    "*,*::before,*::after{box-sizing:border-box}"
    "body{margin:0;padding:0;background:var(--bg-page);color:var(--text-primary);font-family:var(--font-sans);font-size:clamp(1rem,.96rem + .18vw,1.075rem);line-height:1.68;overflow-x:hidden}"
    ".site-header{position:sticky;top:0;z-index:1000;min-height:64px;background:var(--bg-surface);border-bottom:1px solid var(--border-soft)}"
    ".header-inner{max-width:1240px;margin:0 auto;padding:0 clamp(14px,2.5vw,28px);min-height:64px;display:flex;align-items:center;justify-content:space-between;gap:16px}"
    ".brand img{height:32px;width:auto;display:block}.main-nav{display:flex;align-items:center;gap:20px}.nav-dropdown-menu{display:none}.nav-toggle{display:none}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}"
    "@media(max-width:960px){.main-nav{display:none}.nav-toggle{display:inline-flex}}"
    "</style>\n"
    '<link href="/style.css?v=6.0" media="print" onload="this.media=\'all\'" rel="stylesheet"/>\n'
    '<noscript><link href="/style.css?v=6.0" rel="stylesheet"/></noscript>'
)

SEARCH_BTN_HTML = (
    '<button aria-label="Search calculators and guides" class="header-search-btn" '
    'id="cs-open-search" title="Search tools and guides (/)" type="button">'
    '<svg aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">'
    '<circle cx="11" cy="11" r="8"></circle><path d="m21 21-4.35-4.35"></path></svg>'
    '<span class="header-search-label">Search</span>'
    '<kbd class="header-search-kbd">/</kbd>'
    '</button>'
)

SWITCHER_ITEMS = [
    ("/", "SIP Calculator"),
    ("/step-up", "Step-Up SIP"),
    ("/lumpsum", "Lumpsum"),
    ("/goal", "Goal Planner"),
    ("/sgb-calculator", "SGB Calculator"),
    ("/cumulative-fd-calculator", "Cumulative FD"),
    ("/fd-calculator", "FD Calculator"),
    ("/ppf-calculator", "PPF"),
    ("/epf-calculator", "EPF"),
    ("/income-tax-calculator", "Tax FY 26-27"),
    ("/emi-calculator", "Loan EMI"),
    ("/budget-planner", "50/30/20 Budget"),
]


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
    print(f"Compiled v6.0 style.css ({len(css_min)} bytes) & theme.js ({sum(len(x) for x in lines)} bytes).")


def check_and_save(fname, text):
    entry = BASELINE.get(fname)
    if entry:
        for key in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
            for snip in entry.get(key, []):
                if snip not in text:
                    raise AssertionError(f"PROTECTED SNIPPET DRIFT in {fname} ({key}): {snip[:70]}")
    with open(fname, "w", encoding="utf-8") as f:
        f.write(text)


def build_switcher_html(current_url):
    tabs = []
    for href, label in SWITCHER_ITEMS:
        cls = "calc-tab active" if href == current_url else "calc-tab"
        tabs.append(f'<a class="{cls}" href="{href}">{label}</a>')
    return '<div class="calc-switcher-wrapper">\n<nav aria-label="Switch calculator" class="calc-switcher-bar">\n' + "\n".join(tabs) + "\n</nav>\n</div>"


def clean_inline_style_str(s):
    """Map hardcoded light-mode hex values inside inline style strings to semantic CSS variables."""
    if not s:
        return s
    replacements = [
        (r"#ffffff\b|#fff\b", "var(--bg-surface)"),
        (r"#f8fafc\b", "var(--bg-subtle)"),
        (r"#f1f5f9\b", "var(--bg-subtle)"),
        (r"#fffbeb\b", "var(--bg-subtle)"),
        (r"#e2e8f0\b", "var(--border-soft)"),
        (r"#cbd5e1\b", "var(--border-medium)"),
        (r"#1e293b\b|#0f172a\b", "var(--text-primary)"),
        (r"#334155\b|#475569\b", "var(--text-secondary)"),
        (r"#64748b\b", "var(--text-muted)"),
        (r"#006b47\b|#059669\b|#15803d\b|#16a34a\b|#2563eb\b|#0369a1\b|#b45309\b|#4a148c\b|#0d47a1\b|#e65100\b|#37474f\b", "var(--accent)"),
        (r"#d97706\b", "var(--accent)"),
    ]
    out = s
    for pat, rep in replacements:
        out = re.sub(pat, rep, out, flags=re.IGNORECASE)
    # Clean legacy JetBrains Mono not loaded locally -> system mono stack
    out = re.sub(r"'JetBrains Mono',\s*monospace", "var(--font-mono)", out, flags=re.IGNORECASE)
    return out


def fix_calculator_page(soup, fname):
    url = "/" if fname == "index.html" else "/" + fname[:-5]

    # 1) Fix unclosed <div class="calc-hero"> wrapping .calc-main-container / .calc-grid
    hero = soup.find("div", class_="calc-hero")
    if hero and (hero.find(class_="calc-grid") or hero.find(class_="calc-main-container")):
        # Collect children that belong after the hero (calc-switcher-wrapper, calc-main-container, schedule, info cards)
        to_move = []
        started_move = False
        for child in list(hero.children):
            if getattr(child, "name", None):
                cls = child.get("class") or []
                if "calc-switcher-wrapper" in cls or "calc-main-container" in cls or "calc-grid" in cls or "info-section-card" in cls:
                    started_move = True
            if started_move:
                to_move.append(child)
        for node in reversed(to_move):
            hero.insert_after(node)

    # 2) Ensure clean .calc-switcher-wrapper exists right above .calc-main-container for interactive calculators
    main_cont = soup.find(class_="calc-main-container") or soup.find("div", id="calculator-card")
    if main_cont and (soup.find(class_="calc-grid") or soup.find(id="calculator-card")):
        old_sw = soup.find("div", class_="calc-switcher-wrapper")
        new_sw_soup = BeautifulSoup(build_switcher_html(url), "lxml")
        new_sw = new_sw_soup.find("div", class_="calc-switcher-wrapper")
        if old_sw:
            old_sw.replace_with(new_sw)
        else:
            target = soup.find("div", class_="calc-main-container") or main_cont
            target.insert_before(new_sw)

    # 3) Upgrade headings inside .calc-card and .calc-summary-card
    for h in soup.select(".calc-card h2"):
        txt = h.get_text(" ", strip=True)
        if txt == "Configure Financial Parameters":
            h.string = "Enter Your Figures"
            h["style"] = ""
    for h in soup.select(".calc-summary-card h3"):
        txt = h.get_text(" ", strip=True)
        if txt == "Simulation Results":
            h.string = "Calculated Breakdown"
            h["style"] = ""

    # 4) Remove redundant duplicate disclaimer <p class="calc-estimate-note"> inside .calc-summary-card when .calc-result-disclaimer exists
    for sc in soup.select(".calc-summary-card"):
        if sc.find(class_="calc-result-disclaimer"):
            for note in sc.select("p.calc-estimate-note"):
                note.decompose()

    # 5) Upgrade schedule wrapper cards that use inline `padding:36px` / `margin-top:42px` around tables
    for div in soup.find_all("div"):
        if not isinstance(div.get("style"), str):
            continue
        st = div.get("style", "")
        if "margin-top:42px" in st.replace(" ", "") and div.find("table"):
            div["class"] = ["calc-schedule-card"]
            del div["style"]

    # 6) Fix donut secondary swatch color & ring classes across all calculators
    for ring in soup.select("circle.donut-ring"):
        if ring.has_attr("stroke"):
            del ring["stroke"]
    for seg in soup.select("#donut-segment"):
        if seg.has_attr("stroke"):
            del seg["stroke"]
    # Fix double green dots inside income-tax-calculator & harmonize secondary dot
    for leg_span in soup.select("span#donut-leg-inv, span#donut-leg-old"):
        parent_div = leg_span.parent
        if parent_div:
            swatch = parent_div.find("span")
            if swatch:
                swatch["class"] = ["donut-legend-secondary"]
                swatch["style"] = "display:inline-block; width:11px; height:11px; border-radius:50%;"
    for leg_span in soup.select("span#donut-leg-gain, span#donut-leg-new"):
        parent_div = leg_span.parent
        if parent_div:
            swatch = parent_div.find("span")
            if swatch:
                swatch["class"] = ["donut-legend-primary"]
                swatch["style"] = "display:inline-block; width:11px; height:11px; border-radius:50%;"

    # 7) Fix index.html broken class "featured-guides-grid gap: 1.25rem;" & guide cards + formula block
    if fname == "index.html":
        for div in soup.find_all("div"):
            cls = div.get("class") or []
            if "featured-guides-grid" in cls:
                div["class"] = ["featured-guides-grid"]
                if div.has_attr("style"):
                    del div["style"]
                for card in div.find_all("div", recursive=False):
                    card["class"] = ["guide-feature-card"]
                    if card.has_attr("style"):
                        del card["style"]
                    sp = card.find("span")
                    if sp:
                        sp["class"] = ["feature-eyebrow"]
                        if sp.has_attr("style"):
                            del sp["style"]
                    h3 = card.find("h3")
                    if h3 and h3.has_attr("style"):
                        del h3["style"]
                    p = card.find("p")
                    if p and p.has_attr("style"):
                        del p["style"]
                    a_links = card.find_all("a")
                    if len(a_links) > 1:
                        a_links[-1]["class"] = ["feature-link"]
                        if a_links[-1].has_attr("style"):
                            del a_links[-1]["style"]
                    if h3 and h3.find("a") and h3.find("a").has_attr("style"):
                        del h3.find("a")["style"]

        # Convert inline formula div to .math-formula-block
        for div in soup.find_all("div"):
            st = div.get("style", "")
            if "JetBrains Mono" in st:
                div["class"] = ["math-formula-block"]
                del div["style"]


def fix_blog_page(soup):
    main = soup.find("main", id="main-content")
    if main and main.has_attr("style"):
        del main["style"]

    hero = soup.find("div", class_="calc-hero")
    if hero:
        if hero.has_attr("style"):
            del hero["style"]
        h1 = hero.find("h1")
        if h1 and h1.has_attr("style"):
            del h1["style"]
        for p in hero.find_all("p"):
            txt = p.get_text(" ", strip=True)
            if "interactive calculators and interactive calculators" in txt:
                p.string = "Browse 134 student-written guides and interactive calculators explaining financial maths, tax provisions, and compounding rules for Indian salaried earners."
            p["class"] = ["lead"]
            if p.has_attr("style"):
                del p["style"]

    # Insert live search box inside directory controls before categoryFilterBar
    filter_bar = soup.find("div", id="categoryFilterBar")
    if filter_bar:
        wrap = filter_bar.parent
        wrap["class"] = ["directory-controls"]
        if wrap.has_attr("style"):
            del wrap["style"]
        if not soup.find("input", id="blog-search-input"):
            inp = soup.new_tag(
                "input",
                id="blog-search-input",
                type="search",
                placeholder="Filter 134 guides by topic, section (80C, 112A), or keyword...",
            )
            inp["class"] = ["directory-search-input"]
            inp["aria-label"] = "Filter guides by keyword"
            wrap.insert(0, inp)

    grid = soup.find("div", id="articlesGrid")
    if grid:
        grid["class"] = ["hub-grid"]
        if grid.has_attr("style"):
            del grid["style"]
        for card in grid.select("article.article-card-item"):
            card["class"] = ["calc-link-card", "article-card-item"]
            if card.has_attr("style"):
                del card["style"]


def fix_calculators_hub(soup):
    for sec in soup.select("main section"):
        if sec.find(class_="hub-grid"):
            sec["class"] = ["hub-section"]
    # Add quick filter search box cleanly right before first section
    first_sec = soup.select_one("main section")
    if first_sec and not soup.find("input", id="calc-search-input"):
        ctrl = soup.new_tag("div")
        ctrl["class"] = ["directory-controls"]
        inp = soup.new_tag(
            "input",
            id="calc-search-input",
            type="search",
            placeholder="Filter calculators by keyword (e.g. SIP, FD, Tax, HRA, EMI, Gold)...",
        )
        inp["class"] = ["directory-search-input"]
        inp["aria-label"] = "Filter calculators by keyword"
        ctrl.append(inp)
        first_sec.insert_before(ctrl)


def fix_404_page(soup):
    for st in soup.find_all("style"):
        if st.get("id") != "critical-css" and st.string and "#7c3aed" in st.string:
            st.string = re.sub(
                r"background:\s*linear-gradient\([^)]+\);\s*-webkit-background-clip:\s*text;\s*-webkit-text-fill-color:\s*transparent;\s*background-clip:\s*text;",
                "color: var(--accent);",
                st.string,
            )


def serialize_body_safely(body_tag):
    """Return reconstructed <body>...</body> from a BeautifulSoup fragment body."""
    return str(body_tag)


def process_all_pages():
    all_files = sorted(set(glob.glob("*.html")) | {p.replace("\\", "/") for p in glob.glob("guides/*.html")})
    stats = {
        "updated": 0,
        "fixed_toc": 0,
        "fixed_dup_pub": 0,
        "fixed_inline_colors": 0,
    }

    for fn in all_files:
        raw = open(fn, encoding="utf-8").read()
        head_end = raw.find("</head>")
        assert head_end != -1, f"Missing </head> in {fn}"
        head_part = raw[:head_end + len("</head>")]
        tail_part = raw[head_end + len("</head>"):]

        # 1) Update only critical-css + style.css inside <head>, leaving ALL other <head> tags untouched byte-for-byte
        head_part = re.sub(
            r'<style id="critical-css">.*?</style>\s*(?:<link[^>]+style\.css[^>]*>\s*)?(?:<noscript>\s*<link[^>]+style\.css[^>]*>\s*</noscript>)?',
            CRITICAL_CSS_V6,
            head_part,
            count=1,
            flags=re.DOTALL,
        )
        head_part = re.sub(r'/style\.css(?:\?v=[^"\']*)?', "/style.css?v=6.0", head_part)
        # Ensure inline critical dark-mode hero lead rule stays crisp
        head_part = re.sub(r'/theme\.js(?:\?v=[^"\']*)?', "/theme.js?v=6.0", head_part)

        # Preserve <script>...</script> inside body verbatim so BS4 cannot mutate inline calculator JS operators
        scripts_saved = []
        def _stash_script(m):
            idx = len(scripts_saved)
            s_html = re.sub(r'/theme\.js(?:\?v=[^"\']*)?', "/theme.js?v=6.0", m.group(0))
            scripts_saved.append(s_html)
            return f'<div data-cs-script="{idx}"></div>'

        tail_stashed = re.sub(r'<script\b[^>]*>.*?</script>', _stash_script, tail_part, flags=re.DOTALL | re.IGNORECASE)
        soup = BeautifulSoup(tail_stashed, "lxml")

        # 2) Header Search button addition
        h_actions = soup.find("div", class_="header-actions")
        if h_actions and not h_actions.find(id="cs-open-search"):
            srch_node = BeautifulSoup(SEARCH_BTN_HTML, "lxml").find("button")
            h_actions.insert(0, srch_node)

        # 3) Footer brand SVG fix (/logo-footer.svg white text -> /logo-light.svg)
        for img in soup.select(".site-footer .footer-brand img"):
            if img.get("src") == "/logo-footer.svg":
                img["src"] = "/logo-light.svg"

        # 4) Remove double <ol> numbering inside .toc-box ol li
        for toc_ol in soup.select(".toc-box ol, .toc-card ol"):
            changed_toc = False
            for li in toc_ol.find_all("li"):
                a = li.find("a")
                if a and a.string and re.match(r"^\s*\d+\.\s+", a.string):
                    a.string = re.sub(r"^\s*\d+\.\s+", "", a.string)
                    changed_toc = True
            if changed_toc:
                stats["fixed_toc"] += 1

        # 5) Remove duplicate Published date in .article-meta when .article-byline already shows Published
        meta = soup.find(class_="article-meta")
        byl = soup.find(class_="article-byline")
        if meta and byl and "Published" in meta.get_text() and "Published" in byl.get_text():
            for tag in list(meta.find_all("span")):
                if "Published" in tag.get_text():
                    tag.decompose()
                    stats["fixed_dup_pub"] += 1
                    break

        for dot in soup.select(".article-byline .byline-dot"):
            dot.decompose()

        # 6) Page-specific structural fixes
        if fn == "blog.html":
            fix_blog_page(soup)
        elif fn == "calculators.html":
            fix_calculators_hub(soup)
        elif fn == "404.html":
            head_part = re.sub(
                r'(<style(?:\s+[^>]*)?>)(.*?)(</style>)',
                lambda m: m.group(1) + clean_inline_style_str(m.group(2).replace("var(--accent, #006B47) 0%, #7c3aed 100%)", "var(--accent)")) + m.group(3)
                if m.group(1).find("critical-css") == -1 else m.group(0),
                head_part,
                flags=re.DOTALL,
            )
            head_part = head_part.replace(
                "background: linear-gradient(135deg, var(--accent));",
                "color: var(--accent);",
            ).replace(
                "-webkit-background-clip: text;", ""
            ).replace(
                "-webkit-text-fill-color: transparent;", ""
            ).replace(
                "background-clip: text;", ""
            )
        elif soup.find(class_="calc-grid") or soup.find("div", id="calculator-card") or soup.find("div", class_="calc-hero"):
            fix_calculator_page(soup, fn)

        # 7) Strip legacy hardcoded light-mode inline styles in body elements
        body = soup.body
        if body:
            page_had_inline = False
            for el in body.find_all(attrs={"style": True}):
                orig_st = el.get("style", "")
                new_st = clean_inline_style_str(orig_st)
                if new_st != orig_st:
                    el["style"] = new_st
                    page_had_inline = True
            if page_had_inline:
                stats["fixed_inline_colors"] += 1

        body_out = str(soup.body) if soup.body else tail_stashed
        for idx, s_html in enumerate(scripts_saved):
            body_out = body_out.replace(f'<div data-cs-script="{idx}"></div>', s_html)

        out_html = f"{head_part}\n{body_out}\n</html>\n"
        check_and_save(fn, out_html)
        stats["updated"] += 1

    print(f"Upgraded {stats['updated']} HTML files cleanly: {stats}")


def update_llms_txt():
    if not os.path.isfile("llms.txt"):
        return
    txt = open("llms.txt", encoding="utf-8").read()
    txt = txt.replace("23 free financial calculators", "24+ free financial calculators")
    txt = txt.replace("110+ Indian personal finance guides", "105+ dedicated Indian personal finance guides and 28 calculator tools")
    with open("llms.txt", "w", encoding="utf-8") as f:
        f.write(txt)


def main():
    compile_assets()
    process_all_pages()
    update_llms_txt()
    print("Phase 8 redesign completed cleanly.")


if __name__ == "__main__":
    main()
