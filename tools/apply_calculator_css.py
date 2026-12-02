"""Idempotent codemod to link assets/css/calculator.css after components.css on calculator pages."""

import argparse
import re

from seo_snapshot import collect_html_files

COMPONENTS_TAG = '<link rel="stylesheet" href="/assets/css/components.css">'
CALC_TAG = '<link rel="stylesheet" href="/assets/css/calculator.css">'

CALC_PAGES = {
    "sip.html",
    "lumpsum.html",
    "emi-calculator.html",
    "fd-calculator.html",
    "ppf-calculator.html",
    "income-tax-calculator.html",
    "advance-tax-calculator.html",
    "cagr-calculator.html",
    "compound-interest-calculator.html",
    "cumulative-fd-calculator.html",
    "epf-calculator.html",
    "goal.html",
    "gratuity-calculator.html",
    "gst-calculator.html",
    "hra-calculator.html",
    "in-hand-salary-calculator.html",
    "inflation-calculator.html",
    "nps-calculator.html",
    "salary-hike-calculator.html",
    "scss-calculator.html",
    "sgb-calculator.html",
    "simple-interest-calculator.html",
    "ssy-calculator.html",
    "step-up.html",
    "swp-calculator.html",
    "budget-planner.html",
}


def process_html(content: str) -> str:
    content = re.sub(r'[ \t]*' + re.escape(CALC_TAG) + r'\s*\n?', "", content)
    if COMPONENTS_TAG in content:
        return content.replace(COMPONENTS_TAG, f"{COMPONENTS_TAG}\n  {CALC_TAG}", 1)
    return content


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="Process only a single relative file path")
    args = parser.parse_args()

    targets = [args.only] if args.only else sorted(CALC_PAGES)
    changed = 0
    for rel in targets:
        with open(rel, "r", encoding="utf-8", errors="replace") as fp:
            orig = fp.read()
        updated = process_html(orig)
        if updated != orig:
            with open(rel, "w", encoding="utf-8") as fp:
                fp.write(updated)
            changed += 1
    print(f"apply_calculator_css: updated {changed}/{len(targets)} files.")


if __name__ == "__main__":
    main()
