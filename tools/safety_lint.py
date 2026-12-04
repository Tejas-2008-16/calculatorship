import glob
import re
from collections import Counter

SKIP_FILES = {
    "index.html", "about.html", "blog.html", "calculators.html", "contact.html",
    "disclaimer.html", "privacy.html", "privacy-policy.html", "terms.html",
    "sitemap.html", "404.html", "editorial-policy.html", "author.html", "styleguide.html"
}

OFFICIAL_DOMAINS = (
    "incometax.gov.in", "incometaxindia.gov.in", "rbi.org.in", "sebi.gov.in",
    "amfiindia.com", "epfindia.gov.in", "indiapost.gov.in", "npstrust.org.in",
    "pfrda.org.in", "nsiindia.gov.in", "finmin.nic.in", "dea.gov.in",
    "gst.gov.in", "cbic.gov.in", "mca.gov.in", "irdai.gov.in", "ibja.co"
)

ADVICE_RE = re.compile(
    r"\b(you should invest|we recommend|best fund to buy|guaranteed to grow|buy now|must invest in)\b",
    re.IGNORECASE,
)
GUARANTEE_RE = re.compile(
    r"\b(100% safe|risk-free return|assured returns? of \d+%|guaranteed returns?)\b",
    re.IGNORECASE,
)
LIVE_PRICE_RE = re.compile(
    r"\b(live gold rate|today'?s? nav|current stock price|live price|real-time nav)\b",
    re.IGNORECASE,
)
AS_OF_RE = re.compile(
    r"\b(last reviewed|updated\s+\d|as of\s+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|\d{4})|fy\s*202\d-\d{2}|tax year 202\d-\d{2})\b",
    re.IGNORECASE,
)


def main():
    files = sorted(f for f in glob.glob("*.html") if f not in SKIP_FILES)
    rule_counts = Counter()
    file_hits = []

    for f in files:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            html = fp.read()
        m = re.search(r"<main[^>]*>(.*?)</main>", html, re.DOTALL | re.IGNORECASE)
        body = m.group(1) if m else html
        text = re.sub(r"<[^>]+>", " ", body)

        hits = {}
        c_adv = len(ADVICE_RE.findall(text))
        c_gua = len(GUARANTEE_RE.findall(text))
        c_liv = len(LIVE_PRICE_RE.findall(text))
        c_asof = 0 if AS_OF_RE.search(html) else 1
        c_src = 0 if any(d in html.lower() for d in OFFICIAL_DOMAINS) else 1

        if c_adv:
            rule_counts["advice_phrases"] += c_adv
            hits["advice"] = c_adv
        if c_gua:
            rule_counts["guarantee_phrases"] += c_gua
            hits["guarantee"] = c_gua
        if c_liv:
            rule_counts["live_price_claims"] += c_liv
            hits["live_price"] = c_liv
        if c_asof:
            rule_counts["missing_as_of_date"] += 1
            hits["no_as_of"] = 1
        if c_src:
            rule_counts["missing_source_links"] += 1
            hits["no_source"] = 1

        total = sum(hits.values())
        if total:
            file_hits.append((total, f, hits))

    print("Rule hit counts across", len(files), "files:")
    for k in ("advice_phrases", "guarantee_phrases", "live_price_claims", "missing_as_of_date", "missing_source_links"):
        print(f"  {k}: {rule_counts[k]}")

    file_hits.sort(key=lambda x: (-x[0], x[1]))
    print("\n20 worst files:")
    for total, f, hits in file_hits[:20]:
        print(f"  {f}: total={total} {hits}")


if __name__ == "__main__":
    main()
