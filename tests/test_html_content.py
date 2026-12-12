"""Verify the visible slide markup, excluding the title, player and scripts."""
import unittest
from html.parser import HTMLParser

from prettyppt import create_presentation, generate_html_deck, get_template, list_styles
from prettyppt.core.content_html import is_showcase
from prettyppt.core.layout import compose
from prettyppt.core.models import Presentation


class SlideText(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.pages = []
        self.active = False
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        if tag == "section" and "slide" in dict(attrs).get("class", "").split():
            self.active = True
            self.pages.append("")

    def handle_endtag(self, tag):
        if tag == "section":
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.pages[-1] += data.replace("\n", "")


class TestContentHTML(unittest.TestCase):
    def test_real_materials_are_complete_without_unrelated_demo_data(self):
        brief = {
            "title": "离线观测计划", "subtitle": "标注与归档", "audience": "记录员",
            "sections": [
                {"title": "采样", "eyebrow": "序言", "footer": "仅供讨论",
                 "body": "冬季采样的注意事项。", "bullets": ["海拔 < 200m", "W & S"]},
                {"title": "站点", "cards": [
                    {"title": "站点%d" % i, "tag": "标识%d" % i,
                     "desc": "说明%d" % i, "metric": "指标%d" % i} for i in range(4)
                ]},
                {"title": "监测", "metrics": [
                    {"label": "地点%d" % i, "value": "-%d℃" % i, "delta": "变化%d" % i,
                     "subtext": "注释%d" % i} for i in range(4)
                ]},
                {"title": "表格", "table": {"headers": ["甲", "乙", "丙"], "rows": [[0, -2, "<归档>"]]}},
                {"title": "图表", "chart": {"categories": ["周一", "周二"], "unit": "米",
                    "series": [{"name": "水位", "values": [-2.6, 0.7]}]}},
                {"title": "收尾", "role": "closing", "body": "请按月归档。"}
            ],
        }
        covers = set()
        for style in list_styles(only_core=False):
            with self.subTest(style=style["id"]):
                deck = create_presentation(brief, style_id=style["id"])
                markup = generate_html_deck(deck)
                pages = SlideText(markup).pages
                self.assertEqual(len(pages), len(deck.slides))
                covers.add(tuple((n["kind"], n["x"], n["y"], n["w"], n["h"])
                                 for n in compose(deck, deck.slides[0], 0)))
                joined = "".join(pages)
                for i in range(4):
                    for field in ("站点%d", "标识%d", "说明%d", "指标%d", "地点%d", "-%d℃", "变化%d", "注释%d"):
                        self.assertIn(field % i, joined)
                for fact in ("标注与归档", "记录员", "序言", "仅供讨论", "冬季采样的注意事项。", "海拔 < 200m",
                             "W & S", "<归档>", "周一", "周二", "-2.6", "0.7", "水位", "米", "请按月归档。"):
                    self.assertIn(fact, joined)
                for invented in ("演示示例", "已核验", "VERIFIED", "100%", "现场访谈", "行业背景",
                                 "交叉核验", "READY", "领先", "FlowAI", "数据溯源", "2026"):
                    self.assertNotIn(invented, joined)
        self.assertEqual(len(covers), 26)

    def test_sample_edits_do_not_recreate_fictional_comparisons(self):
        deck = get_template("annual_review", "apple_titanium")
        restored = Presentation.from_dict(deck.to_dict())
        self.assertTrue(is_showcase(restored))
        restored.slides[1].body = "现场手动调整过的内容"
        self.assertFalse(is_showcase(restored))
        pages = SlideText(generate_html_deck(restored)).pages
        self.assertIn("现场手动调整过的内容", pages[1])
        self.assertIn("演示示例", pages[1])
        self.assertNotIn("VERIFIED", "".join(pages))

    def test_showcase_preserves_every_field_across_style_families(self):
        for style in list_styles(only_core=False):
            with self.subTest(style=style["id"]):
                deck = get_template("product_launch", style["id"])
                pages = SlideText(generate_html_deck(deck)).pages
                self.assertEqual(len(pages), len(deck.slides))
                for page, slide in zip(pages, deck.slides):
                    fields = [slide.title, slide.subtitle, slide.eyebrow, slide.body, *slide.bullets]
                    for item in slide.cards + slide.metrics:
                        fields.extend(vars(item).values())
                    for field in fields:
                        if field:
                            self.assertIn(field.replace("\n", ""), page)
