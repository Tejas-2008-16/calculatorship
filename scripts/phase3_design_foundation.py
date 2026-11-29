#!/usr/bin/env python3
"""
Phase 3: Shared Design Foundation Build & Synchronization (v8.0)
- Compiles style.src.css -> style.css and theme.src.js -> theme.js safely.
- Eliminates font double-fetch (single Inter variable WOFF2 @font-face + preload across all 155 pages).
- Synchronizes #critical-css with full calculatorship-design-system tokens.css variables.
- Updates /style.css?v=8.0 and /theme.js?v=8.0 across all 155 HTML pages while strictly
  preserving every protected AdSense, GSC, and GA4 snippet against audit/baseline-snippets.json.
"""

import glob
import json
import re

with open("audit/baseline-snippets.json", encoding="utf-8") as f:
    BASELINE = json.load(f)

CRITICAL_CSS_V8 = (
    '<style id="critical-css">'
    "@font-face{font-family:'Inter';font-style:normal;font-weight:400 700;font-display:swap;src:url('/fonts/inter.woff2') format('woff2')}"
    ":root{"
    "--brand-primary:#0B2545;--brand-primary-hover:#081B33;"
    "--brand-secondary:#0E4D7B;--brand-secondary-hover:#093657;--brand-secondary-soft:#EBF3FA;"
    "--brand-accent:#047857;--brand-accent-soft:#ECFDF5;--brand-accent-border:#A7F3D0;"
    "--btn-primary-bg:#0B2545;--btn-primary-hover:#081B33;--btn-primary-fg:#FFFFFF;"
    "--bg-page:#FFFFFF;--bg-band:#F4F7FA;--bg-surface:#FFFFFF;--bg-subtle:#EAEFF5;"
    "--bg-header:rgba(255,255,255,0.96);--hero-bg:#0B2545;"
    "--text-primary:#0D1B2A;--text-secondary:#334155;--text-muted:#526273;"
    "--hero-text:#FFFFFF;--hero-muted:#CBD8E6;--hero-link:#93C5FD;"
    "--border-soft:#DCE3EB;--border-medium:#BCC7D4;--border-strong:#0D1B2A;"
    "--status-success-fg:#065F46;--status-success-bg:#ECFDF5;--status-success-border:#A7F3D0;"
    "--status-warning-fg:#92400E;--status-warning-bg:#FFFBEB;--status-warning-border:#FCD34D;"
    "--status-error-fg:#B91C1C;--status-error-bg:#FEF2F2;--status-error-border:#FECACA;"
    "--status-info-fg:#0E4D7B;--status-info-bg:#EBF3FA;--status-info-border:#BFDBFE;"
    "--chart-1:#0E4D7B;--chart-2:#047857;--chart-3:#D97706;--chart-track:#CBD5E1;"
    "--font-sans:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;"
    "--font-mono:ui-monospace,'SFMono-Regular',Menlo,Consolas,monospace;"
    "--accent:var(--brand-secondary);--accent-hover:var(--brand-secondary-hover);"
    "--accent-soft:var(--brand-secondary-soft);--accent-border:#C5D7EA;--gain:var(--brand-accent);"
    "--chart-secondary:var(--chart-track);--bg-card:var(--bg-surface);--bg-elevated:var(--bg-band);"
    "--emerald:var(--brand-accent);--emerald-dark:var(--status-success-fg);--emerald-bright:var(--brand-accent);"
    "--emerald-soft:var(--brand-accent-soft);--emerald-border:var(--brand-accent-border);"
    "--color-primary:var(--brand-secondary);--primary:var(--brand-primary);--brand:var(--brand-secondary);"
    "--surface:var(--bg-surface);--surface-card:var(--bg-surface);--surface-subtle:var(--bg-band);"
    "--surface-hover:var(--bg-subtle);--surface-raised:var(--bg-surface);--card-bg:var(--bg-surface);"
    "--text:var(--text-secondary);--link-color:var(--brand-secondary);--slate-soft:var(--bg-band);"
    "--steel:var(--brand-secondary);--gold:#92400E;--gold-bright:#B45309;"
    "--border:var(--border-soft);--border-light:var(--border-soft);--border-color:var(--border-soft);"
    "--radius-sm:4px;--radius-md:6px;--radius-lg:8px;--radius-full:9999px"
    "}"
    '[data-theme="dark"]{'
    "--brand-primary:#38BDF8;--brand-primary-hover:#7DD3FC;--brand-secondary:#38BDF8;--brand-secondary-hover:#7DD3FC;"
    "--brand-secondary-soft:rgba(56,189,248,0.12);--brand-accent:#34D399;--brand-accent-soft:rgba(52,211,153,0.12);"
    "--brand-accent-border:rgba(52,211,153,0.30);--btn-primary-bg:#38BDF8;--btn-primary-hover:#7DD3FC;--btn-primary-fg:#050C14;"
    "--bg-page:#09111A;--bg-band:#0E1924;--bg-surface:#121F2D;--bg-subtle:#182839;"
    "--bg-header:rgba(9,17,26,0.96);--hero-bg:#050C14;--text-primary:#F1F5F9;--text-secondary:#CBD5E1;"
    "--text-muted:#94A3B8;--hero-text:#F8FAFC;--hero-muted:#9FB2C6;--hero-link:#7DD3FC;"
    "--border-soft:#1E3246;--border-medium:#2E4760;--border-strong:#CBD5E1;"
    "--status-success-fg:#6EE7B7;--status-success-bg:rgba(16,185,129,0.14);--status-success-border:rgba(52,211,153,0.35);"
    "--status-warning-fg:#FCD34D;--status-warning-bg:rgba(245,158,11,0.14);--status-warning-border:rgba(251,191,36,0.35);"
    "--status-error-fg:#FCA5A5;--status-error-bg:rgba(239,68,68,0.14);--status-error-border:rgba(248,113,113,0.35);"
    "--status-info-fg:#7DD3FC;--status-info-bg:rgba(56,189,248,0.14);--status-info-border:rgba(56,189,248,0.32);"
    "--chart-1:#38BDF8;--chart-2:#34D399;--chart-3:#FBBF24;--chart-track:#263B50;"
    "--accent-border:rgba(56,189,248,0.30);--gold:#FCD34D;--gold-bright:#FBBF24"
    "}"
    "*,*::before,*::after{box-sizing:border-box}"
    "body{margin:0;padding:0;background:var(--bg-page);color:var(--text-primary);font-family:var(--font-sans);font-size:clamp(1rem,.96rem + .16vw,1.0625rem);line-height:1.65;overflow-x:hidden}"
    ".site-header{position:sticky;top:0;z-index:1000;min-height:64px;background:var(--bg-header);border-bottom:1px solid var(--border-soft)}"
    ".header-inner{max-width:1200px;margin:0 auto;padding:0 clamp(14px,2.5vw,28px);min-height:64px;display:flex;align-items:center;justify-content:space-between;gap:16px}"
    ".brand img{height:34px;width:auto;display:block}.main-nav{display:flex;align-items:center;gap:20px}.nav-dropdown-menu{display:none}.nav-toggle{display:none}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}"
    ".article-header,.calc-hero{background:var(--hero-bg);color:var(--hero-text);margin:0 calc(-50vw + 50%) 0;padding:clamp(20px,2.8vw,32px) max(clamp(14px,2.5vw,28px),calc(50vw - 600px + clamp(14px,2.5vw,28px)));border-bottom:3px solid var(--brand-secondary)}"
    "@media(max-width:960px){.main-nav{display:none}.nav-toggle{display:inline-flex}}"
    "</style>\n"
    '<link href="/style.css?v=8.0" media="print" onload="this.media=\'all\'" rel="stylesheet"/>\n'
    '<noscript><link href="/style.css?v=8.0" rel="stylesheet"/></noscript>'
)

