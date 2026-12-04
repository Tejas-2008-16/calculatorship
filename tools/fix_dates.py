#!/usr/bin/env python3
"""Fix article published/updated dates from Git history, update sitemap, blog.html, index.html, and search-index.json."""

import argparse
import csv
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from bs4 import BeautifulSoup

DOMAIN_START = "2026-07-10"
TODAY = "2026-12-04"

NON_ARTICLE_FILES = {
    "index.html", "404.html", "about.html", "author.html", "blog.html",
    "calculators.html", "contact.html", "cookies.html", "corrections.html",
    "disclaimer.html", "editorial-policy.html", "privacy.html",
    "sitemap.html", "styleguide.html", "terms.html",
    "sip.html", "lumpsum.html", "step-up.html", "goal.html",
}


def is_article_file(p: Path) -> bool:
    if p.name in NON_ARTICLE_FILES:
        return False
    if "calculator" in p.name or p.name == "budget-planner.html":
        return False
    return True


def fmt_human_date(iso: str) -> str:
    dt = datetime.strptime(iso, "%Y-%m-%d")
    return f"{dt.day} {dt.strftime('%b %Y')}"


def normalize_main(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main") or soup.find("article") or soup.body
    if not main:
        return ""
    for tag in main(["script", "style", "header", "footer", "nav"]):
        tag.decompose()
    text = main.get_text(" ", strip=True)
    text = re.sub(r"\b20\d{2}-\d{2}-\d{2}\b", "", text)
    text = re.sub(r"\b(Published|Updated|Last reviewed)\s*:?\s*[0-9A-Za-z,\s]{4,25}", "", text, flags=re.I)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def get_git_dates(fname: str) -> tuple[str, str]:
    # Oldest commit that added the file
    res_add = subprocess.run(
        ["git", "log", "--follow", "--diff-filter=A", "--format=%ad", "--date=short", "--", fname],
        capture_output=True, text=True, check=False
    )
    add_dates = [d.strip() for d in res_add.stdout.splitlines() if d.strip()]
    published = add_dates[-1] if add_dates else ""

    # Commits touching this file, newest first
    res_log = subprocess.run(
        ["git", "log", "--format=%H %ad", "--date=short", "--", fname],
        capture_output=True, text=True, check=False
    )
    commits = []
    for line in res_log.stdout.splitlines():
        parts = line.strip().split()
        if len(parts) == 2:
            commits.append((parts[0], parts[1]))

    if not published and commits:
        published = commits[-1][1]

    updated = ""
    if len(commits) > 1:
        latest_hash, latest_date = commits[0]
        latest_show = subprocess.run(
            ["git", "show", f"{latest_hash}:{fname}"],
            capture_output=True, text=True, errors="replace", check=False
        )
        latest_norm = normalize_main(latest_show.stdout)
        # Walk backwards to find when normalized body actually changed
        for i in range(1, len(commits)):
            prev_hash, _ = commits[i]
            prev_show = subprocess.run(
                ["git", "show", f"{prev_hash}:{fname}"],
                capture_output=True, text=True, errors="replace", check=False
            )
            if normalize_main(prev_show.stdout) != latest_norm:
                updated = latest_date
                break

    if updated == published:
        updated = ""

    return published, updated


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(".")
    overrides = {}
    ov_path = root / "tools" / "date_overrides.csv"
    if ov_path.exists():
        with ov_path.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row.get("file"):
                    overrides[row["file"].strip()] = (
                        row.get("published", "").strip(),
                        row.get("updated", "").strip(),
                    )

    reviewed = {}
    rev_path = root / "tools" / "reviewed.csv"
    if rev_path.exists():
        with rev_path.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row.get("file") and row.get("date"):
                    reviewed[row["file"].strip()] = row["date"].strip()

    articles = sorted(p for p in root.glob("*.html") if is_article_file(p))
    report_rows = []
    article_dates = {}
    flagged_count = 0
    pages_changed = 0

    for p in articles:
        fname = p.name
        pub, upd = get_git_dates(fname)
        source = "git"
        if fname in overrides:
            ov_pub, ov_upd = overrides[fname]
            if ov_pub:
                pub = ov_pub
            if ov_upd is not None:
                upd = ov_upd
            source = "override"

        flags = []
        if not pub or pub < DOMAIN_START:
            flags.append("published_before_domain_start")
        if pub > TODAY or (upd and upd > TODAY):
            flags.append("date_after_today")
        if upd and pub and upd < pub:
            flags.append("updated_before_published")
        if pub == "2026-11-30":
            flags.append("first_commit_2026-11-30")

        if flags:
            flagged_count += 1

        report_rows.append((fname, pub, upd, source, ";".join(flags)))
        article_dates[fname] = (pub, upd)

        # Update HTML
        html = p.read_text("utf-8", errors="replace")
        new_html = html

        if pub:
            pub_html = f'Published <time datetime="{pub}">{fmt_human_date(pub)}</time>'
            if upd:
                pub_html += f' &middot; Updated <time datetime="{upd}">{fmt_human_date(upd)}</time>'

            # Replace byline date pattern (e.g., "Updated 2026-11-30" or "Published ...")
            new_html = re.sub(
                r"(?:Published|Updated)\s+(?:<time[^>]*>[^<]*</time>|\d{4}-\d{2}-\d{2}|[0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4})(?:\s*(?:&middot;|·)\s*Updated\s+(?:<time[^>]*>[^<]*</time>|\d{4}-\d{2}-\d{2}|[0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4}))?",
                pub_html,
                new_html,
                count=1,
                flags=re.I,
            )

        # Remove "Last reviewed: 2026-11-30" unless in reviewed.csv
        if fname not in reviewed:
            new_html = re.sub(
                r"<p[^>]*>\s*Last reviewed:\s*2026-11-30[^<]*</p>\s*",
                "",
                new_html,
                flags=re.I,
            )
            new_html = re.sub(r"Last reviewed:\s*2026-11-30\.?\s*", "", new_html, flags=re.I)

        # Update JSON-LD Article datePublished / dateModified if present
        if '"@type": "Article"' in new_html and pub:
            new_html = re.sub(r'("datePublished"\s*:\s*")[^"]*(")', rf'\g<1>{pub}\2', new_html)
            mod_val = upd if upd else pub
            new_html = re.sub(r'("dateModified"\s*:\s*")[^"]*(")', rf'\g<1>{mod_val}\2', new_html)

        if new_html != html:
            pages_changed += 1
            if not args.dry_run:
                p.write_text(new_html, "utf-8")

    # Write date_report.csv
    if not args.dry_run:
        with (root / "tools" / "date_report.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["file", "published", "updated", "source", "flagged"])
            w.writerows(report_rows)

    # Update sitemap.xml <lastmod>
    sitemap_path = root / "sitemap.xml"
    sitemap_text = sitemap_path.read_text("utf-8")
    sitemap_updated = 0
    for fname, (pub, upd) in article_dates.items():
        if not pub:
            continue
        target_date = upd if upd else pub
        slug = fname[:-5]
        pattern = rf"(<url>\s*<loc>https://www\.calculatorship\.in/{re.escape(slug)}</loc>\s*<lastmod>)[^<]*(</lastmod>)"
        sitemap_text, cnt = re.subn(pattern, rf"\g<1>{target_date}\2", sitemap_text)
        sitemap_updated += cnt
    if not args.dry_run and sitemap_updated > 0:
        sitemap_path.write_text(sitemap_text, "utf-8")

    # Update blog.html: sort cards newest-first by published (ties by updated)
    blog_path = root / "blog.html"
    blog_text = blog_path.read_text("utf-8")
    blog_soup = BeautifulSoup(blog_text, "html.parser")
    cards = blog_soup.find_all(attrs={"data-blog-cat": True})
    blog_changed = False
    if cards:
        parent = cards[0].parent
        card_items = []
        for c in cards:
            a = c.find("a", href=True)
            href = a["href"].strip("/") if a else ""
            fname = f"{href}.html" if href and not href.endswith(".html") else href
            pub, upd = article_dates.get(fname, ("", ""))
            # Update visible date on card if a <time> or date span exists
            if pub:
                t_el = c.find("time")
                if t_el:
                    t_el["datetime"] = pub
                    t_el.string = fmt_human_date(pub)
            card_items.append(((pub, upd), c))
        card_items.sort(key=lambda x: (x[0][0], x[0][1]), reverse=True)
        for _, c in card_items:
            parent.append(c)
        if not args.dry_run:
            blog_path.write_text(str(blog_soup), "utf-8")
        blog_changed = True

    # Update search-index.json if it has dates
    si_path = root / "search-index.json"
    si_updated = 0
    if si_path.exists():
        si_data = json.loads(si_path.read_text("utf-8"))
        if isinstance(si_data, list):
            for item in si_data:
                url = item.get("url", "").strip("/")
                fname = f"{url}.html" if url and not url.endswith(".html") else url
                if fname in article_dates and "date" in item and article_dates[fname][0]:
                    item["date"] = article_dates[fname][0]
                    si_updated += 1
        if not args.dry_run and si_updated > 0:
            si_path.write_text(json.dumps(si_data, ensure_ascii=False, indent=2) + "\n", "utf-8")

    mode = "DRY RUN" if args.dry_run else "APPLIED"
    print(f"[{mode}] Articles scanned: {len(articles)}")
    print(f"[{mode}] Pages changed: {pages_changed}")
    print(f"[{mode}] Flagged files: {flagged_count}")
    print(f"[{mode}] Sitemap <lastmod> updated: {sitemap_updated}")
    print(f"[{mode}] blog.html sorted: {blog_changed}")
    print(f"[{mode}] search-index.json dates updated: {si_updated}")


if __name__ == "__main__":
    main()
