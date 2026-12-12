"""Cover both the curated library and user-authored content with native geometry."""
import unittest

from prettyppt import list_styles
from prettyppt.core.edition_evidence import draw_evidence
from prettyppt.core.layout import Canvas, LayoutError, contrast_ratio, readable_color
from prettyppt.core.models import CardItem, MetricItem, Slide
from prettyppt.core.planner import get_theme
from prettyppt.data.showcase import SHOWCASE


STYLES = {style["code"]: style["id"] for style in list_styles()}


def _slide(section):
    return Slide(section["role"], section["title"], eyebrow=section.get("eyebrow"),
                 cards=[CardItem(**v) for v in section.get("cards", [])],
                 metrics=[MetricItem(**v) for v in section.get("metrics", [])])


class EditionEvidenceTests(unittest.TestCase):
    def draw(self, page, code, scenario="business_review", medium="meeting", variation=0):
        theme = get_theme(STYLES[code])
        theme.text_color = readable_color(theme.text_color, theme.bg_color)
        theme.accent_color = readable_color(theme.accent_color, theme.bg_color)
        c = Canvas(theme)
        label = draw_evidence(c, page, code, scenario, medium, variation)
        text = []
        for n in c.nodes:
            self.assertIn(n["kind"], ("rect", "line", "ellipse", "text"))
            self.assertGreaterEqual(min(n["x"], n["y"]), 0)
            self.assertLessEqual(n["x"] + n["w"], 1440.01)
            self.assertLess(n["y"] + n["h"], 750)
            if n["kind"] != "text":
                continue
            for earlier in text:
                overlap = all(min(n[a] + n[b], earlier[a] + earlier[b]) > max(n[a], earlier[a]) + .1
                              for a, b in (("x", "w"), ("y", "h")))
                self.assertFalse(overlap, (n, earlier))
            text.append(n)
        expected = [page.eyebrow, page.title]
        for card in page.cards:
            expected.extend([card.tag, card.title, card.desc, card.metric])
        for metric in page.metrics:
            expected.extend([metric.value, metric.label, metric.delta, metric.subtext])
        actual = [n["text"].replace("\n", "") for n in text if n["role"] != "index"]
        self.assertCountEqual([s.replace("\n", "") for s in expected if s], actual)
        return label, c.nodes

    def test_full_showcase(self):
        self.assertEqual(len(STYLES), 26)
        self.assertEqual(len(SHOWCASE), 10)
        for sid, source in SHOWCASE.items():
            pages = [_slide(s) for s in source["sections"] if s.get("cards") or s.get("metrics")]
            combinations = set()
            for code in STYLES:
                with self.subTest(style=code, scenario=sid):
                    names = tuple(self.draw(p, code, sid)[0] for p in pages)
                    combinations.add(names)
            self.assertEqual(len(combinations), 26, sid)

    def test_custom_briefs_and_repeated_roles(self):
        cards = [CardItem("接收 %d 份原始记录" % i, "来源、金额与时间\n必须逐项核实。",
                          tag="季度 %d" % i if i % 2 else None) for i in range(1, 5)]
        metrics = [MetricItem(v, "项目 %d" % i) for i, v in enumerate(("8 人", "1,000+", "$38", "—"))]
        for role in ("process", "solution", "evidence"):
            for n in range(1, 5):
                content = {"metrics": metrics[:n]} if role == "evidence" else {"cards": cards[:n]}
                page = Slide(role, "团队如何核实票据", **content)
                for code in STYLES:
                    with self.subTest(role=role, size=n, style=code):
                        first, _ = self.draw(page, code, medium="stage")
                        second, _ = self.draw(page, code, medium="reading", variation=1)
                        if n == 4:
                            self.assertNotEqual(first, second)

    def test_comparison_has_no_preferred_side(self):
        p = Slide("comparison", "选择版本", cards=[CardItem("本地", "单人编辑"),
                                                   CardItem("云端", "多人协作")])
        for code in STYLES:
            _, nodes = self.draw(p, code)
            headings = [n for n in nodes if n.get("role") == "card_heading"]
            self.assertEqual(headings[0]["y"], headings[1]["y"])
            self.assertEqual(headings[0]["size"], headings[1]["size"])

    def test_chart_requires_explicit_matching_units(self):
        def draw(code, values):
            page = Slide("evidence", "现场记录", metrics=[MetricItem(v, "当天") for v in values])
            return self.draw(page, code)

        count, nodes = draw("C5", ["2 人", "4 人"])
        self.assertEqual(sum(n["kind"] == "ellipse" and n["h"] == 28 for n in nodes), 6)
        self.assertNotEqual(count, draw("C5", ["2 人", "4 张"])[0])
        for code in ("W3", "W2"):
            label, nodes = draw(code, ["0%", "50%", "100%"])
            bars = [n for n in nodes if n["kind"] == "line"]
            self.assertEqual(len(bars), 5)
            self.assertAlmostEqual(bars[-1]["w"], 2 * bars[2]["w"])
            for values in (["0%", "100.1%"], ["1%", "0.3"], ["-8%", "32%"], ["5%", "9 人"]):
                self.assertNotEqual(draw(code, values)[0], label)

    def test_text_on_neon(self):
        p = Slide("solution", "核验进度", cards=[CardItem("初审", "查金额"), CardItem("复核", "查来源")])
        _, nodes = self.draw(p, "A7")
        field = nodes[0]
        self.assertEqual(field["kind"], "rect")
        for n in nodes:
            if n["kind"] == "text" and n["x"] < field["w"]:
                self.assertGreaterEqual(contrast_ratio(n["color"], field["color"]), 7)

    def test_failed_render_keeps_existing_canvas(self):
        c = Canvas(get_theme(STYLES["W8"]))
        c.line(71, 755, 1298)
        before = c.nodes[:]
        for cards in ([], [CardItem("A", "B")] * 5, [CardItem("订单", "核对" * 1000)]):
            with self.assertRaises(LayoutError):
                draw_evidence(c, Slide("solution", "订单核对", cards=cards), "W8",
                              "annual_review", "meeting", 0)
            self.assertEqual(c.nodes, before)
