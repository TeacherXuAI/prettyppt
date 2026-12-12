"""Round-trip the same data that the offline gallery lets readers download."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from prettyppt.core import gallery
from prettyppt.core.planner import create_presentation
from prettyppt.data.showcase import STYLE_DEFAULT_SCENARIO, showcase_brief


def embedded(page, key):
    marker = "const " + key + "="
    return json.JSONDecoder().raw_decode(page, page.index(marker) + len(marker))[0]


class GalleryTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.target = Path(temp.name) / "index.html"

    def test_full_gallery_has_260_independently_reusable_examples(self):
        gallery.build_gallery(self.target)
        page = self.target.read_text(encoding="utf-8")
        self.assertEqual(page.count("</script>"), 1)
        records = embedded(page, "records")
        briefs = embedded(page, "briefs")
        assets = embedded(page, "ASSETS")
        self.assertEqual(len(records), 260)
        self.assertEqual(len({r["id"] for r in records}), 260)
        self.assertEqual(len(briefs), 10)
        self.assertTrue(all(r["recommended"] for r in records[:26]))
        self.assertTrue(assets)
        for record in records:
            sc, sid = record["scenario_id"], record["style_id"]
            brief = dict(briefs[sc], style_id=sid)
            self.assertEqual(brief, showcase_brief(sc, sid))
            self.assertTrue(brief["is_demo"])
            self.assertEqual(record["pages"], 8)
            self.assertNotIn("pptx", record)
            doc = record["html"]
            for token, photo in assets.items():
                doc = doc.replace(token, photo)
            self.assertNotIn("__PPT_ASSET_", doc)
            self.assertNotIn("const records=", doc)
            self.assertEqual(doc.count('<section class="slide '), 8)
            if record["recommended"]:
                self.assertEqual(doc, gallery.generate_html_deck(create_presentation(brief)))

    def test_curated_collections_use_each_styles_recommended_scenario(self):
        for build, count in ((gallery.build_showcase_16, 26), (gallery.build_aesthetic_showcase, 10)):
            build(self.target)
            records = embedded(self.target.read_text(encoding="utf-8"), "records")
            self.assertEqual(len(records), count)
            self.assertEqual(len({r["style_id"] for r in records}), count)
            self.assertEqual(len({r["scenario_id"] for r in records}), 10)
            for record in records:
                self.assertEqual(STYLE_DEFAULT_SCENARIO[record["style_id"]], record["scenario_id"])

    def test_pptx_paths_are_relative_and_failed_exports_are_not_advertised(self):
        spec = gallery.list_templates()[0]
        folder = self.target.parent / "PPTX #1"
        with patch.object(gallery, "list_templates", return_value=[spec]):
            with patch.object(gallery, "generate_pptx_deck", return_value=False):
                with self.assertRaises(OSError):
                    gallery.build_gallery(self.target, pptx_dir=folder)
            self.assertFalse(self.target.exists())
            gallery.build_gallery(self.target, pptx_dir=folder)
        records = embedded(self.target.read_text(encoding="utf-8"), "records")
        name = spec["id"].replace("/", "--") + ".pptx"
        self.assertEqual(records[0]["pptx"], "PPTX%20%231/" + name)
        self.assertTrue((folder / name).is_file())
