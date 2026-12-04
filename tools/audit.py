import csv
import glob
import os
import re
from collections import Counter
from html.parser import HTMLParser

OFFICIAL_DOMAINS = (
    "incometax.gov.in", "incometaxindia.gov.in", "rbi.org.in", "sebi.gov.in",
    "amfiindia.com", "epfindia.gov.in", "indiapost.gov.in", "npstrust.org.in",
    "pfrda.org.in", "nsiindia.gov.in", "finmin.nic.in", "dea.gov.in",
    "gst.gov.in", "cbic.gov.in", "mca.gov.in", "irdai.gov.in", "ibja.co"
)

SKIP_FILES = {
    "index.html", "about.html", "blog.html", "calculators.html", "contact.html",
    "disclaimer.html", "privacy.html", "privacy-policy.html", "terms.html",
    "sitemap.html", "404.html", "editorial-policy.html", "author.html", "styleguide.html"
}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip_depth = 0
        self.in_main = False
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg", "header", "footer", "nav"):
            self.skip_depth += 1
        elif tag == "main":
            self.in_main = True

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg", "header", "footer", "nav"):
            self.skip_depth = max(0, self.skip_depth - 1)
        elif tag == "main":
            self.in_main = False

    def handle_data(self, data):
        if self.skip_depth == 0:
            self.chunks.append(data)


def extract_text(html_str):
    m = re.search(r"<main[^>]*>(.*?)</main>", html_str, re.DOTALL | re.IGNORECASE)
    body = m.group(1) if m else html_str
    parser = TextExtractor()
    parser.feed(body)
    return " ".join(" ".join(parser.chunks).split())


def get_sentences(text):
    sents = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip().lower() for s in sents if len(s.strip()) >= 30]


def main():
    files = sorted(f for f in glob.glob("*.html") if f not in SKIP_FILES)
    page_sents = {}
    sent_doc_freq = Counter()

    for f in files:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            html = fp.read()
        sents = set(get_sentences(extract_text(html)))
        page_sents[f] = sents
        for s in sents:
            sent_doc_freq[s] += 1

    os.makedirs("tools", exist_ok=True)
    rows = []
    for f in files:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            html = fp.read()
        text = extract_text(html)
        words = len(re.findall(r"\b\w+\b", text))
        h2s = len(re.findall(r"<h2\b", html, re.IGNORECASE))
        tables = len(re.findall(r"<table\b", html, re.IGNORECASE))
        faq = 1 if ("FAQPage" in html or re.search(r"frequently asked|<details\b", html, re.IGNORECASE)) else 0

        hrefs = re.findall(r'href=["\']([^"\']+)["\']', html, re.IGNORECASE)
        official_links = sum(1 for h in hrefs if any(d in h.lower() for d in OFFICIAL_DOMAINS))
        internal_links = sum(
            1 for h in hrefs
            if h.startswith("/") and not h.startswith("//") and not h.startswith("/assets")
            and not h.endswith((".css", ".js", ".png", ".svg", ".webp", ".ico"))
        )

        sents = page_sents[f]
        shared = sum(1 for s in sents if sent_doc_freq[s] >= 5)
        pct_shared = round((shared / len(sents) * 100), 1) if sents else 0.0

        t_m = re.search(r"<title>(.*?)</title>", html, re.DOTALL | re.IGNORECASE)
        title_len = len(t_m.group(1).strip()) if t_m else 0
        m_m = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)["\']', html, re.IGNORECASE)
        meta_len = len(m_m.group(1).strip()) if m_m else 0

        rows.append({
            "slug": f[:-5],
            "words": words,
            "H2s": h2s,
            "tables": tables,
            "FAQ": faq,
            "official links": official_links,
            "internal links": internal_links,
            "% sentences shared with 5+ pages": pct_shared,
            "title length": title_len,
            "meta length": meta_len,
        })

    out_path = os.path.join("tools", "week2_audit.csv")
    fieldnames = [
        "slug", "words", "H2s", "tables", "FAQ", "official links",
        "internal links", "% sentences shared with 5+ pages", "title length", "meta length"
    ]
    with open(out_path, "w", newline="", encoding="utf-8") as fp:
        writer = csv.DictWriter(fp, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    thinnest = sorted(rows, key=lambda r: r["words"])[:15]
    print(f"Wrote {len(rows)} rows to {out_path}")
    print("\n15 thinnest pages:")
    for r in thinnest:
        print(f"  {r['slug']}: {r['words']} words | H2s={r['H2s']} | tables={r['tables']} | FAQ={r['FAQ']} | official={r['official links']}")


if __name__ == "__main__":
    main()
