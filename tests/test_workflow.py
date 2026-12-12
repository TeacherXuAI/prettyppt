"""Cross-check public release workflows against the gallery's source material."""
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

from prettyppt import (Presentation, create_presentation, generate_html_deck,
                       get_template, list_styles, list_templates)
from prettyppt.cli import main
from prettyppt.core.layout import contrast_ratio
from prettyppt.data.showcase import STYLE_DEFAULT_SCENARIO, showcase_brief


class TestRelease(unittest.TestCase):
    def test_code_aliases_match_gallery_examples(self):
        self.assertEqual(sum(style["core"] for style in list_styles()), 8)
        for style in list_styles():
            sid = style["id"]
            sc = STYLE_DEFAULT_SCENARIO[sid]
            with self.subTest(sid=sid):
                deck = get_template(sc, style["code"].lower())
                self.assertEqual(deck, create_presentation(showcase_brief(sc, sid)))
                self.assertEqual(len(deck.slides), 8)
                self.assertTrue(deck.slides[1].eyebrow)
                restored = Presentation.from_dict(json.loads(deck.to_json()))
                self.assertEqual(generate_html_deck(restored), generate_html_deck(deck))

    def test_all_templates_have_complete_scenarios(self):
        specs = list_templates(only_core=False)
        self.assertEqual(len({s["id"] for s in specs}), 260)
        for spec in specs:
            with self.subTest(template=spec["id"]):
                deck = get_template(spec["scenario_id"], spec["style_code"])
                self.assertTrue(deck.is_demo)
                self.assertEqual(deck.template_id, spec["id"])
                self.assertEqual(len(deck.slides), 8)
                markup = generate_html_deck(deck)
                self.assertEqual(markup.count('<section class="slide '), 8)
                if deck.scenario_id != "pitch_deck":
                    for term in ("FlowAI", "流智科技", "$30M", "Series A"):
                        self.assertNotIn(term, markup)

    def test_cli_round_trip_and_demo_defaults(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            base = Path(tmp) / "sample.v1"
            main(["generate", "--demo", "-t", "W1", "--pages", "8", "-o", str(base)])
            path = Path(tmp) / "sample.v1.deck.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["scenario_id"], "product_launch")
            self.assertEqual(len(data["slides"]), 8)
            self.assertTrue((Path(tmp) / "sample.v1.pptx").exists())
            target = Path(tmp) / "rendered.html"
            main(["render", "-i", str(path), "-o", str(target)])
            self.assertEqual(target.read_bytes(), (Path(tmp) / "sample.v1.html").read_bytes())
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
                main(["generate", "--demo", "--pages", "7", "-o", str(base)])

    def test_render_rejects_incompatible_hand_edits(self):
        data = get_template("product_launch", "W1").to_dict()
        data["slides"][1]["table"] = {"headers": ["周次"], "rows": [["一"]]}
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "mixed.deck.json"
            target = Path(tmp) / "mixed.html"
            source.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()) as err:
                main(["render", "-i", str(source), "-o", str(target)])
            self.assertIn("brief.json", err.getvalue())
            self.assertFalse(target.exists())

    def test_bad_json_returns_concise_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "brief.json"
            for sample in ([], {"title":"A", "sections":[3]}, {"slides":[]}):
                source.write_text(json.dumps(sample), encoding="utf-8")
                with self.assertRaises(SystemExit) as failure, redirect_stderr(io.StringIO()):
                    main(["generate", "-i", str(source), "-o", str(source.parent / "test")])
                self.assertEqual(failure.exception.code, 2)
                self.assertFalse((source.parent / "test.html").exists())

    def test_custom_text_and_explicit_colour(self):
        brief = {"title": "教学", "mode": "free", "style_id": "A10", "sections": [
            {"title": "课程", "eyebrow": "本周特辑", "footer": "练习题", "body": "练习正文"}]}
        deck = create_presentation(brief)
        self.assertGreaterEqual(contrast_ratio(deck.theme.text_color, deck.theme.bg_color), 4.5)
        html = generate_html_deck(deck)
        for text in ("本周特辑", "练习题", "练习正文"):
            self.assertIn(text, html)
        brief["design"] = {"text_color": "#232456"}
        self.assertEqual(create_presentation(brief).theme.text_color, "#232456")
        brief["design"] = {"secondary_accent": "purple"}
        with self.assertRaises(ValueError):
            create_presentation(brief)

    @unittest.skipUnless(os.environ.get("PRETTYPPT_BROWSER_TESTS") == "1",
                         "Set PRETTYPPT_BROWSER_TESTS=1 to test Chrome export")
    def test_visual_file_is_separate_and_complete(self):
        from pptx import Presentation as ReadPptx
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            base = Path(tmp) / "example"
            source = Path(__file__).resolve().parents[1] / "examples" / "product-brief.json"
            main(["generate", "-i", str(source), "--visual-pptx", "-o", str(base)])
            visual = ReadPptx(str(base.with_suffix(".visual.pptx")))
            native = ReadPptx(str(base.with_suffix(".pptx")))
            self.assertEqual(len(visual.slides), len(native.slides))
            self.assertTrue(any(s.has_chart for p in native.slides for s in p.shapes))
            images = [s.shapes[0].image for s in visual.slides]
            self.assertEqual(len({i.sha1 for i in images}), len(images))
            self.assertTrue(all(i.size == (1920, 1080) for i in images))
            self.assertIn("示例产品资料", visual.slides[1].notes_slide.notes_text_frame.text)
