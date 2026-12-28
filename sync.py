#!/usr/bin/env python3
"""Rebuild the root page from the studio site in ../aksoftgames, so both addresses show the same page."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
page = (HERE.parent / "aksoftgames" / "index.html").read_text(encoding="utf-8")

# Relative addresses (assets, browser builds, tester pages) keep pointing into /aksoftgames/. Anchors stay as they are.
page = re.sub(r'\b(src|href|poster)="(?!https?:|mailto:|#|/|data:)', r'\1="/aksoftgames/', page)

charset = '<meta charset="UTF-8">'
assert charset in page
page = page.replace(charset, charset + '\n  <meta name="google-adsense-account" content="ca-pub-2994580239985486">', 1)

(HERE / "index.html").write_text(page, encoding="utf-8")
print("index.html rebuilt")
