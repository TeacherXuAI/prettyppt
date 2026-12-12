"""The named styles must work for user input as well as built-in examples."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest

from pptx import Presentation
from prettyppt import create_presentation, generate_html_deck, list_styles
from prettyppt.cli import main
from prettyppt.core.layout import compose
from prettyppt.data.showcase import showcase_brief
from prettyppt.templates.scenarios import SCENARIOS


class EditionTests(unittest.TestCase):
    def test_scenarios_are_distinct_and_do_not_reorder_user_sections(self):
        stories = set()
        for scenario in SCENARIOS:
            sample = showcase_brief(scenario, "apple_titanium")
            roles = tuple(s["role"] for s in sample["sections"])
            self.assertEqual(set(roles), set("context solution evidence process business comparison closing".split()))
            self.assertEqual(roles[-1], "closing")
            stories.add(roles)
        self.assertEqual(len(stories), 10)
        data = {"title": "自备资料", "sample_art": True, "sections": [
            {"title": "开头", "role": "closing", "body": "结论先说。"},
            {"title": "背景", "role": "context", "bullets": ["补充内容"]}]}
        for style in list_styles(False):
            d = create_presentation(data, style_id=style["code"])
            self.assertEqual([s.title for s in d.slides], ["自备资料", "开头", "背景"])
            self.assertNotIn("<img ", generate_html_deck(d))
            self.assertNotIn("演示示例", generate_html_deck(d))
            self.assertEqual(d.decisions["edition"]["id"], style["code"])

    def test_illustrated_page_compositions_have_distinct_geometry(self):
        from prettyppt import get_template
        layouts = {}
        for style in list_styles(False):
            deck = get_template("product_launch", style["code"])
            index, page = next((i, s) for i, s in enumerate(deck.slides) if s.slide_type == "context")
            nodes = compose(deck, page, index)
            self.assertTrue(any(n["kind"] == "image" for n in nodes))
            layouts[style["code"]] = tuple((n["kind"], n["x"], n["y"], n["w"], n["h"]) for n in nodes)
        self.assertNotEqual(layouts["C4"], layouts["A6"])
        self.assertGreaterEqual(len(set(layouts.values())), 14)

    def test_continuous_prose_and_video_safe_area(self):
        data = {"title": "自备资料", "sections": [
            {"title": "工作坊第%d节" % i, "body": "从一份交接文档开始，找出缺少的记录。"} for i in range(3)]}
        sequences = set()
        for style in list_styles(False):
            d = create_presentation(data, style_id=style["code"], medium="video")
            sequences.add(tuple(s.art["composition"] for s in d.slides[1:]))
            for i, s in enumerate(d.slides):
                for n in compose(d, s, i):
                    self.assertLessEqual(n["y"] + n["h"], 702)
        self.assertEqual(len(sequences), 26)

    def test_custom_cover_and_native_comparison(self):
        photo = Path(__file__).resolve().parents[1] / "prettyppt/assets/product_launch.jpg"
        data = {"title": "听见声音", "cover_image": str(photo),
                "sections": [{"title": "听感", "body": "记录环境与佩戴感受。"}]}
        for style in list_styles(False):
            d = create_presentation(data, style_id=style["code"])
            self.assertTrue(any(n.get("path") == str(photo) for n in compose(d, d.slides[0], 0)))
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            root = Path(tmp)
            (root / "headphones.jpg").write_bytes(photo.read_bytes())
            data["cover_image"] = "headphones.jpg"
            source = root / "input.json"
            source.write_text(json.dumps(data))
            main(["explore", "-i", str(source), "--styles", "w1", "C4", "A6", "-o", tmp])
            self.assertTrue((root / "index.html").is_file())
            for code in ("W1", "C4", "A6"):
                self.assertEqual(len(Presentation(root / (code + ".pptx")).slides), 2)
                self.assertIn("data:image/jpeg", (root / (code + ".html")).read_text())
                src = json.loads((root / (code + ".deck.json")).read_text())
                self.assertEqual(src["decisions"]["edition"]["id"], code)

    def test_chinese_title_breaks_in_both_exports(self):
        from prettyppt.core.layout import typeset_display, units
        from prettyppt import generate_pptx_deck
        for text, cap, expected in [
            ("交付时间为什么变化", 5, "为什么"), ("季度目标覆盖哪些区域", 6, "覆盖"),
            ("客户反馈的演示材料", 6, "演示"), ("培训计划如何调整", 5, "如何")]:
            lines = typeset_display(text, cap, True)
            self.assertEqual("".join(lines), text)
            self.assertTrue(all(units(line) <= cap for line in lines))
            self.assertTrue(any(expected in line for line in lines))
        self.assertEqual(typeset_display("项目资料为\n什么难交接", 6, True), ["项目资料为", "什么难交接"])
        sample = Path(__file__).resolve().parents[1]/"examples/product-brief.json"
        with tempfile.TemporaryDirectory() as tmp:
            for style in ("W1", "C4", "A6"):
                deck = create_presentation(json.loads(sample.read_text(encoding="utf-8")), style_id=style)
                document = generate_html_deck(deck)
                dest = Path(tmp) / (style + ".pptx")
                generate_pptx_deck(deck, dest)
                exported = Presentation(dest)
                self.assertEqual(len(exported.slides), 7)
                for i, slide in enumerate(deck.slides):
                    heading = next(n for n in compose(deck, slide, i) if n.get("role") == "title")["text"]
                    self.assertEqual(heading.replace("\n", ""), slide.title)
                    self.assertIn(heading, document)
                    self.assertIn(heading, [x.text for x in exported.slides[i].shapes if x.has_text_frame])
                    for word in ("为什么", "覆盖", "演示"):
                        if word in slide.title:
                            self.assertIn(word, heading)
