#!/usr/bin/env python3
"""
Phase 9: SEO & AI Search (GEO) Authority Upgrade.
1. Maps ALL previously unlinked guides into their rightful Topic Hub pages (guides/*.html)
   using real HTML <title>/<h1> and <meta name="description"> copy, eliminating 3-inlink guides.
2. Enriches JSON-LD schemas across all pages (adding WebApplication isAccessibleForFree,
   author, dateModified; Article inLanguage/isAccessibleForFree/official source citation[];
   Organization knowsAbout) while verifying strict byte-for-byte preservation of all protected
   <head> AdSense/GSC/GA4 tags from audit/baseline-snippets.json.
"""

import glob
import json
import os
import re
from bs4 import BeautifulSoup

BASE_URL = "https://www.calculatorship.in"
TODAY = "2026-11-26"

with open("audit/baseline-snippets.json", encoding="utf-8") as f:
    BASELINE = json.load(f)

HUB_ASSIGNMENTS = {
    "guides/sip-and-mutual-funds.html": [
        "/arbitrage-funds-india-complete-guide",
        "/cagr-vs-xirr-vs-absolute-return-guide-india",
        "/elss-tax-saving",
        "/how-to-apply-ipo-india-upi-asba-guide",
        "/how-to-read-mutual-fund-factsheet",
        "/how-to-read-mutual-fund-statement-india",
        "/how-to-redeem-mutual-funds-india",
        "/how-to-use-sip-calculator-complete-guide",
        "/muhurat-trading-2026-diwali-guide-india",
        "/mutual-fund-nomination-guide-india",
        "/nps-vs-mutual-funds",
        "/portfolio-rebalancing-guide-india",
        "/reits-and-invits-in-india-guide",
        "/rule-of-72-114-144",
        "/sip-mistakes-to-avoid",
        "/sip-vs-lumpsum",
        "/small-cap-mid-cap-large-cap-funds-india",
        "/step-up-sip-guide",
        "/swp-systematic-withdrawal-plan-guide",
        "/systematic-transfer-plan-stp-guide",
        "/why-your-brain-is-your-biggest-investment-enemy",
    ],
    "guides/tax-planning.html": [
        "/advance-tax-india-guide",
        "/dividend-income-tax-india-guide",
        "/elss-tax-saving",
        "/form-16-tds-on-salary-guide-india",
        "/freelancer-tax-guide-india",
        "/gift-tax-rules-india-section-56-guide",
        "/gratuity-calculation-tax-exemption-india",
        "/hra-exemption-calculation-india",
        "/itr-u-updated-return-section-139-8a-guide",
        "/life-insurance-tax-deduction-india-guide",
        "/nri-investment-rules-india",
        "/section-54ec-capital-gains-bonds-guide",
        "/section-54f-capital-gains-tax-exemption-guide",
        "/section-80ccd2-corporate-nps-guide",
        "/section-80dd-disability-dependent-tax-deduction-guide",
        "/section-80ddb-medical-treatment-tax-deduction-guide",
        "/section-80g-donations-tax-deduction-guide",
        "/section-80gg-rent-deduction-without-hra-guide",
        "/section-89-relief-form-10e-arrears-tax-guide",
    ],
    "guides/fd-and-fixed-income.html": [
        "/atal-pension-yojana-apy-guide",
        "/kisan-vikas-patra-kvp-guide",
        "/mahila-samman-savings-certificate-mssc-guide",
        "/nps-vatsalya-scheme-complete-guide",
        "/ppf-vs-elss-vs-nps-india-2026",
        "/sukanya-samriddhi-yojana-ssy-guide",
        "/unified-pension-scheme-ups-guide",
        "/what-is-nps-national-pension-system-guide",
    ],
    "guides/budgeting-and-salary.html": [
        "/child-education-planning",
        "/fire-movement-india",
        "/inflation-impact-on-savings-india",
        "/pmjjby-pmsby-jan-suraksha-scheme-guide",
        "/retirement-planning-india",
        "/term-insurance-vs-endowment-plans",
        "/ulips-vs-mutual-funds-india",
        "/wedding-budget-planning",
    ],
}

