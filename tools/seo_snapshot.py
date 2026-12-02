"""SEO and content snapshot tool for all HTML files in the repository."""

import argparse
import json
import os
import re
from html.parser import HTMLParser

EXCLUDE_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "tools",
    "docs",
    "scripts",
    "research",
    ".agents",
}

HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.in_title = False
        self.meta_tags: list[dict[str, str]] = []
        self.canonical: list[str] = []
        self.hreflang: list[dict[str, str]] = []
        self.robots: list[str] = []
        self.json_ld: list[object] = []
        self.in_json_ld = False
        self.json_ld_parts: list[str] = []
        self.headings: list[dict[str, str]] = []
        self.heading_stack: list[tuple[str, list[str]]] = []
        self.visible_text_parts: list[str] = []
        self.skip_text_depth = 0
        self.hrefs: list[str] = []
        self.srcs: list[str] = []
        self.img_alts: list[dict[str, str]] = []
        self.ids: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_l = tag.lower()
        attr_dict = {k.lower(): (v if v is not None else "") for k, v in attrs}

        if "id" in attr_dict and attr_dict["id"]:
            self.ids.append(attr_dict["id"])

        if "href" in attr_dict:
            self.hrefs.append(attr_dict["href"])
        if "src" in attr_dict:
            self.srcs.append(attr_dict["src"])

        if tag_l == "title":
            self.in_title = True
        elif tag_l == "meta":
            self.meta_tags.append(dict(sorted(attr_dict.items())))
            if attr_dict.get("name", "").lower() == "robots":
                self.robots.append(attr_dict.get("content", ""))
        elif tag_l == "link":
            rel = attr_dict.get("rel", "").lower().split()
            if "canonical" in rel and "href" in attr_dict:
                self.canonical.append(attr_dict["href"])
            if "alternate" in rel and "hreflang" in attr_dict:
                self.hreflang.append({
                    "hreflang": attr_dict.get("hreflang", ""),
                    "href": attr_dict.get("href", ""),
                })
        elif tag_l == "img":
            self.img_alts.append({
                "src": attr_dict.get("src", ""),
                "alt": attr_dict.get("alt", ""),
            })
        elif tag_l == "script":
            self.skip_text_depth += 1
            if attr_dict.get("type", "").lower() == "application/ld+json":
                self.in_json_ld = True
                self.json_ld_parts = []
        elif tag_l == "style":
            self.skip_text_depth += 1

        if tag_l in HEADING_TAGS:
            self.heading_stack.append((tag_l, []))

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "title":
            self.in_title = False
        elif tag_l == "script":
            if self.in_json_ld:
                raw = "".join(self.json_ld_parts).strip()
                if raw:
                    try:
                        self.json_ld.append(json.loads(raw))
                    except json.JSONDecodeError:
                        self.json_ld.append(raw)
                self.in_json_ld = False
                self.json_ld_parts = []
            if self.skip_text_depth > 0:
                self.skip_text_depth -= 1
        elif tag_l == "style":
            if self.skip_text_depth > 0:
                self.skip_text_depth -= 1

        if tag_l in HEADING_TAGS and self.heading_stack:
            h_tag, parts = self.heading_stack.pop()
            self.headings.append({"tag": h_tag, "text": normalize_ws("".join(parts))})

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_json_ld:
            self.json_ld_parts.append(data)
        if self.skip_text_depth == 0:
            self.visible_text_parts.append(data)
        if self.heading_stack:
            self.heading_stack[-1][1].append(data)


def snapshot_html(html_content: str) -> dict:
    parser = PageParser()
    parser.feed(html_content)
    parser.close()
    return {
        "title": normalize_ws("".join(parser.title_parts)),
        "meta": parser.meta_tags,
        "canonical": parser.canonical,
        "hreflang": parser.hreflang,
        "robots": parser.robots,
        "json_ld": parser.json_ld,
        "headings": parser.headings,
        "visible_text": normalize_ws(" ".join(parser.visible_text_parts)),
        "hrefs": parser.hrefs,
        "srcs": parser.srcs,
        "img_alts": parser.img_alts,
        "ids": parser.ids,
    }


def collect_html_files(root: str = ".") -> list[str]:
    files: list[str] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
        for f in sorted(filenames):
            if f.lower().endswith(".html"):
                rel = os.path.relpath(os.path.join(dirpath, f), root).replace("\\", "/")
                files.append(rel)
    return sorted(files)


def write_baseline(root: str = ".", out_dir: str = "tools/baseline") -> int:
    files = collect_html_files(root)
    for rel in files:
        src_path = os.path.join(root, rel)
        with open(src_path, "r", encoding="utf-8", errors="replace") as fp:
            data = snapshot_html(fp.read())
        out_path = os.path.join(out_dir, rel + ".json")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fp:
            json.dump(data, fp, indent=2, ensure_ascii=False, sort_keys=True)
    return len(files)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate SEO/content baseline snapshot.")
    parser.add_argument("--out", default="tools/baseline", help="Output directory")
    args = parser.parse_args()
    count = write_baseline(".", args.out)
    print(f"Snapshotted {count} HTML files to {args.out}")


if __name__ == "__main__":
    main()
