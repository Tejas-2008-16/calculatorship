#!/usr/bin/env python3
"""Crawl all local HTML files and verify internal links, redirects, and sitemap.xml."""

import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlparse


BASE_URL = "https://www.calculatorship.in"


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if tag == "a" and "href" in attr_map:
            self.links.append(attr_map["href"])


def load_html_files():
    files = sorted(glob.glob("*.html") + glob.glob("guides/*.html"))
    return [f.replace("\\", "/") for f in files]


def main():
    html_files = load_html_files()

    # Map clean URLs and static assets on disk
    valid_routes = {"/"}
    indexable_urls = set()
    for f in html_files:
        if f == "index.html":
            valid_routes.add("/")
            indexable_urls.add(BASE_URL + "/")
        elif f == "404.html":
            continue
        else:
            clean = "/" + f[:-5]
            valid_routes.add(clean)
            indexable_urls.add(BASE_URL + clean)

    # Load vercel.json redirects (ignore host-level wildcard redirect)
    vj = json.load(open("vercel.json", "r", encoding="utf-8"))
    redirect_sources = set()
    for r in vj.get("redirects", []):
        if "has" in r:
            continue
        redirect_sources.add(r["source"])

    broken_links = []
    redirected_links = []

    for f in html_files:
        txt = open(f, "r", encoding="utf-8", errors="ignore").read()
        parser = LinkParser()
        parser.feed(txt)
        for href in parser.links:
            href = href.strip()
            if not href or href.startswith(("#", "mailto:", "tel:", "javascript:")):
                continue
            parsed = urlparse(href)
            if parsed.scheme in ("http", "https"):
                if parsed.netloc not in ("www.calculatorship.in", "calculatorship.in"):
                    continue
                path = parsed.path or "/"
            else:
                path = parsed.path
                if not path:
                    continue
                if not path.startswith("/"):
                    # Relative path resolution
                    base_dir = "/" + os.path.dirname(f)
                    path = os.path.normpath(os.path.join(base_dir, path)).replace("\\", "/")

            # Strip trailing slash except root
            if path != "/" and path.endswith("/"):
                path = path.rstrip("/")

            if path in redirect_sources:
                redirected_links.append((f, href, path))
                continue

            # Check if it's a valid clean route or static file on disk
            if path in valid_routes:
                continue
            disk_candidate = path.lstrip("/")
            if disk_candidate and os.path.isfile(disk_candidate):
                continue
            broken_links.append((f, href, path))

    # Parse sitemap.xml
    tree = ET.parse("sitemap.xml")
    root = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap_urls = set()
    for u in root.findall("sm:url", ns):
        loc = u.find("sm:loc", ns)
        if loc is not None and loc.text:
            sitemap_urls.add(loc.text.strip())

    missing_from_sitemap = sorted(indexable_urls - sitemap_urls)
    sitemap_missing_file = sorted(sitemap_urls - indexable_urls)

    print(f"Crawled HTML files: {len(html_files)}")
    print(f"Sitemap URLs: {len(sitemap_urls)}")
    print(f"Broken internal links: {len(broken_links)}")
    for item in broken_links[:20]:
        print("  BROKEN:", item)
    print(f"Links to redirected URLs: {len(redirected_links)}")
    for item in redirected_links[:20]:
        print("  REDIRECTED:", item)
    print(f"Pages missing from sitemap: {len(missing_from_sitemap)}")
    for item in missing_from_sitemap[:20]:
        print("  MISSING IN SITEMAP:", item)
    print(f"Sitemap URLs with no file: {len(sitemap_missing_file)}")
    for item in sitemap_missing_file[:20]:
        print("  NO FILE FOR SITEMAP URL:", item)

    problems = len(broken_links) + len(redirected_links) + len(missing_from_sitemap) + len(sitemap_missing_file)
    print(f"Total problems: {problems}")
    return 1 if problems > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
