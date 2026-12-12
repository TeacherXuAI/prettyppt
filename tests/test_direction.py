"""The same material must survive different reading paths, exports and edits."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from pptx import Presentation as PowerPoint

from prettyppt import (DIRECTIONS, MEDIA, Presentation, create_presentation, recommend,
                       generate_html_deck, generate_pptx_deck)
from prettyppt.cli import main
from prettyppt.core.inputs import load_brief
from prettyppt.core.layout import compose, contrast_ratio

ROOT = Path(__file__).resolve().parents[1] / "examples"


class Directions(unittest.TestCase):
    def setUp(self):
        self.data = load_brief([ROOT / "recorder" / "brief.json"])

    def test_six_reading_paths_and_media(self):
        starts, signatures = set(), set()
        data = self.data
        original = json.dumps(data)
        for key in DIRECTIONS:
            for medium in MEDIA:
                deck = create_presentation(data, direction=key, medium=medium)
                self.assertEqual(len(deck.slides), 7)
                self.assertEqual([s.title for s in deck.slides[1:]],
                                 [data["sections"][i-1]["title"] for i in data["storylines"][key]])
                self.assertEqual(len(deck.decisions["direction"]["pages"]), 7)
                starts.add(deck.slides[1].title)
                outlines = []
                for i, slide in enumerate(deck.slides):
                    nodes = compose(deck, slide, i)
                    if medium == "video":
                        self.assertTrue(all(n["y"]+n["h"] <= 702 for n in nodes if n["kind"] == "text"))
                    if slide.image_url:
                        self.assertTrue(slide.body)
                        self.assertTrue(any(n["kind"] == "image" for n in nodes))
                    outlines.append(tuple((n["kind"], n["x"], n["y"]) for n in nodes))
                if medium == "meeting":
                    signatures.add(tuple(outlines[1:]))
                restored = Presentation.from_dict(json.loads(deck.to_json()))
                self.assertEqual(restored, deck)
                self.assertEqual(generate_html_deck(restored), generate_html_deck(deck))
        self.assertEqual(len(signatures), 6)
        self.assertGreaterEqual(len(starts), 3)
        self.assertEqual(original, json.dumps(data))

    def test_mixed_media_notes_and_evidence_rules(self):
        art = self.data["sections"][0]
        art.update(image_role="evidence", notes="保留原图口径", metrics=[dict(value="5", label="样本")])
        data = dict(title="投影", sections=[art], palette_from=art["image_url"])
        deck = create_presentation(data, direction="atlas")
        self.assertEqual(len(deck.slides), 3)
        self.assertIn("来源", "".join(deck.decisions["direction"]["pages"][-1]["warnings"]))
        self.assertEqual(deck.slides[-1].notes, "保留原图口径")
        self.assertFalse(any(n["kind"] == "ellipse" for n in compose(deck, deck.slides[-1], 2)))
        self.assertGreaterEqual(contrast_ratio(deck.theme.bg_color, deck.theme.accent_color), 4.5)
        self.assertNotIn(art["image_url"], generate_html_deck(deck))

    def test_grouped_images_and_missing_evidence(self):
        section = self.data["sections"][0]
        for group in ("", "一组同机位"):
            data = dict(title="对读", sections=[dict(section, series=group)] * 3)
            deck = create_presentation(data, direction="atlas")
            warnings = deck.decisions["direction"]["pages"][-1]["warnings"]
            self.assertEqual(bool(warnings), not bool(group))
            if group:
                self.assertEqual(len(set(s.art["variation"] for s in deck.slides[1:])), 1)
        data = dict(title="测试", sections=[dict(title="验证", body="暂缺原图", image_role="evidence")])
        deck = create_presentation(data)
        self.assertIn("待补", "".join(deck.decisions["direction"]["pages"][-1]["warnings"]))
        self.assertNotIn("<img", generate_html_deck(deck))

    def test_medium_pagination_and_sources(self):
        content = "为参会者说明每一步的条件与结果。" * 37
        data = dict(title="培训", sections=[dict(title="第一节", body=content, sources=["手册"])])
        counts = {}
        for medium in MEDIA:
            deck = create_presentation(data, medium=medium)
            counts[medium] = len(deck.slides)
            self.assertEqual("".join(s.body for s in deck.slides[1:]), content)
            self.assertTrue(all(s.sources == ["手册"] for s in deck.slides[1:]))
        self.assertGreater(counts["stage"], counts["reading"])

    def test_malformed_input_and_compatibility(self):
        for invalid in (dict(direction="bad"), dict(medium="bad"),
                        dict(direction="atlas", mode="free"), dict(direction="atlas", storylines={"atlas":[1,1]})):
            with self.assertRaises(ValueError):
                create_presentation(dict(self.data, **invalid))
        for key, value in (("focus", [2, 0]), ("focus", [0]), ("image_role", "fake")):
            with self.assertRaises(ValueError):
                create_presentation(dict(self.data, sections=[dict(self.data["sections"][0], **{key:value})]))
        self.assertNotIn("direction", create_presentation(self.data, style_id="C1").decisions)
        self.assertEqual(create_presentation(self.data, style_id="C1", direction="atlas").decisions["direction"]["palette"], "style")

    def test_custom_examples_and_editability(self):
        with tempfile.TemporaryDirectory() as folder:
            for key in "ABCDE":
                deck = create_presentation(load_brief([ROOT / "market" / (key+".json")]))
                self.assertEqual(len(deck.slides), 4)
                path = Path(folder) / (key+".pptx")
                generate_pptx_deck(deck, path)
                result = PowerPoint(path)
                for i, slide in enumerate(result.slides):
                    expected = [n["text"] for n in compose(deck, deck.slides[i], i) if n["kind"] == "text"]
                    self.assertEqual([s.text for s in slide.shapes if s.has_text_frame and s.text], expected)
                if key == "B":
                    self.assertTrue(any(shape.rotation for s in result.slides for shape in s.shapes))

    def test_explore_cli_and_review(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            src = ROOT / "product-brief.json"
            main(["explore", "-i", str(src), "-o", tmp])
            self.assertEqual(len(list(Path(tmp).glob("*.pptx"))), 3)
            for key in recommend(load_brief([src])):
                self.assertTrue((Path(tmp) / (key+".deck.json")).exists())
            self.assertNotIn(str(ROOT), (Path(tmp)/"index.html").read_text(encoding="utf-8"))
            main(["generate", "-i", str(src), "--direction", "cinema", "--review", "-o", tmp+"/out"])
            self.assertTrue((Path(tmp)/"out.review.html").is_file())

    def test_compare_custom_briefs_and_table_request(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            src = ROOT / "market"
            main(["compare", "-i", str(src / "A.json"), str(src / "E.json"), "-o", tmp])
            self.assertEqual(len(list(Path(tmp).glob("*.pptx"))), 2)
            self.assertTrue((Path(tmp) / "index.html").exists())
        data = dict(title="试排", sections=[dict(title="登记单", image_role="evidence",
                    image_brief="需要登记字段原图", table=dict(headers=["书名"], rows=[["借阅书目"]]))])
        deck = create_presentation(data)
        self.assertIn("需要登记字段原图", deck.decisions["direction"]["pages"][-1]["image"])
