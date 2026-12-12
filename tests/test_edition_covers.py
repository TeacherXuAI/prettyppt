"""All editions must preserve the author's copy with and without artwork."""
from itertools import combinations
import math
import unittest

from prettyppt import list_styles
from prettyppt.core.edition_covers import draw_cover
from prettyppt.core.layout import Canvas, LayoutError
from prettyppt.core.models import Slide
from prettyppt.core.planner import get_theme
from prettyppt.data.showcase import SHOWCASE


class EditionCovers(unittest.TestCase):
    def check_composition(self, canvas, slide):
        labels = [n for n in canvas.nodes if n["kind"] == "text"]
        roles = ("eyebrow", "title", "subtitle")
        expected = {role: getattr(slide, role).replace("\n", "") for role in roles
                    if getattr(slide, role)}
        self.assertEqual(len(labels), len(expected))
        self.assertEqual({n["role"]: n["text"].replace("\n", "") for n in labels}, expected)
        for a, b in combinations(labels, 2):
            self.assertTrue(a["x"]+a["w"] <= b["x"] or b["x"]+b["w"] <= a["x"]
                            or a["y"]+a["h"] <= b["y"] or b["y"]+b["h"] <= a["y"])
        for n in canvas.nodes:
            w, h = n["w"], n["h"]
            cx, cy = n["x"] + w/2, n["y"] + h/2
            angle = math.radians(n.get("rotation", 0))
            co, si = abs(math.cos(angle)), abs(math.sin(angle))
            if n["kind"] == "ellipse":
                w, h = math.hypot(w*co, h*si), math.hypot(h*co, w*si)
            else:
                w, h = w*co+h*si, h*co+w*si
            self.assertGreaterEqual(min(cx-w/2, cy-h/2), -0.001, n)
            self.assertLessEqual(cx+w/2, 1440.001, n)
            self.assertLessEqual(cy+h/2, 744.001, n)

    def test_distinct_compositions_for_each_scenario(self):
        for scenario, data in SHOWCASE.items():
            slide = Slide("cover", data["title"], subtitle=data["subtitle"],
                          eyebrow=data["audience"])
            for photo in (None, "concept.jpg"):
                names, arrangements, pictures = set(), set(), 0
                for style in list_styles():
                    with self.subTest(style=style["code"], scenario=scenario, photo=photo):
                        canvas = Canvas(get_theme(style["id"]))
                        name = draw_cover(canvas, slide, style["code"], photo)
                        self.check_composition(canvas, slide)
                        self.assertNotEqual(name, "宽幅长标题")
                        names.add(name)
                        arrangements.add(tuple(sorted(
                            (n["role"], n["align"], n["x"], round(n["y"]), n["w"])
                            for n in canvas.nodes if n["kind"] == "text"
                        )))
                        for n in canvas.nodes:
                            if n["kind"] == "image":
                                pictures += 1
                                self.assertEqual(n["path"], photo)
                                self.assertTrue(n["crop"])
                self.assertEqual(len(names), 26)
                self.assertEqual(len(arrangements), 26)
                if photo:
                    self.assertTrue(0 < pictures < 26)
                else:
                    self.assertEqual(pictures, 0)

    def test_user_copy(self):
        cases = [
            Slide("cover", "向光"),
            Slide("cover", "Better tools for creative teams\nA field guide to shared work",
                  "Practical notes on research, design and editorial production", "SPRING 2027"),
            Slide("cover", "从一个人到一支团队，内容生产流程如何在保持创作质量的同时提升协作效率",
                  "从具体案例出发，讨论交接、评审与交付。", "部门内部培训"),
            Slide("cover", "X" * 86, "手册说明" * 32, "内部" * 40),
        ]
        for style in list_styles():
            for slide in cases:
                with self.subTest(style=style["code"], title=slide.title):
                    canvas = Canvas(get_theme(style["id"]))
                    draw_cover(canvas, slide, style["code"])
                    self.check_composition(canvas, slide)

    def test_unsupported_code_and_impossible_length_are_explicit(self):
        canvas = Canvas(get_theme(list_styles()[0]["id"]))
        with self.assertRaises(LayoutError):
            draw_cover(canvas, Slide("cover", "测试"), "W100")
        with self.assertRaises(LayoutError):
            draw_cover(canvas, Slide("cover", "过长" * 500), "C1")