OFFICIAL_DOMAINS = (
    "rbi.org.in", "sebi.gov.in", "amfiindia.com", "incometaxindia.gov.in",
    "incometax.gov.in", "epfindia.gov.in", "pfrda.org.in", "npstrust.org.in",
    "dea.gov.in", "dicgc.org.in", "indiapost.gov.in", "irdai.gov.in",
    "nseindia.com", "bseindia.com", "mospi.gov.in", "cbic.gov.in",
    "finmin.nic.in", "labour.gov.in", "dopt.gov.in", "pensionersportal.gov.in",
)


def save_checked(fn, html_text):
    entry = BASELINE.get(fn)
    if entry:
        for k in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
            for snip in entry.get(k, []):
                if snip not in html_text:
                    raise AssertionError(f"PROTECTED DRIFT in {fn} ({k})")
    with open(fn, "w", encoding="utf-8") as f:
        f.write(html_text)


def extract_guide_card_meta(url_path):
    fname = url_path.lstrip("/") + ".html"
    raw = open(fname, encoding="utf-8").read()
    soup = BeautifulSoup(raw, "lxml")
    title = ""
    if soup.find("h1"):
        title = soup.find("h1").get_text(" ", strip=True)
    if not title and soup.title:
        title = soup.title.get_text(" ", strip=True).split("|")[0].strip()
    desc_tag = soup.find("meta", attrs={"name": "description"})
    desc = desc_tag.get("content", "").strip() if desc_tag else ""
    if len(desc) > 145:
        desc = desc[:142].rsplit(" ", 1)[0].rstrip(".,;:") + "."
    return title, desc


def enrich_topic_hubs():
    added_total = 0
    for hub_file, slugs in HUB_ASSIGNMENTS.items():
        raw = open(hub_file, encoding="utf-8").read()
        head_end = raw.find("</head>")
        head_part = raw[:head_end + len("</head>")]
        body_part = raw[head_end + len("</head>"):]

        scripts_saved = []
        def _stash(m):
            idx = len(scripts_saved)
            scripts_saved.append(m.group(0))
            return f'<div data-cs-script="{idx}"></div>'
        body_stashed = re.sub(r'<script\b[^>]*>.*?</script>', _stash, body_part, flags=re.DOTALL | re.IGNORECASE)
        soup = BeautifulSoup(body_stashed, "lxml")

        existing = {a.get("href", "").split("#")[0] for a in soup.find_all("a", href=True)}
        grids = soup.select("main .hub-grid")
        if not grids:
            continue
        target_grid = grids[-1]

        added_here = 0
        for slug in slugs:
            if slug in existing:
                continue
            title, desc = extract_guide_card_meta(slug)
            art = soup.new_tag("article", **{"class": "hub-card"})
            wrap = soup.new_tag("div")
            h3 = soup.new_tag("h3")
            a_title = soup.new_tag("a", href=slug, style="text-decoration:none; color:var(--text-primary);")
            a_title.string = title
            h3.append(a_title)
            p = soup.new_tag("p")
            p.string = desc
            wrap.append(h3)
            wrap.append(p)
            a_act = soup.new_tag("a", href=slug, **{"class": "card-action"})
            a_act.string = "Read Guide →"
            art.append(wrap)
            art.append(a_act)
            target_grid.append(art)
            existing.add(slug)
            added_here += 1
            added_total += 1

        if added_here:
            b_out = str(soup.body)
            for idx, s_html in enumerate(scripts_saved):
                b_out = b_out.replace(f'<div data-cs-script="{idx}"></div>', s_html)
            save_checked(hub_file, f"{head_part}\n{b_out}\n</html>\n")
            print(f"  {hub_file}: +{added_here} guides")
    print(f"Total hub cards added: {added_total}")


