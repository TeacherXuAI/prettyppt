"""Round-trip the same data that the offline gallery lets readers download."""
import json
import os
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

    def test_deduplicate_images_across_css_markup_and_multiple_decks(self):
        photos = {}
        urls = ("data:image/jpeg;base64,b25l", "data:image/webp;base64,dHdv",
                "data:image/svg+xml;base64,dGhyZWU=", "data:image/png;base64,AA==")
        source = '<img src="%s"><style>.x{background:url(%s)}</style><img src="%s">'
        first = source % (urls[0], urls[1], urls[0])
        second = source % (urls[2], urls[0], urls[3])
        for document in (first, second):
            compact = gallery._deduplicate_images(document, photos)
            self.assertEqual(compact.count("__PPT_ASSET_"), 3)
            self.assertNotIn("data:image/", compact)
            for token, photo in photos.items():
                compact = compact.replace(token, photo)
            self.assertEqual(compact, document)
        self.assertEqual(len(photos), len(urls))
        self.assertEqual(set(photos.values()), set(urls))

    def test_fill_blank_form_without_demo_content_or_illustrations(self):
        spec = next(s for s in gallery.list_templates() if s["scenario_id"] == "product_launch"
                    and s["style_code"] == "W1")
        with patch.object(gallery, "list_templates", return_value=[spec]):
            gallery.build_gallery(self.target)
        record = embedded(self.target.read_text(encoding="utf-8"), "records")[0]
        blank = record["blank"]
        self.assertFalse(blank["is_demo"])
        self.assertNotIn("sample_art", blank)
        self.assertEqual(blank["title"], "")
        self.assertEqual(blank["cover_image"], "")
        for section in blank["sections"]:
            self.assertEqual(section["title"], "")
            self.assertEqual(section["sources"], [])
            self.assertNotIn("notes", section)
            self.assertNotIn("eyebrow", section)
        with self.assertRaises(ValueError):
            create_presentation(blank)
        blank["title"] = "交接工具"
        for section in blank["sections"]:
            section.update(title="交接", sources=["交接记录"])
            if "cards" in section:
                section["cards"][0].update(title="归档", desc="核对交接时间")
            elif "metrics" in section:
                section["metrics"][0].update(label="归档", value="31")
            elif "table" in section:
                section["table"].update(headers=["类型", "状态"], rows=[["发票", "已归档"]])
            else:
                section.update(body="核对交接时间")
        deck = create_presentation(blank)
        self.assertFalse(deck.is_demo)
        self.assertFalse(deck.decisions["edition"]["sample_art"])
        self.assertEqual(deck.decisions["edition"]["id"], "W1")
        html = gallery.generate_html_deck(deck)
        self.assertNotIn("data:image/", html)
        self.assertNotIn("Aura X1", html)
        self.assertIn("交接", html)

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
            self.assertEqual(len(record["roles"]), record["pages"])
            self.assertEqual(record["roles"][0], "cover")
            blank = record["blank"]
            self.assertEqual(blank["scenario_id"], sc)
            self.assertEqual(blank["style_id"], sid)
            self.assertEqual(blank["direction"], "classic")
            self.assertEqual(blank["medium"], brief["medium"])
            self.assertEqual([s["role"] for s in blank["sections"]], record["roles"][1:])
            self.assertNotIn("pptx", record)
            doc = record["html"]
            self.assertNotIn("data:image/", doc)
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

    @unittest.skipUnless(os.environ.get("PRETTYPPT_BROWSER_TESTS") == "1",
                         "Set PRETTYPPT_BROWSER_TESTS=1 to test the offline gallery in Chrome")
    def test_compare_preview_download_and_rate_offline(self):
        from playwright.sync_api import sync_playwright
        specs = [s for s in gallery.list_templates() if s["scenario_id"] == "product_launch"][:4]
        with patch.object(gallery, "list_templates", return_value=specs):
            gallery.build_gallery(self.target, pptx_dir=self.target.parent / "PPTX")
        first = embedded(self.target.read_text(encoding="utf-8"), "records")[0]
        brief = showcase_brief(first["scenario_id"], first["style_id"])
        with sync_playwright() as pw:
            options = {} if Path(pw.chromium.executable_path).is_file() else {"channel": "chrome"}
            browser = pw.chromium.launch(**options)
            page = browser.new_page(offline=True, viewport=dict(width=1440, height=920))
            page.set_default_timeout(15000)
            errors = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.on("request", lambda req: errors.append(req.url[:80])
                    if req.url.startswith("http") or "__PPT_ASSET_" in req.url else None)
            page.goto(self.target.as_uri())
            page.locator('#filters [data-id="product_launch"]').click()
            stages = page.locator(".card").first.locator(".stage-wrap")
            self.assertEqual(stages.evaluate_all("e=>e.map(x=>x.dataset.slide)"), ["1", "2", "3", "4"])
            for i in range(3):
                page.locator(".pin").nth(i).click()
            self.assertTrue(page.locator(".pin").last.is_disabled())
            page.locator("#compare").click()
            self.assertEqual(page.locator(".card").count(), 3)
            page.select_option("#focus", "cover")
            self.assertEqual(stages.count(), 1)
            self.assertEqual(stages.get_attribute("data-slide"), "0")
            stages.locator("section.slide").wait_for()
            page.locator("#mono").click()
            self.assertEqual(stages.evaluate("e=>getComputedStyle(e).filter"), "grayscale(1)")
            page.select_option("#focus", "evidence")
            self.assertEqual(stages.get_attribute("data-slide"), str(first["roles"].index("evidence")))
            page.locator(".open").first.click()
            self.assertEqual(page.locator(".page-item").count(), 8)
            self.assertEqual(page.locator("#pptx").get_attribute("href"), first["pptx"])

            def download(button):
                with page.expect_download() as saved:
                    page.locator(button).click()
                return saved.value.path().read_text(encoding="utf-8")

            self.assertEqual(download("#download"), gallery.generate_html_deck(create_presentation(brief)))
            self.assertEqual(json.loads(download("#recipe")), brief)
            self.assertTrue(page.locator("#dump").is_hidden())
            page.locator('[data-rating="ready"]').click()
            page.locator('[data-rating="minor"]').click()
            self.assertEqual(json.loads(download("#dump")), {
                "version": "0.5", "kind": "gallery", "ratings": [{"id": first["id"], "rating": "小改后用"}]
            })
            page.locator('[data-rating="minor"]').click()
            self.assertTrue(page.locator("#dump").is_hidden())
            page.set_viewport_size(dict(width=320, height=760))
            page.locator("#reuse").click()
            self.assertEqual(json.loads(download("#blank")), first["blank"])
            self.assertIn(first["style_code"], page.locator("#prompt").inner_text())
            self.assertIn(".blank.json", page.locator("#blank-command").inner_text())
            page.locator("#usage summary").click()
            self.assertIn(first["scenario_id"], page.locator("#command").inner_text())
            self.assertIn("--direction classic", page.locator("#command").inner_text())
            self.assertIn("--medium " + first["blank"]["medium"], page.locator("#command").inner_text())
            self.assertTrue(page.locator("#content").evaluate("e=>e.scrollWidth<=e.clientWidth"))
            page.locator("#toggle-view").click()
            page.keyboard.press("End")
            self.assertEqual(page.locator("#counter").inner_text(), "8 / 8")
            page.keyboard.press("Escape")
            page.keyboard.press("Escape")
            self.assertTrue(page.locator("#viewer").is_hidden())
            self.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            self.assertFalse(errors)
            browser.close()
