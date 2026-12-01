"""Compare current HTML files against tools/baseline/ using tools/allowed-diffs.json."""

import json
import os
import sys

from seo_snapshot import collect_html_files, snapshot_html

BASELINE_DIR = "tools/baseline"
ALLOWLIST_PATH = "tools/allowed-diffs.json"


def load_allowlist() -> dict:
    if not os.path.exists(ALLOWLIST_PATH):
        return {}
    with open(ALLOWLIST_PATH, "r", encoding="utf-8") as fp:
        return json.load(fp)


def filter_meta(meta_list: list[dict[str, str]], allowed_props: set[str]) -> list[dict[str, str]]:
    filtered = []
    for m in meta_list:
        prop = m.get("property", "") or m.get("name", "")
        if prop in allowed_props:
            m = {k: v for k, v in m.items() if k != "content"}
        filtered.append(m)
    return filtered


def strip_removed_imgs(items: list, removed: set[str], is_dict: bool = False) -> list:
    if not removed:
        return items
    if is_dict:
        return [x for x in items if x.get("src", "") not in removed]
    return [x for x in items if x not in removed]


def strip_jsonld_images(obj: object, removed: set[str]) -> object:
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "image" and (not removed or (isinstance(v, str) and any(r in v for r in removed))):
                continue
            out[k] = strip_jsonld_images(v, removed)
        return out
    if isinstance(obj, list):
        return [strip_jsonld_images(x, removed) for x in obj]
    return obj


def compare_file(rel: str, baseline: dict, current: dict, allow: dict) -> list[str]:
    diffs: list[str] = []
    allowed_meta = set(allow.get("allow_meta_properties", []))
    removed_imgs = set(allow.get("removed_ai_images", []))
    allow_jsonld_img = allow.get("allow_jsonld_image_for_removed", False)

    for key in ("title", "canonical", "hreflang", "robots", "headings", "visible_text", "hrefs", "ids"):
        if baseline.get(key) != current.get(key):
            diffs.append(f"{rel}: mismatch in '{key}'")

    if filter_meta(baseline.get("meta", []), allowed_meta) != filter_meta(current.get("meta", []), allowed_meta):
        diffs.append(f"{rel}: mismatch in 'meta'")

    if strip_removed_imgs(baseline.get("srcs", []), removed_imgs) != current.get("srcs", []):
        diffs.append(f"{rel}: mismatch in 'srcs'")

    if strip_removed_imgs(baseline.get("img_alts", []), removed_imgs, is_dict=True) != current.get("img_alts", []):
        diffs.append(f"{rel}: mismatch in 'img_alts'")

    b_ld = baseline.get("json_ld", [])
    c_ld = current.get("json_ld", [])
    if allow_jsonld_img and removed_imgs:
        b_ld = strip_jsonld_images(b_ld, removed_imgs)
        c_ld = strip_jsonld_images(c_ld, removed_imgs)
    if b_ld != c_ld:
        diffs.append(f"{rel}: mismatch in 'json_ld'")

    return diffs


def main() -> int:
    allow = load_allowlist()
    current_files = collect_html_files(".")
    baseline_files: list[str] = []
    for dirpath, _, filenames in os.walk(BASELINE_DIR):
        for f in filenames:
            if f.endswith(".json"):
                rel = os.path.relpath(os.path.join(dirpath, f), BASELINE_DIR).replace("\\", "/")
                baseline_files.append(rel[:-5])
    baseline_files.sort()

    errors: list[str] = []
    if current_files != baseline_files:
        added = set(current_files) - set(baseline_files)
        removed = set(baseline_files) - set(current_files)
        if added:
            errors.append(f"Added HTML files: {sorted(added)}")
        if removed:
            errors.append(f"Removed HTML files: {sorted(removed)}")

    for rel in sorted(set(current_files) & set(baseline_files)):
        with open(os.path.join(BASELINE_DIR, rel + ".json"), "r", encoding="utf-8") as fp:
            baseline = json.load(fp)
        with open(rel, "r", encoding="utf-8", errors="replace") as fp:
            current = snapshot_html(fp.read())
        errors.extend(compare_file(rel, baseline, current, allow))

    if errors:
        print("SEO DIFF FAILED:")
        for e in errors[:50]:
            print(f"  - {e}")
        if len(errors) > 50:
            print(f"  ... and {len(errors) - 50} more")
        return 1

    print(f"SEO DIFF PASSED: {len(current_files)} files match baseline.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
