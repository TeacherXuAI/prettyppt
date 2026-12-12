"""Editable evidence pages must retain content and fit in playback safe areas."""
import unittest

from prettyppt.core.evidence import compose_evidence
from prettyppt.core.layout import Canvas, LayoutError
from prettyppt.core.models import CardItem, MetricItem, Slide
from prettyppt.core.planner import get_theme


DIRECTIONS = ("cinema", "editorial", "dossier", "atlas", "spatial", "swiss")


class EvidenceTests(unittest.TestCase):
    def draw(self, slide, direction, medium="meeting", variation=0):
        c = Canvas(get_theme("apple_titanium"))
        layout = compose_evidence(c, slide, direction, medium, variation)
        texts = [n for n in c.nodes if n["kind"] == "text"]
        # The footer and optional video captions belong to the parent layout.
        for n in c.nodes:
            self.assertIn(n["kind"], ("text", "line", "rect", "ellipse"))
            self.assertGreaterEqual(min(n["x"], n["y"]), 0)
            self.assertLessEqual(n["x"] + n["w"], 1440.01)
            self.assertLessEqual(n["y"] + n["h"], 648.01 if medium == "video" else 740)
        for i, a in enumerate(texts):
            for b in texts[i + 1:]:
                overlap = all(min(a[pos] + a[size], b[pos] + b[size]) > max(a[pos], b[pos]) + .1
                              for pos, size in (("x", "w"), ("y", "h")))
                self.assertFalse(overlap, (a, b))
        expected = [slide.title, slide.eyebrow]
        for item in slide.metrics:
            expected.extend([item.value, item.label, item.delta, item.subtext])
        for item in slide.cards:
            expected.extend([item.tag, item.title, item.desc, item.metric])
        actual = [n["text"].replace("\n", "") for n in texts if n["role"] != "index"]
        self.assertCountEqual([v.replace("\n", "") for v in expected if v], actual)
        return layout, c.nodes

    def test_fields_bounds_and_geometry(self):
        cards = [CardItem("完成里程碑", "保留原始记录和说明。", tag="季度 %s" % i,
                          metric="达标 %s 次" % i) for i in range(4)]
        metrics = [MetricItem("%d 万" % (i + 150), "新增", delta="同比 +8%",
                              subtext="不含测试数据") for i in range(4)]
        for attr, values in (("cards", cards), ("metrics", metrics)):
            main_layouts = set()
            for d in DIRECTIONS:
                for n in range(1, 5):
                    page = Slide("evidence", "测算情况", eyebrow="第三季度", **{attr: values[:n]})
                    with self.subTest(direction=d, attr=attr, count=n):
                        self.draw(page, d, "video", 1)
                        name, _ = self.draw(page, d, "stage")
                        if n == 4:
                            main_layouts.add(name)
            self.assertEqual(len(main_layouts), 6)

    def test_count_only_when_every_unit_is_explicit_and_equal(self):
        def count(values):
            page = Slide("evidence", "最后半小时的订单",
                         metrics=[MetricItem(v, "摊位 %d" % i) for i, v in enumerate(values)])
            return self.draw(page, "dossier")

        label, nodes = count(["9 单", "3 单"])
        self.assertEqual(label, "逐枚计数")
        self.assertEqual(sum(n["kind"] == "rect" and n["h"] == 64 for n in nodes), 12)
        _, people = count(["9 人", "5 人"])
        self.assertEqual(sum(n["kind"] == "ellipse" and n["h"] == 28 for n in people), 14)
        for values in (["9 单", "3 人"], ["3.1 单", "2 单"], ["9", "3"], ["约 1 单"], ["90 单"]):
            self.assertNotEqual(count(values)[0], label)

    def test_percentage_baselines(self):
        def scale(values):
            return self.draw(Slide("evidence", "完成情况",
                                   metrics=[MetricItem(v, "同比") for v in values]), "swiss")
        label, nodes = scale(["25%", "100%", "0%"])
        bars = [n for n in nodes if n["kind"] == "line"]
        self.assertEqual(len(bars), 5)
        self.assertEqual(bars[1]["w"] * 4, bars[3]["w"])
        self.assertEqual(len({n["x"] for n in bars}), 1)
        for values in (["25%", "103%"], ["25%", "-3%"], ["25%", "32 元"]):
            self.assertNotEqual(scale(values)[0], label)

    def test_protect_embedded_figures_and_visible_fields(self):
        page = Slide("process", "三阶段", cards=[CardItem("ARR 突破 5,000 万美元", "完整保留"),
                                               CardItem("连接 400+ 系统", "检查可读性")])
        for d in DIRECTIONS:
            _, nodes = self.draw(page, d)
            titles = [n["text"] for n in nodes if n.get("role") == "card_heading"]
            self.assertIn("5,000", titles[0])
            self.assertIn("400+", titles[1])

    def test_comparison_does_not_assign_a_visual_winner(self):
        page = Slide("comparison", "场内与场外", cards=[CardItem("场内", "有顶棚，有坐席"),
                                                        CardItem("场外", "交通方便")])
        for n in (0, 1):
            name, nodes = self.draw(page, "cinema", variation=n)
            self.assertEqual(name, "双侧平行对照")
            titles = [node for node in nodes if node.get("role") == "card_heading"]
            self.assertEqual(titles[0]["size"], titles[1]["size"])

    def test_overflow_rolls_back_to_entry_state(self):
        c = Canvas(get_theme("apple_titanium"))
        c.line(10, 15, 100)
        original = c.nodes[:]
        with self.assertRaises(LayoutError):
            compose_evidence(c, Slide("context", "长文", cards=[CardItem("标题", "很长的说明" * 500)]),
                             "atlas", "video", 0)
        self.assertEqual(c.nodes, original)