FONT_PRELOAD = '<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>'


def compile_assets():
    css_src = open("style.src.css", encoding="utf-8").read()
    css_min = re.sub(r"/\*.*?\*/", "", css_src, flags=re.DOTALL)
    css_min = re.sub(r"\s+", " ", css_min)
    css_min = re.sub(r"\s*([{:;,}])\s*", r"\1", css_min).strip()
    with open("style.css", "w", encoding="utf-8", newline="\n") as f:
        f.write(css_min + "\n")

    js_src = open("theme.src.js", encoding="utf-8").read()
    out_lines = []
    in_block = False
    for ln in js_src.splitlines():
        st = ln.strip()
        if st.startswith("/*"):
            if "*/" not in st:
                in_block = True
            continue
        if in_block:
            if "*/" in st:
                in_block = False
            continue
        if st.startswith("//"):
            continue
        if st:
            out_lines.append(st)
    js_min = "\n".join(out_lines) + "\n"
    with open("theme.js", "w", encoding="utf-8", newline="\n") as f:
        f.write(js_min)
    print(f"Compiled v8.0 assets: style.css ({len(css_min)} B), theme.js ({len(js_min)} B)")


def verify_and_write(fname, content):
    entry = BASELINE.get(fname)
    if entry:
        for key in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
            for snip in entry.get(key, []):
                if snip not in content:
                    raise AssertionError(f"PROTECTED SNIPPET DRIFT in {fname} ({key}): {snip[:70]}")
    with open(fname, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def sync_page_head_and_version(fname):
    raw = open(fname, encoding="utf-8").read()
    head_end = raw.find("</head>")
    if head_end == -1:
        raise RuntimeError(f"Missing </head> in {fname}")
    head_part = raw[:head_end + len("</head>")]
    tail_part = raw[head_end + len("</head>"):]

    # Ensure single font preload tag exists on all 155 pages
    if "inter.woff2" not in head_part or 'rel="preload"' not in head_part:
        head_part = re.sub(
            r'(<style id="critical-css">)',
            FONT_PRELOAD + "\n\\1",
            head_part,
            count=1,
        )

    # Synchronize #critical-css + /style.css?v=8.0
    head_part, n_crit = re.subn(
        r'<style id="critical-css">.*?</style>\s*(?:<link[^>]+style\.css[^>]*>\s*)?(?:<noscript>\s*<link[^>]+style\.css[^>]*>\s*</noscript>)?',
        CRITICAL_CSS_V8,
        head_part,
        count=1,
        flags=re.DOTALL,
    )
    if n_crit != 1:
        raise RuntimeError(f"Expected 1 #critical-css block in {fname}, found {n_crit}")

    head_part = re.sub(r'/style\.css(?:\?v=[^"\']*)?', "/style.css?v=8.0", head_part)
    tail_part = re.sub(r'/theme\.js(?:\?v=[^"\']*)?', "/theme.js?v=8.0", tail_part)

    verify_and_write(fname, head_part + tail_part)


def main():
    compile_assets()
    all_pages = sorted(set(glob.glob("*.html")) | {p.replace("\\", "/") for p in glob.glob("guides/*.html")})
    for fn in all_pages:
        sync_page_head_and_version(fn)
    print(f"Synchronized v8.0 design foundation across {len(all_pages)} HTML pages.")


if __name__ == "__main__":
    main()
