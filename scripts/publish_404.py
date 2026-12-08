# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
"""Publish the 404 page as the root 404.html, and only there.

usage: publish_404.py <built site directory>

SSG renders content/404.md to 404/index.html, a page that would answer
/404/ with a 200 and sit in the sitemap and feeds like any other. The
site's host (Cloudflare Workers static assets, not_found_handling
"404-page") serves the root 404.html with a 404 status for every missing
path, so this moves the page there, marks it noindex, follow in place of
SSG's default robots meta, and drops its entry from every sitemap and
feed SSG wrote. Running it twice leaves the tree as one run left it.
"""

import json
import re
import shutil
import sys
from pathlib import Path

PAGE = "404"
NOINDEX = '<meta name="robots" content="noindex, follow">'
ROBOTS = re.compile(r'<meta name="robots" content="[^"]*"\s*/?>')
# The sitemaps' <url>, RSS's <item> and Atom's <entry>, each one block.
BLOCK = re.compile(r"\s*<(url|item|entry)>.*?</\1>", re.DOTALL)
LISTINGS = ("sitemap.xml", "news-sitemap.xml", "rss.xml", "atom.xml")
# The page's URL in a block, as /404/ or, in the sitemaps SSG copies into
# page directories, /404/index.html.
LISTED = re.compile(rf"/{PAGE}/(index\.html)?[<\"]")


def is_not_found(url):
    """Whether url (absolute or a path) names the 404 page."""
    return url.rstrip("/").endswith("/" + PAGE)


def noindex(html):
    """html with its one robots meta replaced by noindex, follow."""
    html, count = ROBOTS.subn(NOINDEX, html)
    if count != 1:
        raise ValueError(f"expected one robots meta, found {count}")
    return html


def move_page(site):
    """Move 404/index.html to 404.html, noindexed; False when there is none."""
    source = site / PAGE / "index.html"
    if not source.is_file():
        return False
    (site / f"{PAGE}.html").write_text(noindex(source.read_text(encoding="utf-8")), encoding="utf-8")
    shutil.rmtree(site / PAGE)
    return True


def drop_blocks(xml):
    """xml without the sitemap, RSS or Atom entries for the 404 page."""
    return BLOCK.sub(lambda m: "" if LISTED.search(m.group(0)) else m.group(0), xml)


def prune_listings(site):
    """Drop the 404 page from every sitemap and feed in site; files changed."""
    changed = 0
    for path in sorted(p for name in LISTINGS for p in site.rglob(name)):
        text = path.read_text(encoding="utf-8")
        pruned = drop_blocks(text)
        if pruned != text:
            path.write_text(pruned, encoding="utf-8")
            changed += 1
    feed = site / "feed.json"
    if feed.is_file():
        data = json.loads(feed.read_text(encoding="utf-8"))
        items = [i for i in data.get("items", []) if not is_not_found(i.get("url", ""))]
        if len(items) != len(data.get("items", [])):
            data["items"] = items
            feed.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            changed += 1
    return changed


def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    site = Path(argv[1])
    moved = move_page(site)
    if not (site / f"{PAGE}.html").is_file():
        sys.exit(f"publish_404: {site} has neither {PAGE}/index.html nor {PAGE}.html")
    changed = prune_listings(site)
    state = "moved to" if moved else "already at"
    print(f"publish_404: the 404 page is {state} {site}/{PAGE}.html; {changed} sitemaps and feeds pruned")


if __name__ == "__main__":
    main(sys.argv)
