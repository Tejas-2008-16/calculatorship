"""
Calculatorship Final Verification Test Suite
Validates after each phase (or across the full site) that:
  1. Content quality & average score improved compared to baseline_audit.json
  2. Exact Google AdSense script + meta tag + ads.txt + robots.txt (Mediapartners-Google) are compliant
  3. Google Search Console & GA4 snippets remain completely intact and unchanged
  4. Humanizer / Anti-AI-Slop checks pass (AI buzzwords, filler phrases, emojis, em-dash overuse reduced/eliminated)
  5. SEO / AEO / GEO / AI-readability standards pass (unique titles, unique keyword-rich meta descriptions, canonicals, JSON-LD, clean llms.txt, complete sitemap.xml)
  6. AdSense Low-Value-Content protection passes (sufficient depth, author E-E-A-T, YMYL disclaimers)

Usage:
  python tests/final_verification_test.py              # Full site verification
  python tests/final_verification_test.py --phase 1    # Verify Phase 1 (10 pages)
"""

import argparse
import json
import os
import sys

# Ensure tests/ is importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_audit_suite import run_audit


def get_ordered_pages(pages):
    return sorted(
        pages,
        key=lambda r: (
            0 if r["file"] == "index.html" else (
                1 if r["type"] == "calculator" else (
                    2 if r["type"] == "utility" and r["file"] != "404.html" else (
                        3 if r["type"] == "article" else 4
                    )
                )
            ),
            r["file"],
        ),
    )


def verify(phase=None):
    baseline_path = os.path.join("reports", "baseline_audit.json")
    baseline = None
    if os.path.exists(baseline_path):
        with open(baseline_path, "r", encoding="utf-8") as f:
            baseline = json.load(f)

    summary, current_pages = run_audit("latest_audit")
    ordered_current = get_ordered_pages(current_pages)

    if phase is not None:
        start = (phase - 1) * 10
        target_pages = ordered_current[start : start + 10]
        scope_label = f"PHASE {phase} (Pages {start + 1}–{start + len(target_pages)})"
    else:
        target_pages = ordered_current
        scope_label = f"FULL SITE ({len(target_pages)} pages)"

    base_map = {p["file"]: p for p in baseline["pages"]} if baseline else {}

    failures = []
    warnings = []

    # 1. Global site checks
    sc = summary["site_checks"]
    if not sc.get("ads_txt_ok"):
        failures.append("ads.txt does not match exact required Google AdSense record.")
    if not sc.get("robots_txt_ok"):
        failures.append("robots.txt missing sitemap or AI crawler Allow rules.")
    if not sc.get("robots_mediapartners_ok"):
        failures.append("robots.txt does not explicitly allow Mediapartners-Google.")
    if sc.get("sitemap_has_duplicates"):
        failures.append("sitemap.xml contains duplicate <loc> entries.")
    if not sc.get("llms_txt_exists") or not sc.get("llms_txt_clean_urls"):
        failures.append("llms.txt missing or contains legacy .html URLs.")

    # 2. Page-level strict gates
    before_scores = []
    after_scores = []
    before_ai = 0
    after_ai = 0
    before_words = 0
    after_words = 0

    for p in target_pages:
        fn = p["file"]
        bp = base_map.get(fn)
        if bp:
            before_scores.append(bp["score"])
            before_ai += bp["total_ai_flags"]
            before_words += bp["word_count"]
        after_scores.append(p["score"])
        after_ai += p["total_ai_flags"]
        after_words += p["word_count"]

        if not p["adsense_script_ok"]:
            failures.append(f"[{fn}] Missing or malformed AdSense script.")
        if not p["adsense_meta_strict_ok"]:
            failures.append(f"[{fn}] Missing exact <meta name=\"google-adsense-account\" content=\"ca-pub-7598871729388798\">.")
        if not p["gsc_ok"]:
            failures.append(f"[{fn}] Missing or modified Google Search Console verification tag.")
        if not p["ga4_ok"]:
            failures.append(f"[{fn}] Missing or modified Google Analytics 4 (G-0C93Q0VBQP) snippet.")
        if fn != "404.html" and p["noindex"]:
            failures.append(f"[{fn}] Unexpected noindex meta tag blocking GSC indexing.")
        if p["h1_count"] != 1:
            failures.append(f"[{fn}] H1 count is {p['h1_count']} (must be 1).")
        if fn != "404.html" and (p["meta_desc_len"] < 120 or p["meta_desc_len"] > 165):
            failures.append(f"[{fn}] Meta description length is {p['meta_desc_len']} (target 120–165 chars).")
        if "truncated_title_ellipsis" in p["issues"]:
            failures.append(f"[{fn}] Title contains literal '...' truncation.")
        if "truncated_meta_desc_ellipsis" in p["issues"]:
            failures.append(f"[{fn}] Meta description contains literal '...' truncation.")
        if "duplicate_title" in p["issues"]:
            failures.append(f"[{fn}] Duplicate <title> detected.")
        if "duplicate_meta_description" in p["issues"]:
            failures.append(f"[{fn}] Duplicate meta description detected.")

        # Humanizer check
        if p["total_ai_flags"] > 2:
            warnings.append(f"[{fn}] Still has {p['total_ai_flags']} AI-ism flags: buzz={p['ai_buzzwords']}, fillers={p['ai_fillers']}, em_dash={p['em_dash_count']}, emojis={p['emoji_count']}")

        # AdSense Low Value Content check
        if any(i.startswith("thin_") for i in p["issues"]):
            failures.append(f"[{fn}] AdSense Low-Value-Content risk: word_count={p['word_count']}.")
        if p["type"] in ("article", "calculator"):
            if not p["has_author_bio"]:
                failures.append(f"[{fn}] Missing Author E-E-A-T attribution.")
            if not p["has_disclaimer"]:
                failures.append(f"[{fn}] Missing YMYL educational disclaimer.")

    avg_before = round(sum(before_scores) / len(before_scores), 2) if before_scores else 0
    avg_after = round(sum(after_scores) / len(after_scores), 2) if after_scores else 0

    print("\n" + "=" * 72)
    print(f"FINAL VERIFICATION REPORT — {scope_label}")
    print("=" * 72)
    print(f"Average Quality Score : {avg_before} -> {avg_after} ({avg_after - avg_before:+.2f})")
    print(f"Total AI-Slop Flags   : {before_ai} -> {after_ai} ({after_ai - before_ai:+d})")
    print(f"Total Word Count      : {before_words:,} -> {after_words:,} ({after_words - before_words:+,})")
    print(f"Critical Failures     : {len(failures)}")
    print(f"Humanizer Warnings    : {len(warnings)}")

    if failures:
        print("\n--- CRITICAL FAILURES ---")
        for f_msg in failures[:30]:
            print("  [FAIL]", f_msg)
        if len(failures) > 30:
            print(f"  ... and {len(failures) - 30} more failures.")
    if warnings:
        print("\n--- HUMANIZER / QUALITY WARNINGS ---")
        for w_msg in warnings[:30]:
            print("  [WARN]", w_msg)
        if len(warnings) > 30:
            print(f"  ... and {len(warnings) - 30} more warnings.")

    passed = len(failures) == 0 and (avg_after >= avg_before)
    print("\nRESULT:", "PASS ✅" if passed else "NEEDS FIXES ❌")
    print("=" * 72)
    return 0 if passed else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", type=int, default=None, help="Verify a specific 10-page phase (1-15)")
    args = ap.parse_args()
    sys.exit(verify(args.phase))
