#!/usr/bin/env python3
"""Scan article and calculator pages for compliance/safety issues and write tools/safety_report.csv."""

import csv
import re
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup

SKIP_FILES = {
    "index.html", "404.html", "about.html", "author.html", "blog.html",
    "calculators.html", "contact.html", "cookies.html", "corrections.html",
    "disclaimer.html", "editorial-policy.html", "privacy.html",
    "sitemap.html", "styleguide.html", "terms.html",
}

TOOL_SLUGS = {"sip.html", "lumpsum.html", "step-up.html", "goal.html"}

DIRECTIVE_PHRASES = [
    "you should invest", "you must buy", "we recommend", "i recommend",
    "best fund", "best sip", "top funds", "buy now",
]
GUARANTEE_PHRASES = [
    "guaranteed returns", "will give", "assured returns", "risk-free", "can't lose",
]
LIVE_DATA_PHRASES = [
    "today's nav", "current price", "live rate",
]
OFFICIAL_DOMAINS = [
    "incometaxindia.gov.in", "rbi.org.in", "sebi.gov.in",
    "amfiindia.com", "indiapost.gov.in", "epfindia.gov.in",
]


def is_calculator(fname: str, soup: BeautifulSoup) -> bool:
    return fname in TOOL_SLUGS or "calculator" in fname or bool(soup.find(["input", "select"]))


def main():
    root = Path(".")
    files = sorted(p for p in root.glob("*.html") if p.name not in SKIP_FILES)

    rows = []
    rule_counts = Counter()
    file_counts = Counter()

    for p in files:
        raw = p.read_text(encoding="utf-8", errors="replace")
        lines = raw.splitlines()
        soup = BeautifulSoup(raw, "html.parser")
        calc = is_calculator(p.name, soup)

        # Body text excluding script/style/header/footer for phrase checks
        body_soup = BeautifulSoup(raw, "html.parser")
        for tag in body_soup(["script", "style", "header", "footer"]):
            tag.decompose()
        body_text = body_soup.get_text(" ", strip=True)
        body_lower = body_text.lower()

        # Phrase checks with line numbers
        for idx, line in enumerate(lines, start=1):
            ll = line.lower()
            for ph in DIRECTIVE_PHRASES:
                if ph in ll:
                    rows.append((p.name, idx, ph, "directive_advice"))
                    rule_counts["directive_advice"] += 1
                    file_counts[p.name] += 1
            for ph in GUARANTEE_PHRASES:
                if ph in ll:
                    rows.append((p.name, idx, ph, "guarantee_language"))
                    rule_counts["guarantee_language"] += 1
                    file_counts[p.name] += 1
            for ph in LIVE_DATA_PHRASES:
                if ph in ll:
                    rows.append((p.name, idx, ph, "live_data_claim"))
                    rule_counts["live_data_claim"] += 1
                    file_counts[p.name] += 1

        # Missing items per page
        if not re.search(r"\b(as of|fy\s*20\d{2}|20\d{2}-\d{2})\b", body_lower):
            rows.append((p.name, 0, "missing as-of/FY date", "missing_fy_date"))
            rule_counts["missing_fy_date"] += 1
            file_counts[p.name] += 1

        has_official = any(dom in raw.lower() for dom in OFFICIAL_DOMAINS)
        if not has_official:
            rows.append((p.name, 0, "missing official-source link", "missing_official_source"))
            rule_counts["missing_official_source"] += 1
            file_counts[p.name] += 1

        headings_text = " ".join(h.get_text(" ", strip=True).lower() for h in body_soup.find_all(["h1", "h2", "h3", "h4"]))
        if "assumption" not in headings_text and "limitation" not in headings_text:
            rows.append((p.name, 0, "missing assumptions/limitations heading", "missing_assumptions_heading"))
            rule_counts["missing_assumptions_heading"] += 1
            file_counts[p.name] += 1

        if calc and "illustrative estimate" not in body_lower:
            rows.append((p.name, 0, "missing illustrative estimate label", "missing_illustrative_label"))
            rule_counts["missing_illustrative_label"] += 1
            file_counts[p.name] += 1

    csv_path = root / "tools" / "safety_report.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "line", "phrase", "rule"])
        w.writerows(rows)

    print("Counts per rule:")
    for rule, cnt in rule_counts.most_common():
        print(f"  {rule}: {cnt}")

    print("\n20 worst files:")
    for fname, cnt in file_counts.most_common(20):
        print(f"  {fname}: {cnt}")


if __name__ == "__main__":
    main()
