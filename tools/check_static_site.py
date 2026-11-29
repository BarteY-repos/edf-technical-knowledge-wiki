"""Validate the static wiki's internal anchors and generated search catalogs.

Usage: python3 tools/check_static_site.py
No external dependencies or original game binaries required.
"""

import json
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicates = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            if a["id"] in self.ids:
                self.duplicates.append(a["id"])
            self.ids.add(a["id"])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])


def main():
    pages = {}
    for path in ROOT.rglob("*.html"):
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        pages[path.resolve()] = page
    errors = []
    links = fragment_links = 0
    for path, page in pages.items():
        errors.extend(f"duplicate ID: {path.relative_to(ROOT)}#{name}" for name in page.duplicates)
        for href in page.links:
            url = urlsplit(href)
            if url.scheme or url.netloc or href.startswith("//"):
                continue
            links += 1
            target = ((path.parent / unquote(url.path)).resolve() if url.path else path)
            if not target.is_relative_to(ROOT):
                errors.append(f"out-of-tree link: {path.relative_to(ROOT)} → {href}")
            elif not target.is_file():
                errors.append(f"broken link: {path.relative_to(ROOT)} → {href}")
            elif url.fragment:
                fragment_links += 1
                if target in pages and unquote(url.fragment) not in pages[target].ids:
                    errors.append(f"broken fragment: {path.relative_to(ROOT)} → {href}")

    catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
    search = json.loads((ROOT / "data/search-index.json").read_text(encoding="utf-8"))
    catalog_ids = [item["id"] for item in catalog]
    search_ids = [item["id"] for item in search]
    if catalog_ids != search_ids or len(search_ids) != len(set(search_ids)):
        errors.append("catalog/search ID set, order or uniqueness mismatch")
    rc6 = next((entry["text"] for entry in search if entry["id"] == "materials-&-shaders-reconciliation-edf6-shader-pipeline"), "")
    if not all(term in rc6 for term in ("rc6", "57", "26", "0x1130da6", "0x1131233")):
        errors.append("RC6 source and execution terms missing from search index")
    rc7 = next((entry["text"] for entry in search if entry["id"] == "edf41-edf5-edf6-native-low-high-nav-and-source-clearance"), "")
    if not all(term in rc7 for term in ("rc7", "hornetcave", "21 face-level components", "8,286/8,294", "npobjectcreateposcollector", "0x1b0b74")):
        errors.append("RC7 original NAV, native CPU placement and evidence caveats missing from search index")
    print(f"HTML={len(pages)}, catalog={len(catalog)}, search={len(search)}")
    print(f"Local links={links}, fragment links={fragment_links}, errors={len(errors)}")
    for issue in errors[:25]:
        print("ERROR:", issue)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
