"""Exercise the standalone CLI with fictional local review files."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
from runpy import run_path
import tempfile
import unittest

main = run_path(str(Path(__file__).resolve().parents[1] / "scripts" / "summarize_feedback.py"))["main"]


DELIVERY = dict(version="0.5", kind="delivery", style="W1", usability="ready", satisfied=True)
GALLERY = dict(version="0.5", kind="gallery", ratings=[
    dict(id="pitch_deck/apple_titanium", rating="会直接用"),
    dict(id="annual_review/apple_titanium", rating="小改后用"),
    dict(id="portfolio/nordic_glacier", rating="需重做"),
])


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def review(self, name, data):
        file = self.root / (name + ".json")
        file.write_text(json.dumps(data), encoding="utf-8")
        return file

    def run_cli(self, *args):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = main(list(map(str, args)))
        return status, out.getvalue(), err.getvalue()

    def test_count_explicit_satisfaction_and_keep_gallery_separate(self):
        files = [self.review("a", DELIVERY),
                 self.review("b", dict(DELIVERY, usability="minor", satisfied=False)),
                 self.review("c", dict(DELIVERY, style="project_v1-A", usability="redo", satisfied=False)),
                 self.review("d", GALLERY)]
        status, out, err = self.run_cli("--invited", 8, *files)
        self.assertEqual(status, 0, err)
        actual, gallery = out.split("画廊样稿偏好")
        self.assertIn("满意数 1，有效评价数 3，满意率 33.3%", actual)
        self.assertIn("可直接用 1，小改后可用 1，需重做 1", actual)
        self.assertIn("未回复数 5", actual)
        self.assertIn("W1　满意数 1，有效评价数 2，满意率 50.0%", actual)
        self.assertIn("project_v1-A　满意数 0", actual)
        self.assertIn("apple_titanium　样稿选择 2 条", gallery)
        self.assertNotIn("满意率", gallery)

    def test_same_path_only_once_but_identical_files_count_independently(self):
        a = self.review("a", DELIVERY)
        b = self.review("b", DELIVERY)
        status, out, err = self.run_cli(a, a, b)
        self.assertEqual(status, 0)
        self.assertIn("跳过重复文件", err)
        self.assertIn("满意数 2，有效评价数 2，满意率 100.0%", out)
        self.assertNotIn("未回复数", out)

    def test_usable_does_not_imply_satisfaction(self):
        f = self.review("a", dict(DELIVERY, satisfied=False))
        self.assertIn("满意率 0.0%", self.run_cli(f)[1])
        self.assertNotEqual(self.run_cli(f, "--invited", 0)[0], 0)

    def test_gallery_only_and_empty_denominator(self):
        for kind in ("gallery", "showcase", "aesthetic"):
            f = self.review(kind, dict(GALLERY, kind=kind))
            self.assertNotIn("满意率", self.run_cli(f)[1])
            status, out, err = self.run_cli(f, "--invited", 3)
            self.assertEqual(status, 0, err)
            self.assertIn("未回复数 3", out)
            self.assertIn("满意率 暂无", out)

    def test_invalid_reports_do_not_yield_misleading_totals(self):
        invalid = [[], {}, dict(DELIVERY, version="0.4"), dict(DELIVERY, satisfied=1),
                   dict(DELIVERY, satisfied="false"), dict(DELIVERY, kind="unknown"),
                   dict(DELIVERY, style="../x"), dict(DELIVERY, usability="unknown"),
                   dict(GALLERY, ratings=GALLERY["ratings"] * 2),
                   dict(GALLERY, ratings=[dict(id="a/b", rating="满意")])]
        good = self.review("good", DELIVERY)
        for bad in invalid:
            with self.subTest(data=bad):
                status, out, err = self.run_cli(good, self.review("bad", bad))
                self.assertNotEqual(status, 0)
                self.assertIn("bad.json", err)
                self.assertNotIn("满意率", out)
        self.assertNotEqual(self.run_cli(self.root / "missing.json")[0], 0)
        for text in ("{", '{"satisfied":true,"satisfied":false}'):
            file = self.root / "malformed.json"
            file.write_text(text, encoding="utf-8")
            self.assertNotEqual(self.run_cli(file)[0], 0)
