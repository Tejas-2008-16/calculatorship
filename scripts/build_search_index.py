import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES_DIR = os.path.join(ROOT, "src", "pages")
OUT_PATH = os.path.join(ROOT, "search-index.json")


def infer_category(slug: str, title: str) -> str:
    s = (slug + " " + title).lower()
    if any(k in s for k in ("tax", "80c", "80d", "80g", "80gg", "80ccd", "hra", "salary", "ctc", "itr", "ais", "tis", "26as", "tcs", "tds", "gratuity", "leave-encashment", "pay-commission", "freelancer", "dividend", "54ec", "54f", "gift-tax")):
        return "Tax & Salary"
    if any(k in s for k in ("loan", "emi", "fd", "rd", "ppf", "epf", "scss", "ssy", "kvp", "nsc", "pomis", "potd", "rbi-", "treasury", "emergency-fund", "credit-score", "simple-interest", "compound-interest", "inflation")):
        return "Loans & Savings"
    if any(k in s for k in ("sip", "lumpsum", "mutual-fund", "nifty", "cagr", "xirr", "swp", "stp", "nps", "sgb", "gold", "silver", "ipo", "reit", "ulip", "stock", "elss", "flexi-cap", "nav", "muhurat", "portfolio", "retirement", "rule-of-72", "1-crore")):
        return "Invest"
    return "Guides"


def main():
    items = []
    for path in sorted(glob.glob(os.path.join(PAGES_DIR, "*.njk"))):
        raw = open(path, "r", encoding="utf-8").read()
        if not raw.startswith("---json"):
            continue
        fm_str = raw.split("---json", 1)[1].split("\n---", 1)[0].strip()
        fm = json.loads(fm_str)
        slug = fm.get("slug", "")
        if slug in ("404", "sitemap"):
            continue
        title = fm.get("title", "").replace(" — Calculatorship", "").replace(" | Calculatorship", "").strip()
        desc = fm.get("description", "").strip()
        items.append({
            "title": title,
            "description": desc,
            "slug": "/" if slug == "index" else f"/{slug}",
            "category": infer_category(slug, title),
        })

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)
    print(f"Generated search-index.json with {len(items)} entries.")


if __name__ == "__main__":
    main()
