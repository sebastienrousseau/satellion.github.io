# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
"""The 404 page is published as the root 404.html, noindexed and unlisted.

publish_404.py runs over the built site in `make core`.
Run: python3 -m unittest discover -s scripts
"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import publish_404

ROBOTS = '<meta name="robots" content="max-snippet:-1, max-image-preview:large">'
SITEMAP = (
    '<?xml version="1.0"?>\n<urlset>\n<url>\n  <loc>https://satellion.com/</loc>\n</url>\n'
    "<url>\n  <loc>https://satellion.com/404/</loc>\n</url></urlset>\n"
)
RSS = (
    "<rss><channel>\n    <item>\n      <link>https://satellion.com/404/</link>\n    </item>\n"
    "    <item>\n      <link>https://satellion.com/passmcp/</link>\n    </item>\n</channel></rss>\n"
)
ATOM = '<feed>\n  <entry>\n    <link href="https://satellion.com/404/"/>\n  </entry>\n</feed>\n'
FEED = {"items": [{"url": "https://satellion.com/404/"}, {"url": "https://satellion.com/graph/v1/"}]}


def build(site):
    """A built tree as SSG leaves it: the page at 404/ and listed everywhere."""
    (site / "404").mkdir(parents=True)
    (site / "404" / "index.html").write_text(f"<head>{ROBOTS}</head><h1>Not here</h1>")
    (site / "404" / "sitemap.xml").write_text(SITEMAP)
    (site / "passmcp").mkdir()
    (site / "sitemap.xml").write_text(SITEMAP)
    (site / "passmcp" / "sitemap.xml").write_text(
        SITEMAP.replace("satellion.com/404/", "satellion.com/passmcp//404/index.html")
    )
    (site / "news-sitemap.xml").write_text(SITEMAP)
    (site / "rss.xml").write_text(RSS)
    (site / "atom.xml").write_text(ATOM)
    (site / "feed.json").write_text(json.dumps(FEED))


def run(site):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        publish_404.main(["publish_404.py", str(site)])
    return out.getvalue()


def snapshot(site):
    return {p.relative_to(site).as_posix(): p.read_bytes() for p in sorted(site.rglob("*")) if p.is_file()}


class Publish(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.site = Path(self.tmp.name)
        build(self.site)

    def tearDown(self):
        self.tmp.cleanup()

    def test_page_moves_to_the_root_and_is_noindexed(self):
        self.assertIn("moved to", run(self.site))
        self.assertFalse((self.site / "404").exists())
        page = (self.site / "404.html").read_text()
        self.assertIn('<meta name="robots" content="noindex, follow">', page)
        self.assertNotIn("max-snippet", page)

    def test_every_sitemap_and_feed_drops_the_page(self):
        run(self.site)
        for name in ("sitemap.xml", "passmcp/sitemap.xml", "news-sitemap.xml", "rss.xml", "atom.xml", "feed.json"):
            text = (self.site / name).read_text()
            self.assertNotIn("/404/", text, name)
        self.assertIn("https://satellion.com/</loc>", (self.site / "sitemap.xml").read_text())
        self.assertIn("/passmcp/</link>", (self.site / "rss.xml").read_text())
        self.assertEqual(json.loads((self.site / "feed.json").read_text()), {"items": [FEED["items"][1]]})

    def test_a_second_run_changes_nothing(self):
        run(self.site)
        before = snapshot(self.site)
        self.assertIn("already at", run(self.site))
        self.assertIn("0 sitemaps", run(self.site))
        self.assertEqual(snapshot(self.site), before)

    def test_a_tree_without_the_page_fails(self):
        with tempfile.TemporaryDirectory() as empty, self.assertRaises(SystemExit) as raised:
            run(Path(empty))
        self.assertIn("neither", str(raised.exception))

    def test_a_page_without_one_robots_meta_fails(self):
        with self.assertRaises(ValueError):
            publish_404.noindex("<head></head>")
        with self.assertRaises(ValueError):
            publish_404.noindex(ROBOTS * 2)

    def test_usage(self):
        with self.assertRaises(SystemExit):
            publish_404.main(["publish_404.py"])


class IsNotFound(unittest.TestCase):
    def test_matches_only_the_404_page(self):
        self.assertTrue(publish_404.is_not_found("https://satellion.com/404/"))
        self.assertTrue(publish_404.is_not_found("/404"))
        self.assertFalse(publish_404.is_not_found("https://satellion.com/x404/"))
        self.assertFalse(publish_404.is_not_found("https://satellion.com/"))


if __name__ == "__main__":
    unittest.main()
