#!/usr/bin/env python3
"""Check a built OTBoK site (Jekyll's output folder) for problems.

Reports links and pictures that point at files that do not exist, leftover pmwiki
markup, and Markdown that did not turn into HTML.

Usage:  .venv/bin/python tools/check_site.py <built-site-folder>
"""

import re
import sys
import urllib.parse
from collections import defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

LEFTOVERS = [
    (re.compile(r"\(:\w+"), "pmwiki directive (:...:)"),
    (re.compile(r"%(navy|red|green|comment|center|lframe|rframe|cframe)%"), "pmwiki style %...%"),
    (re.compile(r"\[\[[^\]]+\]\]"), "pmwiki link [[...]]"),
    (re.compile(r"'''"), "pmwiki bold '''"),
    (re.compile(r"RAWHTMLBLOCK\d+"), "converter placeholder"),
    (re.compile(r"</?(div|figure|aside|span|table|p)\b[^>]*>"), "HTML shown as text"),
    (re.compile(r"(?<![\w*])\*\*\w[^*\n]*\*\*(?![\w*])"), "Markdown bold not converted"),
    (re.compile(r"\]\((\.\./|https?://)[^)]*\)"), "Markdown link not converted"),
]


def target_exists(site, page_file, href):
    u = urllib.parse.urlparse(href)
    if u.scheme or u.netloc or href.startswith(("mailto:", "#", "javascript:")):
        return True
    path = urllib.parse.unquote(u.path)
    if not path:
        return True
    base = page_file.parent
    resolved = (site / path.lstrip("/")) if path.startswith("/") else (base / path)
    resolved = resolved.resolve()
    if resolved.is_dir():
        resolved = resolved / "index.html"
    return resolved.exists()


def main():
    site = Path(sys.argv[1]).resolve()
    problems = defaultdict(list)
    pages = sorted(p for p in site.rglob("*.html") if "assets" not in p.parts)
    for page in pages:
        rel = page.relative_to(site).as_posix()
        doc = BeautifulSoup(page.read_text(errors="replace"), "html.parser")
        body = doc.find(class_="page-body") or doc
        for a in body.find_all("a", href=True):
            if not target_exists(site, page, a["href"]):
                problems[rel].append(f"broken link: {a['href']}  (\"{a.get_text(' ', strip=True)[:50]}\")")
        for img in body.find_all("img", src=True):
            if not target_exists(site, page, img["src"]):
                problems[rel].append(f"missing picture: {img['src']}")
        text = body.get_text(" ")
        for rx, label in LEFTOVERS:
            for m in rx.finditer(text):
                problems[rel].append(f"{label}: {m.group(0)[:60]!r}")
    total = sum(len(v) for v in problems.values())
    for rel in sorted(problems):
        print(f"\n{rel}")
        for p in sorted(set(problems[rel])):
            print(f"  - {p}")
    print(f"\nChecked {len(pages)} pages: {total} problems on {len(problems)} pages.")


if __name__ == "__main__":
    main()
