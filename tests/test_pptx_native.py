"""Regression checks for the editable renderer, independent of browser output."""
import tempfile
import unittest
from pathlib import Path

from pptx import Presentation
from pptx.enum.chart import XL_LABEL_POSITION

from prettyppt import create_presentation, generate_pptx_deck, get_template, list_styles, list_templates
from prettyppt.core.layout import compose, contrast_ratio, wrap_text
from prettyppt.core.native import chart_colors, native_ink, native_nodes
from prettyppt.core.planner import get_theme


class NativeLayoutTests(unittest.TestCase):
    def test_all_showcases_fit_the_eight_page_grid(self):
        for spec in list_templates(only_core=False):
            with self.subTest(template=spec["id"]):
                deck = get_template(spec["scenario_id"], spec["style_id"])
                self.assertEqual(len(deck.slides), 8)
                for i, slide in enumerate(deck.slides):
                    nodes = native_nodes(deck, slide, compose(deck, slide, i))
                    for node in nodes:
                        self.assertGreaterEqual(min(node["x"], node["y"]), 0)
                        self.assertLessEqual(node["x"] + node["w"], 1440)
                        self.assertLessEqual(node["y"] + node["h"], 810)

    def test_native_contrast_and_series_distinction(self):
        for item in list_styles(only_core=False):
            with self.subTest(style=item["id"]):
                theme = get_theme(item["id"])
                self.assertGreaterEqual(contrast_ratio(native_ink(theme), theme.bg_color), 4.5)
                colors = chart_colors(theme)
                self.assertEqual(len(set(colors)), 3)
                for color in colors:
                    self.assertGreaterEqual(contrast_ratio(color, theme.bg_color), 3)

    def test_manual_breaks_survive_orphan_prevention(self):
        self.assertEqual(wrap_text("用户指定的换行处\n注", 10), ["用户指定的换行处", "注"])

    def export(self, deck):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test.pptx"
            generate_pptx_deck(deck, path)
            return Presentation(path)

    def test_edited_source_keeps_labels_cards_metrics_and_table_text(self):
        deck = get_template("strategy_deck", "forest_cream_persimmon")
        deck.slides[1].footer = "仅供内部评审"
        result = self.export(deck)
        self.assertEqual(len(result.slides), 8)
        for source, slide in zip(deck.slides, result.slides):
            text = "".join(shape.text for shape in slide.shapes if shape.has_text_frame).replace("\n", "")
            self.assertIn(source.title, text)
            self.assertIn(source.eyebrow or "", text)
            self.assertIn(source.footer or "", text)
            self.assertIn("演示示例", text)
            for card in source.cards:
                for field in (card.tag, card.title, card.desc, card.metric):
                    self.assertIn(field or "", text)
            for metric in source.metrics:
                for field in (metric.value, metric.label, metric.delta, metric.subtext):
                    self.assertIn(field or "", text)
            if source.table:
                table = next(shape.table for shape in slide.shapes if shape.has_table)
                for r, row in enumerate([source.table["headers"]] + source.table["rows"]):
                    for c, value in enumerate(row):
                        cell = table.cell(r, c)
                        self.assertEqual(cell.text.replace("\n", ""), str(value))
                        fg = "#" + str(cell.text_frame.paragraphs[0].font.color.rgb)
                        bg = "#" + str(cell.fill.fore_color.rgb)
                        self.assertGreaterEqual(contrast_ratio(fg, bg), 4.5)

    def test_charts_keep_values_and_label_space(self):
        series = [{"name": "增量", "values": [-5, 8]}, {"name": "留存", "values": [2, 4]}]
        sections = [
            {"title": kind, "chart": {"kind": kind, "series": series, "categories": ["一月", "二月"]}}
            for kind in ("line", "column", "bar")
        ]
        deck = create_presentation({"title": "数据", "style_id": "cobalt_white_lime",
                                    "cover": False, "sections": sections})
        result = self.export(deck)
        for index, slide in enumerate(result.slides):
            chart = next(shape.chart for shape in slide.shapes if shape.has_chart)
            self.assertLess(chart.value_axis.minimum_scale, -5)
            self.assertGreater(chart.value_axis.maximum_scale, 8)
            self.assertEqual([list(s.values) for s in chart.series], [s["values"] for s in series])
            expected = XL_LABEL_POSITION.ABOVE if index == 0 else XL_LABEL_POSITION.OUTSIDE_END
            self.assertEqual(chart.plots[0].data_labels.position, expected)

    def test_custom_slide_preserves_explicit_geometry_and_ink(self):
        deck = create_presentation({
            "title": "自定义构图", "cover": False, "mode": "free",
            "sections": [{"title": "画面", "elements": [
                {"kind": "text", "text": "指定文字", "x": 216, "y": 108,
                 "w": 540, "h": 108, "color": "#457492"}
            ]}],
        })
        slide = self.export(deck).slides[0]
        self.assertEqual(len(slide.shapes), 2)  # text plus page number
        box = slide.shapes[0]
        self.assertEqual((box.left.inches, box.top.inches), (2, 1))
        self.assertEqual(str(box.text_frame.paragraphs[0].font.color.rgb), "457492")
