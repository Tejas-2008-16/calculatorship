#!/usr/bin/env python3
"""Verify raw HTML crawlability, landmarks, word counts, canonicals, and JSON-LD across all pages."""

import glob
import json
import re
import sys
from bs4 import BeautifulSoup

BASE_URL = "https://www.calculatorship.in"
LEGAL_OR_UTILITY = {
    "about.html", "author.html", "contact.html", "cookies.html",
    "corrections.html", "disclaimer.html", "editorial-policy.html",
    "privacy.html", "terms.html", "blog.html", "calculators.html", "sitemap.html",
}


def main():
    files = sorted(glob.glob("*.html") + glob.glob("guides/*.html"))
    files = [f.replace("\\", "/") for f in files if f != "404.html"]

    fails = 0
    print(f"{'PAGE':<55} | {'TITLE':<5} | {'H1':<4} | {'MAIN':<4} | {'WORDS':<5} | {'CANON':<5} | {'JSONLD':<6} | STATUS")
    print("-" * 115)

    for f in files:
        raw = open(f, "r", encoding="utf-8").read()
        soup = BeautifulSoup(raw, "html.parser")

        has_title = bool(soup.title and soup.title.get_text(strip=True))
        h1s = soup.find_all("h1")
        one_h1 = len(h1s) == 1
        main_el = soup.find("main")
        has_main = main_el is not None and main_el.get("id") == "main-article"

        # Visible words in <main>
        words = 0
        if main_el:
            main_copy = BeautifulSoup(str(main_el), "html.parser")
            for t in main_copy.find_all(["script", "style", "noscript"]):
                t.decompose()
            txt = re.sub(r"\s+", " ", main_copy.get_text(" ", strip=True)).strip()
            words = len(txt.split())

        is_guide = (
            f not in LEGAL_OR_UTILITY
            and not f.startswith("guides/")
            and f != "index.html"
            and "calculator" not in f
            and f not in ("goal.html", "lumpsum.html", "step-up.html", "budget-planner.html")
        )
        words_ok = (words >= 600) if is_guide else True

        expected_canon = f"{BASE_URL}/" if f == "index.html" else f"{BASE_URL}/{f[:-5]}"
        canon_el = soup.find("link", rel="canonical")
        canon_ok = bool(canon_el and canon_el.get("href") == expected_canon)

        jsonld_ok = True
        scripts = soup.find_all("script", type="application/ld+json")
        if not scripts:
            jsonld_ok = False
        else:
            for sc in scripts:
                try:
                    json.loads(sc.string or "")
                except Exception:
                    jsonld_ok = False

        ok = has_title and one_h1 and has_main and words_ok and canon_ok and jsonld_ok
        if not ok:
            fails += 1
        status = "PASS" if ok else "FAIL"
        print(
            f"{f[:55]:<55} | {'OK' if has_title else 'NO':<5} | "
            f"{'OK' if one_h1 else len(h1s):<4} | {'OK' if has_main else 'NO':<4} | "
            f"{words:<5} | {'OK' if canon_ok else 'NO':<5} | {'OK' if jsonld_ok else 'ERR':<6} | {status}"
        )

    print("-" * 115)
    print(f"Total pages: {len(files)} | Passed: {len(files) - fails} | Failed: {fails}")
    return 1 if fails > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
