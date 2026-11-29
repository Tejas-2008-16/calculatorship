#!/usr/bin/env python3
"""
Reversible Advertising Mode Manager for Calculatorship.

Modes:
  --mode client   : Enables AdMaven <meta> + client service worker (/sw.js); keeps AdSense disabled.
  --mode adsense  : Disables AdMaven <meta> + client service worker (preserving source files);
                    restores original Google AdSense <script> tags verbatim from backup manifest.
  --mode off      : Disables both client integrations and Google AdSense without deleting files.
"""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "advertising-backup" / "original-adsense" / "manifest.json"
CONFIG_PATH = ROOT / "advertising" / "config.js"

ADMAVEN_META_TAG = "<meta name='admaven-placement' content='Bpja9qjn5'>"
ADMAVEN_DISABLED_TAG = f"<!-- [ADMAVEN-DISABLED] {ADMAVEN_META_TAG} -->"

ADSENSE_DISABLED_RE = re.compile(
    r"<!-- \[ADSENSE-DISABLED-MODE-B\] (<script\b[^>]*pagead2\.googlesyndication\.com[^>]*>.*?</script>) -->",
    re.I | re.S,
)
ADMAVEN_ACTIVE_RE = re.compile(
    r"<meta\b[^>]*name\s*=\s*['\"]admaven-placement['\"][^>]*>",
    re.I,
)
ADMAVEN_DISABLED_RE = re.compile(
    r"<!-- \[ADMAVEN-DISABLED\] (<meta\b[^>]*admaven-placement[^>]*>) -->",
    re.I,
)

AD_SCRIPTS_ACTIVE_RE = re.compile(
    r"([ \t]*)<!-- Controlled Advertising Integration[^\n]*-->\r?\n[ \t]*<script defer src=\"advertising/config\.js\"></script>\r?\n[ \t]*<script defer src=\"advertising/register\.js\"></script>",
    re.I,
)
AD_SCRIPTS_DISABLED_RE = re.compile(
    r"([ \t]*)<!-- Third-party advertising integration: commented out -->\r?\n[ \t]*<!-- <script defer src=\"advertising/config\.js\"></script> -->\r?\n[ \t]*<!-- <script defer src=\"advertising/register\.js\"></script> -->",
    re.I,
)


def set_adv_scripts(text: str, enable: bool) -> str:
    nl = "\r\n" if "\r\n" in text else "\n"
    if enable:
        m = AD_SCRIPTS_DISABLED_RE.search(text)
        if m:
            indent = m.group(1)
            active_str = (
                f"{indent}<!-- Controlled Advertising Integration (Disabled by Default) -->{nl}"
                f"{indent}<script defer src=\"advertising/config.js\"></script>{nl}"
                f"{indent}<script defer src=\"advertising/register.js\"></script>"
            )
            return text[: m.start()] + active_str + text[m.end() :]
        return text
    else:
        m = AD_SCRIPTS_ACTIVE_RE.search(text)
        if m:
            indent = m.group(1)
            disabled_str = (
                f"{indent}<!-- Third-party advertising integration: commented out -->{nl}"
                f"{indent}<!-- <script defer src=\"advertising/config.js\"></script> -->{nl}"
                f"{indent}<!-- <script defer src=\"advertising/register.js\"></script> -->"
            )
            return text[: m.start()] + disabled_str + text[m.end() :]
        return text


def update_config(admaven: bool, client_sw: bool, adsense: bool) -> None:
    content = CONFIG_PATH.read_text(encoding="utf-8")
    content = re.sub(
        r"(admavenMetaEnabled:\s*)(true|false)",
        rf"\g<1>{str(admaven).lower()}",
        content,
    )
    content = re.sub(
        r"(clientServiceWorkerEnabled:\s*)(true|false)",
        rf"\g<1>{str(client_sw).lower()}",
        content,
    )
    content = re.sub(
        r"(originalAdsenseEnabled:\s*)(true|false)",
        rf"\g<1>{str(adsense).lower()}",
        content,
    )
    CONFIG_PATH.write_text(content, encoding="utf-8", newline="\n")


def set_admaven_meta(text: str, enable: bool) -> str:
    if enable:
        if ADMAVEN_DISABLED_RE.search(text):
            return ADMAVEN_DISABLED_RE.sub(ADMAVEN_META_TAG, text, count=1)
        if ADMAVEN_ACTIVE_RE.search(text):
            return text
        head_match = re.search(r"(<head>\r?\n)([ \t]*)", text, re.I)
        if not head_match:
            raise RuntimeError("Missing <head> tag")
        newline = "\r\n" if "\r\n" in text else "\n"
        indent = head_match.group(2)
        insert_str = f"{head_match.group(1)}{indent}{ADMAVEN_META_TAG}{newline}{indent}"
        return text[: head_match.start()] + insert_str + text[head_match.end() :]
    else:
        if ADMAVEN_DISABLED_RE.search(text):
            return text
        if ADMAVEN_ACTIVE_RE.search(text):
            return ADMAVEN_ACTIVE_RE.sub(ADMAVEN_DISABLED_TAG, text, count=1)
        return text


def set_adsense_script(text: str, expected_script: str, enable: bool, filename: str) -> str:
    if enable:
        m = ADSENSE_DISABLED_RE.search(text)
        if m:
            if m.group(1) != expected_script:
                raise RuntimeError(f"Backed-up AdSense snippet mismatch in {filename}")
            return text[: m.start()] + expected_script + text[m.end() :]
        if expected_script in text:
            return text
        raise RuntimeError(f"Could not locate AdSense script or backup marker in {filename}")
    else:
        if ADSENSE_DISABLED_RE.search(text):
            return text
        if expected_script in text:
            return text.replace(expected_script, f"<!-- [ADSENSE-DISABLED-MODE-B] {expected_script} -->", 1)
        raise RuntimeError(f"Could not locate active AdSense script to disable in {filename}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Switch Calculatorship advertising modes safely.")
    parser.add_argument("--mode", choices=["client", "adsense", "off"], required=True)
    args = parser.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    if args.mode == "client":
        admaven, client_sw, adsense = True, True, False
    elif args.mode == "adsense":
        admaven, client_sw, adsense = False, False, True
    else:
        admaven, client_sw, adsense = False, False, False

    update_config(admaven, client_sw, adsense)

    updated_files = 0
    for entry in manifest["files"]:
        fpath = ROOT / entry["file"]
        raw = fpath.read_bytes().decode("utf-8")
        expected_script = entry["script_tag"]["exact_html"]

        new_text = set_adsense_script(raw, expected_script, enable=adsense, filename=entry["file"])
        new_text = set_admaven_meta(new_text, enable=admaven)
        new_text = set_adv_scripts(new_text, enable=client_sw)

        if new_text != raw:
            fpath.write_bytes(new_text.encode("utf-8"))
            updated_files += 1

    print(
        f"Mode '{args.mode}' applied cleanly "
        f"(admavenMetaEnabled={admaven}, clientServiceWorkerEnabled={client_sw}, originalAdsenseEnabled={adsense}). "
        f"Updated {updated_files} / {len(manifest['files'])} HTML files."
    )


if __name__ == "__main__":
    main()

