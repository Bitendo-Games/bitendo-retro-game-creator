"""Smoke tests for a single Creator installation. Run with Python 3.10+ and Pillow."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

from PIL import Image

SKILL = Path(__file__).resolve().parents[1] / "skills/bitendo-retro-game-creator"


class PublishTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for name, color in (("cover", "purple"), ("english", "orange"), ("icon", "gold")):
            Image.new("RGB", (32, 32), color).save(self.root / (name + ".png"))

    def tool(self, name, *args, valid=True):
        result = subprocess.run(
            [sys.executable, str(SKILL / "scripts" / (name + ".py")), *args],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, valid, result.stderr)

    def test_remix_roundtrip_and_localized_pages(self):
        remix = self.root / "remix"
        remix.mkdir()
        manifest = dict(protocol="bitendo.model/1", entry="model.js", id="sample",
                        author="Example", motions=["idle"], rootMotion=False)
        (remix / "manifest.json").write_text(json.dumps(manifest))
        (remix / "model.js").write_text("window.Sample = {create(){return {draw(){}}}}")
        (remix / "example.html").write_text('<script src="model.js"></script>')
        (remix / "README.md").write_text("Call Sample.create().")
        (self.root / "viewer.html").write_text(
            "<body><script>/*MODEL*/</script><!--REMIX--></body>"
        )
        self.tool("model_remix", "pack", ".")
        model_zip = "sample-remix.zip"
        for src in ("index.html", model_zip):
            target = src + ".files"
            self.tool("model_remix", "extract", src, target)
            for original in remix.iterdir():
                self.assertEqual(original.read_bytes(), (self.root / target / original.name).read_bytes())
            self.tool("model_remix", "extract", src, target, valid=False)

        records = {
            lang: dict(title="Sample", action="View", description="Demo", cover=cover,
                       remixPackage=model_zip, embedShowcase=True)
            for lang, cover in [("zh-CN", "cover.png"), ("en", "english.png")]
        }
        (self.root / "locales.json").write_text(json.dumps(records))
        self.tool("localize", ".", "build")
        for lang in records:
            out = self.root / "build" / lang
            html = (out / "showcase.html").read_text(encoding="utf8")
            self.assertIn('href="model-remix.zip"', html)
            self.assertIn('href="bitendo-work.zip"', html)
            self.assertEqual((out / "model-remix.zip").read_bytes(),
                             (self.root / model_zip).read_bytes())
            with ZipFile(out / "bitendo-work.zip") as archive:
                self.assertEqual(set(archive.namelist()), {"index.html", "manifest.json", "cover.png"})
                self.assertEqual(json.loads(archive.read("manifest.json"))["category"], "other")
                self.assertEqual(archive.read("index.html"), (out / "index.html").read_bytes())
            self.tool("model_remix", "extract", out / "index.html", out / "extracted")
            uploaded = out / "bitendo-upload.html"
            self.tool("model_remix", "extract", uploaded, out / "upload-extracted")
            self.assertEqual(self.card(uploaded)["category"], "other")

    def card(self, path):
        marker = '<script type="application/json" id="bitendo-showcase">'
        text = path.read_text(encoding="utf8")
        self.assertEqual(text.count(marker), 1)
        return json.loads(text.split(marker)[1].split("</script>")[0])

    def test_upload_html(self):
        title = "Hello </script>!"
        original = "<body><canvas></canvas></body>"
        (self.root / "index.html").write_text(original)
        (self.root / "manifest.json").write_text(json.dumps(dict(title=title, description="Demo", category="games")))
        self.tool("pack", ".", "upload.html")
        card = self.card(self.root / "upload.html")
        self.assertEqual(card["title"], title)
        self.assertTrue(card["cover"].startswith("data:image/png;base64,"))
        self.assertEqual((self.root / "index.html").read_text(), original)
        (self.root / "cover.png").unlink()
        self.tool("pack", ".", "missing.html", valid=False)

    def test_bitboy(self):
        (self.root / "index.html").write_text("<body><canvas></canvas></body>")
        page = dict(title="Jump", description="Demo", action="Play",
                    bitboy=dict(keys={"a":"Space"}, controls={"A":"Jump"}))
        (self.root / "page.json").write_text(json.dumps(page))
        self.tool("build_page", ".")
        self.assertTrue((self.root / "bitboy.html").is_file())
        self.assertIn("bitboy:key", (self.root / "index.html").read_text(encoding="utf8"))

    def test_xiaohongshu(self):
        dist = self.root / "dist"
        dist.mkdir()
        (dist / "index.html").write_text(
            '<meta name="viewport" content="width=device-width"><script src="./game.js"></script>'
        )
        (dist / "game.js").write_text('document.title="Game"')
        Image.new("RGB", (90, 120), "orange").save(self.root / "poster.png")
        self.tool("xhs_pack", "dist", "mini.zip", "--icon", "icon.png", "--cover", "poster.png")
        with ZipFile(self.root / "mini.zip") as archive:
            self.assertEqual(set(archive.namelist()), {"game.js", "index.html"})
        self.tool("xhs_pack", "dist", "bad.zip", "--cover", "icon.png", valid=False)
        (dist / "game.js").write_text("localStorage.clear()")
        self.tool("xhs_pack", "dist", "bad.zip", valid=False)
        self.assertFalse((self.root / "bad.zip").exists())


if __name__ == "__main__":
    unittest.main()
