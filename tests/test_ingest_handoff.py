import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import pymupdf

from scripts import extract_figures, fetch_article


class IngestTest(unittest.TestCase):
    def test_captionless_pdf(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(extract_figures, "REPO", Path(tmp)):
            folder = Path(tmp) / "raw/papers"
            folder.mkdir(parents=True)
            for stem, text, status in [("empty", "", 1), ("article", "First, read the input.", 0)]:
                with pymupdf.open() as doc:
                    page = doc.new_page()
                    if text:
                        page.insert_text((72, 72), text)
                    doc.save(folder / f"{stem}.pdf")
                out = io.StringIO()
                with patch("sys.argv", ["extract_figures.py", stem]), redirect_stdout(out):
                    self.assertEqual(extract_figures.main(), status)
                self.assertEqual("해설 도식" in out.getvalue(), bool(text))
                self.assertFalse((folder / f"{stem}-figures").exists())

    def test_article_without_images(self):
        result = fetch_article.Extracted("jina", "Test", "Article content. " * 150)
        with tempfile.TemporaryDirectory() as tmp, patch.object(fetch_article, "REPO", Path(tmp)):
            folder = Path(tmp) / "raw/articles"
            folder.mkdir(parents=True)
            for stem, flags in [("empty", ["--shot", "none"]), ("skip", ["--no-images", "--crop"])]:
                argv = ["fetch_article.py", "https://example.org", "--stem", stem, *flags]
                out = io.StringIO()
                shots = {"full": [], "crops": []}
                with (
                    patch.object(fetch_article, "ARTICLES", folder),
                    patch("sys.argv", argv),
                    patch.object(fetch_article, "run_ladder", return_value=(result, shots)) as ladder,
                    redirect_stdout(out),
                ):
                    self.assertEqual(fetch_article.main(), 0)
                    self.assertEqual(ladder.call_args.args[4:6], (False, False))
                    self.assertEqual(fetch_article.main(), 1)
                    ladder.assert_called_once()
                self.assertIn("해설 도식", out.getvalue())
                self.assertNotIn("## 8.", out.getvalue())
                self.assertTrue((folder / f"{stem}.md").exists())
                self.assertFalse((folder / f"{stem}-figures").exists())
