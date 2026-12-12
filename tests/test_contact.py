"""The review wall keeps real decks intact and user-supplied text inert."""
import json
import os
import shlex
import tempfile
import unittest
from pathlib import Path

from prettyppt import create_presentation, generate_html_deck
from prettyppt.core.contact import build_contact


def sample(cover=True, direction="spatial"):
    deck = create_presentation({
        "title": "夜场试营",
        "cover": cover,
        "sections": [
            {"title": "收摊", "body": "最后一位顾客离开。", "notes": "私人备注"},
            {"title": "再看出口", "body": "还有一辆车。"},
        ],
    }, direction=direction)
    if direction != "classic":
        deck.decisions["direction"].update(
            warnings=["检查原始记录"],
            pages=[dict(layout="时间线", intent="比较前后", image="用同一机位的照片。",
                        warnings=["确认拍摄时间"]) for _ in deck.slides],
        )
    return deck


def payload(page):
    marker = "const bundle="
    return json.JSONDecoder().raw_decode(page, page.index(marker) + len(marker))[0]


class ContactTest(unittest.TestCase):
    def test_real_decks_and_guidance(self):
        first, other = sample(), sample(False, "classic")
        related = {"title": "同稿六种排版", "url": "directions.html"}
        doc = build_contact([first, other], [{"pptx": "samples/first.pptx"}, {}],
                            "https://example.org/classic/", related)
        data = payload(doc)
        self.assertEqual(data["gallery"], "https://example.org/classic/")
        self.assertEqual(data["related"], related)
        a, b = data["records"]
        self.assertTrue(a["cover"])
        self.assertFalse(b["cover"])
        self.assertEqual(a["links"], {"pptx": "samples/first.pptx"})
        self.assertEqual(a["pages"], [dict(g, title=s.title) for g, s in zip(
            first.decisions["direction"]["pages"], first.slides)])
        edition = other.decisions["edition"]
        self.assertEqual(b["name"], edition["name"])
        self.assertEqual(b["description"], edition["description"])
        for page, guide in zip(b["pages"], edition["pages"]):
            self.assertEqual(page["layout"], guide["layout"])
            self.assertEqual(page["image"], guide["image"])
            self.assertEqual(page["warnings"], guide["warnings"])
            self.assertEqual(page["intent"], guide["intent"] if guide["intent"] != page["title"] else "")
        self.assertNotIn("私人备注", doc)

    def test_review_command_reapplies_the_selected_layout_and_medium(self):
        from prettyppt.cli import main
        from unittest.mock import patch
        brief = dict(title="现场试用", direction="cinema", medium="reading",
                     sections=[dict(title="排队", body="记录等候时间。")])
        named = create_presentation(brief, style_id="C4", direction="classic",
                                    scenario_id="training_deck", medium="video")
        tinted = create_presentation(brief, style_id="C8", direction="atlas", medium="stage")
        for deck in (named, tinted):
            entry = payload(build_contact([deck]))["records"][0]
            args = shlex.split(entry["command"])
            self.assertEqual(args[0], "prettyppt")
            with patch("prettyppt.cli.cmd_generate") as run:
                main(args[1:])
            options = run.call_args[0][0]
            self.assertTrue(options.review)
            replay = create_presentation(brief, scenario_id=options.scenario, style_id=options.style,
                                         direction=options.direction, medium=options.medium)
            self.assertEqual(generate_html_deck(replay), generate_html_deck(deck))

    def test_deduplicate_images_and_reconstruct_exact_original_html(self):
        path = Path(__file__).resolve().parents[1] / "prettyppt" / "assets" / "ink.jpg"
        scene = {"title": "远山", "image_url": str(path)}
        deck = create_presentation({"title": "图录", "sections": [scene, scene],
                                    "cover": False, "mode": "free"})
        hostile = '</script><script>alert("!" + window.name)</script>'
        deck.title = hostile
        deck.decisions["direction"] = {"name": hostile}
        doc = build_contact([deck, deck])
        self.assertEqual(doc.count("</script>"), 1)
        self.assertNotIn(hostile, doc)
        self.assertNotIn(str(path), doc)
        data = payload(doc)
        self.assertEqual(len(data["photos"]), 1)
        self.assertEqual(data["records"][0]["name"], hostile)
        for record in data["records"]:
            html = "".join(data["photos"][v] if isinstance(v, int) else v
                           for v in record["parts"])
            self.assertEqual(html, generate_html_deck(deck))

    def test_reject_unsafe_links_and_mismatched_inputs(self):
        deck = sample()
        with self.assertRaises(ValueError):
            build_contact([])
        with self.assertRaises(ValueError):
            build_contact([deck], [])
        with self.assertRaises(ValueError):
            build_contact([deck], related={"title": "非法链接", "url": "javascript:alert(1)"})
        for invalid in ("javascript:alert(1)", "file:///tmp/news", "//example.org",
                        "/outside", "https:missing-host", "http://example.org",
                        "https://user@example.org", "folder/../private",
                        "a/%2e%2e/b", "a\\b", "java\nscript:alert(0)"):
            with self.subTest(url=invalid):
                with self.assertRaises(ValueError):
                    build_contact([deck], [{"brief": invalid}])
                with self.assertRaises(ValueError):
                    build_contact([deck], gallery_url=invalid)

    @unittest.skipUnless(os.environ.get("PRETTYPPT_BROWSER_TESTS") == "1",
                         "Set PRETTYPPT_BROWSER_TESTS=1 to check the review UI")
    def test_offline_navigation_mobile_and_projection(self):
        from playwright.sync_api import sync_playwright
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            target = Path(tmp) / "index.html"
            named = sample(direction="classic")
            target.write_text(build_contact([named, sample()], [{"brief": "talk.deck.json"}, {}]),
                              encoding="utf-8")
            options = {} if Path(pw.chromium.executable_path).is_file() else {"channel": "chrome"}
            browser = pw.chromium.launch(**options)
            page = browser.new_page(offline=True, viewport=dict(width=1280, height=800))
            page.set_default_timeout(15000)
            errors = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto(target.as_uri())
            self.assertEqual(page.locator("#wall button").count(), 2)
            self.assertIn("--direction classic", page.locator("#command").inner_text())
            self.assertIn("render", page.locator("#source-note").inner_text())
            page.locator("#delivery summary").click()
            page.select_option("#usability", "minor")
            page.select_option("#satisfied", "no")
            with page.expect_download() as result:
                page.locator("#feedback button").click()
            self.assertEqual(json.loads(result.value.path().read_text()), {
                "kind": "delivery", "version": "0.5", "style": named.decisions["edition"]["id"],
                "usability": "minor", "satisfied": False,
            })
            page.locator("#wall button").last.click()
            page.locator("#choices button").last.click()
            self.assertIn("--direction spatial", page.locator("#command").inner_text())
            self.assertTrue(page.locator("#source-note").is_hidden())
            self.assertEqual(page.locator("#wall button").count(), 1)
            self.assertEqual(page.locator("#caption").inner_text(), "再看出口")
            self.assertEqual(page.locator("#image").inner_text(), "用同一机位的照片。")
            self.assertEqual(page.locator("#checkList li").count(), 2)
            page.frame_locator("#wall iframe").locator("#slide-2").wait_for()
            with page.expect_download() as saved:
                page.locator("#links a").click()
            self.assertEqual(saved.value.path().read_text(encoding="utf-8"),
                             generate_html_deck(sample()))
            page.locator("#gray").click()
            self.assertEqual(page.locator("#wall iframe").evaluate(
                "n=>getComputedStyle(n).filter"), "grayscale(1)")
            page.set_viewport_size(dict(width=360, height=740))
            self.assertTrue(page.evaluate("document.body.scrollWidth <= innerWidth"))
            page.locator("#play").click()
            page.keyboard.press("Home")
            page.frame_locator("#projection iframe").locator("#slide-0").wait_for()
            rect = page.locator("#projection button").bounding_box()
            self.assertAlmostEqual(rect["width"] / rect["height"], 16/9, places=2)
            page.keyboard.press("Escape")
            page.locator("#grid").click()
            self.assertEqual(page.locator("#wall button").count(), 3)
            page.locator("#flagged").click()
            self.assertEqual(page.locator("#caption").inner_text(), "收摊")
            self.assertFalse(errors)
            browser.close()
