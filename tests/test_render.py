import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class RenderTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        source = Path(__file__).resolve().parents[1] / "blog-source"
        self.source = shutil.copytree(source, self.root / "blog-source")

    def test_preview_and_publish(self):
        www = self.root / "www"
        preview = self.root / "preview"
        www.mkdir()
        marker = www / "old.html"
        marker.write_text("previous build")

        subprocess.run([self.source / "render-test.sh"], cwd=self.root, check=True, timeout=15)
        self.assertEqual(marker.read_text(), "previous build")
        article = "qip-2016-conference.html"
        local = (preview / article).read_text()
        self.assertIn('src="./images/qip2016.jpg"', local)
        for page in preview.rglob("*.html"):
            html = page.read_text()
            self.assertNotIn('id="disqus_thread"', html, page)
            self.assertNotIn(".disqus.com/embed.js", html, page)

        subprocess.run(["./render-publish.sh"], cwd=self.source, check=True, timeout=15)
        self.assertFalse(marker.exists())
        self.assertEqual((preview / article).read_text(), local)
        published = (www / article).read_text()
        self.assertIn('src="https://bqp.io/images/qip2016.jpg"', published)
        self.assertIn("dsq.src = '//bqpio.disqus.com/embed.js';", published)
        self.assertIn("var disqus_identifier = 'qip-2016-conference.html';", published)
        self.assertIn("var disqus_url = 'https://bqp.io/qip-2016-conference.html';", published)

        for site, base in ((preview, "."), (www, "https://bqp.io")):
            self.assertEqual(
                (site / "theme/theme.js").read_bytes(),
                (self.source / "themes/taylor/static/theme.js").read_bytes(),
            )
            index = (site / "index.html").read_text()
            self.assertIn('<h1 class="masthead">BQP</h1>', index)
            self.assertIn('<p class="byline">Taylor Hornby</p>', index)
            self.assertIn(f'<a href="{base}/seven.html">Seven</a>', index)
            for listing in (index, (site / "archives.html").read_text()):
                self.assertEqual(listing.count("<h2>2017</h2>"), 1)
                self.assertLess(listing.index("<h2>2021</h2>"), listing.index("<h2>2017</h2>"))
                year = listing.split("<h2>2017</h2>")[1].split("</section>")[0]
                self.assertLess(
                    year.index('<time datetime="2017-03-09">Mar 09</time>'),
                    year.index('<time datetime="2017-01-13">Jan 13</time>'),
                )
            philosophy = (site / "category/philosophy.html").read_text()
            self.assertIn('<time datetime="2021-06-04">Jun 04</time>', philosophy)
            self.assertNotIn("qip-2016-conference.html", philosophy)
            self.assertNotIn('class="masthead"', philosophy)
            seven = (site / "seven.html").read_text()
            header = seven.split("</header>")[0]
            self.assertIn(f'<a class="back-link" href="{base}">', header)
            self.assertIn('<time datetime="2021-06-04">June 4, 2021</time>', header)
            self.assertIn(f'<a href="{base}/author/taylor-hornby.html">Taylor Hornby</a>', header)
            self.assertIn(f'<a href="{base}/category/philosophy.html">Philosophy</a>', header)
            self.assertLess(header.index('class="article-title"'), header.index("<time "))
            self.assertLess(header.index("<time "), header.index('class="article-image"'))
            self.assertIn("<center>\n***\n</center>", seven)
            for symbol in ("alpha", "beta", "0", "1", "2"):
                image = f"images/seven/Seven-TM{symbol}.png"
                self.assertIn(f'src="{base}/{image}"', seven)
                self.assertTrue((site / image).is_file())
            self.assertFalse((site / "drafts/music-production-what-i-wish-i-knew-sooner.html").exists())
            for page in site.rglob("*.html"):
                html = page.read_text()
                self.assertNotIn("//defuse.ca/piwik/", html, page)
                self.assertIn('<meta name="viewport" content="width=device-width, initial-scale=1" />', html, page)
                self.assertIn('<body id="top">', html, page)
                self.assertEqual(html.count("<footer>"), 1, page)
                footer = html.split("<footer>")[1].split("</footer>")[0]
                self.assertIn('href="#top"', footer, page)
                home = ".." if site == preview and page.parent != site else base
                self.assertIn(f'<a href="{home}">All articles</a>', footer, page)
                script = f'<script src="{home}/theme/theme.js"></script>'
                self.assertLess(html.index(script), html.index('<link rel="stylesheet"'), page)
                self.assertLess(footer.index('href="#top"'), footer.index('class="theme-picker"'), page)
                self.assertIn('role="radiogroup" aria-label="Color theme" hidden', footer, page)
                for mode, label in (("light", "Day mode"), ("dark", "Night mode"), ("system", "Use system theme")):
                    radio = f'type="radio" name="theme" value="{mode}" aria-label="{label}"'
                    self.assertEqual(footer.count(radio), 1, page)
                for category in (site / "category").glob("*.html"):
                    self.assertIn(f'href="{home}/category/{category.name}"', footer, page)
            draft = (site / "drafts/markdown-render-test.html").read_text()
            self.assertIn("<span>Never Published</span>", draft)
            self.assertNotIn("category/never-published.html", draft)
            for draft in ("markdown-render-test", "physics-perspective-on-loneliness"):
                self.assertNotIn("disqus_thread", (site / "drafts" / f"{draft}.html").read_text())
            for prefix in ("index", "author/taylor-hornby"):
                self.assertTrue((site / f"{prefix}.html").is_file())
                for number in (2, 3, 4):
                    self.assertFalse((site / f"{prefix}{number}.html").exists())

    def test_pelican_failure_reaches_the_caller(self):
        pelican = self.root / "pelican"
        pelican.write_text("#!/bin/bash\nset -euo pipefail\nexit 42\n")
        pelican.chmod(0o700)
        env = dict(os.environ, PATH=f"{self.root}:{os.environ['PATH']}")
        for script in ("render-test.sh", "render-publish.sh"):
            with self.subTest(script=script):
                result = subprocess.run([self.source / script], cwd=self.root, env=env, timeout=5)
                self.assertEqual(result.returncode, 42)
