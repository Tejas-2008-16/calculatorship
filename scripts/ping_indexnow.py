#!/usr/bin/env python3
"""
Submit all canonical URLs from sitemap.xml to Bing / OpenAI / Copilot / DuckDuckGo
via the free IndexNow protocol once deployed live on https://www.calculatorship.in/.

Usage (after Vercel deploy):
  python scripts/ping_indexnow.py
"""

import json
import urllib.request
import xml.etree.ElementTree as ET

HOST = "www.calculatorship.in"
KEY = "c41c09e2f8a44b199d7a3c5e81f2d6b4"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"


def main():
    tree = ET.parse("sitemap.xml")
    root = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [el.text.strip() for el in root.findall("sm:url/sm:loc", ns) if el.text]
    if not urls:
        raise RuntimeError("No URLs found in sitemap.xml")

    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    print(f"Submitting {len(urls)} canonical URLs to IndexNow ({KEY_LOCATION})...")
    with urllib.request.urlopen(req, timeout=20) as resp:
        print(f"IndexNow HTTP Status: {resp.status} {resp.reason}")
        body = resp.read().decode("utf-8", errors="replace")
        if body:
            print(body)


if __name__ == "__main__":
    main()
