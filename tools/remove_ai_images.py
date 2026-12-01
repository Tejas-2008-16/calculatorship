"""Remove AI-generated *-card.webp img tags, log to docs/removed-images.md, and update allowed-diffs.json."""

import json
import os
import re

from seo_snapshot import collect_html_files

IMG_TAG_RE = re.compile(r'<img\b[^>]*\bsrc=["\']([^"\']*-card\.webp)["\'][^>]*>', re.IGNORECASE)


def main() -> None:
    files = collect_html_files(".")
    removed_srcs: set[str] = set()
    changed_files = 0

    for rel in files:
        with open(rel, "r", encoding="utf-8", errors="replace") as fp:
            orig = fp.read()

        def _repl(m: re.Match) -> str:
            removed_srcs.add(m.group(1))
            return ""

        updated = IMG_TAG_RE.sub(_repl, orig)
        if updated != orig:
            with open(rel, "w", encoding="utf-8") as fp:
                fp.write(updated)
            changed_files += 1

    # Delete unreferenced *-card.webp files on disk
    deleted_files: list[str] = []
    for src in sorted(removed_srcs):
        disk_path = src.lstrip("/")
        if os.path.exists(disk_path):
            os.remove(disk_path)
            deleted_files.append(disk_path)

    os.makedirs("docs", exist_ok=True)
    with open("docs/removed-images.md", "w", encoding="utf-8") as fp:
        fp.write("# Removed AI-Generated Images\n\n")
        for p in deleted_files:
            fp.write(f"- `{p}`\n")

    allow_path = "tools/allowed-diffs.json"
    with open(allow_path, "r", encoding="utf-8") as fp:
        allow = json.load(fp)
    allow["removed_ai_images"] = sorted(removed_srcs)
    with open(allow_path, "w", encoding="utf-8") as fp:
        json.dump(allow, fp, indent=2)

    print(f"Updated {changed_files} HTML files, deleted {len(deleted_files)} images.")


if __name__ == "__main__":
    main()