def extract_official_citations(body_html):
    soup = BeautifulSoup(body_html, "lxml")
    urls = []
    seen = set()
    # Prefer links inside .official-sources / .article-sources first, else any official domain in body
    scopes = soup.select(".official-sources a[href], .article-sources a[href]") or soup.select("a[href]")
    for a in scopes:
        href = a.get("href", "").strip()
        if href.startswith("http") and any(dom in href.lower() for dom in OFFICIAL_DOMAINS):
            if href not in seen:
                seen.add(href)
                urls.append(href)
    return urls[:6]


def enrich_node(node, fn, citations):
    if not isinstance(node, dict):
        return False
    changed = False
    t = node.get("@type")
    types = t if isinstance(t, list) else ([t] if t else [])

    if "WebSite" in types:
        pub = node.get("publisher")
        if isinstance(pub, dict) and "knowsAbout" not in pub:
            pub["knowsAbout"] = [
                "Indian Income Tax Act FY 2026-27",
                "Mutual Fund SIP & Direct Plan Investing",
                "Bank Fixed Deposits & Section 194A TDS",
                "Sovereign Gold Bonds & RBI Small Savings",
                "EPF, PPF & National Pension System",
            ]
            changed = True

    if "WebApplication" in types or "SoftwareApplication" in types:
        if "isAccessibleForFree" not in node:
            node["isAccessibleForFree"] = True
            changed = True
        if "author" not in node:
            node["author"] = {
                "@type": "Person",
                "name": "Tejas Waghmare",
                "url": f"{BASE_URL}/author",
            }
            changed = True
        if "dateModified" not in node:
            node["dateModified"] = TODAY
            changed = True
        if "inLanguage" not in node:
            node["inLanguage"] = "en-IN"
            changed = True

    if "Article" in types:
        if "inLanguage" not in node:
            node["inLanguage"] = "en-IN"
            changed = True
        if "isAccessibleForFree" not in node:
            node["isAccessibleForFree"] = True
            changed = True
        if citations and "citation" not in node:
            node["citation"] = citations
            changed = True

    return changed


def enrich_schemas_sitewide():
    all_files = sorted(set(glob.glob("*.html")) | {p.replace("\\", "/") for p in glob.glob("guides/*.html")})
    updated = 0
    for fn in all_files:
        raw = open(fn, encoding="utf-8").read()
        head_end = raw.find("</head>")
        if head_end == -1:
            continue
        head_part = raw[:head_end + len("</head>")]
        body_part = raw[head_end + len("</head>"):]
        citations = extract_official_citations(body_part)

        page_changed = False
        def _upd_ld(m):
            nonlocal page_changed
            prefix, raw_json, suffix = m.group(1), m.group(2), m.group(3)
            try:
                data = json.loads(raw_json)
            except Exception:
                return m.group(0)
            modified = False
            if isinstance(data, dict):
                if "@graph" in data and isinstance(data["@graph"], list):
                    for n in data["@graph"]:
                        if enrich_node(n, fn, citations):
                            modified = True
                if enrich_node(data, fn, citations):
                    modified = True
            elif isinstance(data, list):
                for n in data:
                    if enrich_node(n, fn, citations):
                        modified = True
            if not modified:
                return m.group(0)
            page_changed = True
            return prefix + json.dumps(data, ensure_ascii=False, indent=2) + suffix

        new_head = re.sub(
            r'(<script[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)',
            _upd_ld,
            head_part,
            flags=re.DOTALL | re.IGNORECASE,
        )
        if page_changed:
            save_checked(fn, new_head + body_part)
            updated += 1
    print(f"Enriched JSON-LD GEO/citation metadata on {updated} HTML files cleanly.")


def main():
    enrich_topic_hubs()
    enrich_schemas_sitewide()


if __name__ == "__main__":
    main()
