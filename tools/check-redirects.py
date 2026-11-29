#!/usr/bin/env python3
"""Verify every redirect in vercel.json resolves to a final 200 target in 1 hop (no chains, loops, or 404s)."""

import json
import os
import sys


def target_exists(dest):
    if dest.startswith("http://") or dest.startswith("https://"):
        return True  # host-level redirect
    if ":path*" in dest:
        return True  # wildcard cleanUrls rule
    path = dest.split("?")[0].split("#")[0]
    if path == "/":
        return os.path.isfile("index.html")
    cand = path.lstrip("/")
    return os.path.isfile(cand) or os.path.isfile(cand + ".html")


def main():
    vj = json.load(open("vercel.json", "r", encoding="utf-8"))
    redirects = vj.get("redirects", [])
    src_map = {r["source"]: r["destination"] for r in redirects if "has" not in r}

    chains = []
    loops = []
    bad_targets = []
    live_conflicts = []

    for r in redirects:
        if "has" in r:
            continue
        src = r["source"]
        dst = r["destination"]

        # Check if source is a live page (excluding .html -> cleanUrl rules and case-normalization rules)
        if not src.endswith(".html") and src != "/index" and src.lower() != dst.lower():
            cand = src.lstrip("/")
            if os.path.isfile(cand + ".html"):
                live_conflicts.append((src, dst))

        if dst == src:
            loops.append((src, dst))
        elif dst in src_map and src_map[dst] != dst:
            chains.append((src, dst, src_map[dst]))

        if not target_exists(dst):
            bad_targets.append((src, dst))

    print(f"Checked {len(redirects)} redirect rules in vercel.json")
    print(f"Chains: {len(chains)} | Loops: {len(loops)} | 404 targets: {len(bad_targets)} | Live conflicts: {len(live_conflicts)}")
    for x in chains[:10]: print("  CHAIN:", x)
    for x in loops[:10]: print("  LOOP:", x)
    for x in bad_targets[:10]: print("  404 TARGET:", x)
    for x in live_conflicts[:10]: print("  LIVE CONFLICT:", x)
    problems = len(chains) + len(loops) + len(bad_targets) + len(live_conflicts)
    return 1 if problems > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
