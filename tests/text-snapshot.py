import glob
import os
import re
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "tests", "text-baseline")
os.makedirs(OUT_DIR, exist_ok=True)


class VisibleTextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip_depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip_depth += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.skip_depth > 0:
            self.skip_depth -= 1
        elif tag in ("p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "tr", "div", "section", "article"):
            self.parts.append("\n")

    def handle_data(self, data):
        if self.skip_depth == 0:
            text = data.strip()
            if text:
                self.parts.append(text + " ")


def extract_text(html_content: str) -> str:
    parser = VisibleTextExtractor()
    parser.feed(html_content)
    raw = "".join(parser.parts)
    lines = [re.sub(r"\s+", " ", line).strip() for line in raw.splitlines()]
    return "\n".join(line for line in lines if line)


def main():
    html_files = sorted(glob.glob(os.path.join(ROOT, "*.html")))
    for path in html_files:
        name = os.path.basename(path)
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = extract_text(f.read())
        out_path = os.path.join(OUT_DIR, name.replace(".html", ".txt"))
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"Saved text snapshots for {len(html_files)} pages to {OUT_DIR}")


if __name__ == "__main__":
    main()
