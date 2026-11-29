"""Refresh selected existing search records from rendered HTML article bodies.

Usage: python3 tools/rebuild_article_search_text.py article-id [article-id ...]

The catalog, record order, IDs and all untouched search text remain unchanged.
This is an editorial indexing helper, not a compiler for original EDF data.
"""

import json
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent


class ArticleBody(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.parts = []
        self.seen = False

    def handle_starttag(self, tag, attrs):
        if tag == "div":
            if self.depth:
                self.depth += 1
            elif dict(attrs).get("id") == "articleBody":
                self.depth = 1
                self.seen = True
        if self.depth and tag in {"h2", "h3", "h4", "p", "li", "td", "th", "tr", "br"}:
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag == "div" and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if self.depth:
            self.parts.append(data)


def main(ids):
    catalog = {entry["id"]: entry for entry in json.loads((ROOT / "data/catalog.json").read_text("utf-8"))}
    index_path = ROOT / "data/search-index.json"
    records = json.loads(index_path.read_text("utf-8"))
    search = {entry["id"]: entry for entry in records}
    for article_id in ids:
        if article_id not in catalog or article_id not in search:
            raise ValueError(f"Unknown catalog/search article ID: {article_id}")
        path = (ROOT / unquote(catalog[article_id]["path"])).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f"Missing or unsafe article path: {path}")
        parser = ArticleBody()
        parser.feed(path.read_text("utf-8"))
        if not parser.seen or parser.depth:
            raise ValueError(f"No complete articleBody: {article_id}")
        text = catalog[article_id]["title"] + " " + "".join(parser.parts)
        search[article_id]["text"] = re.sub(r"\s+", " ", text).strip().lower()
        print(f"Updated {article_id}: {len(search[article_id]['text'])} characters")
    index_path.write_text(json.dumps(records, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: rebuild_article_search_text.py article-id [article-id ...]")
    main(sys.argv[1:])
