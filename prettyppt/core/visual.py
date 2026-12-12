"""Optional, image-based PowerPoint export for the HTML presentation design."""
from contextlib import contextmanager
from io import BytesIO
from pathlib import Path

from .generator import generate_html_deck
from .content_html import FIT_SCRIPT
from .layout import WIDTH, HEIGHT


@contextmanager
def slide_browser():
    """Use local Chrome or Playwright Chromium. Do not install or fetch a browser."""
    try:
        from playwright.sync_api import sync_playwright, Error
    except ImportError as exc:
        raise ImportError("放映版需要 Playwright。请运行 python -m pip install playwright") from exc
    with sync_playwright() as driver:
        options = {} if Path(driver.chromium.executable_path).is_file() else {"channel": "chrome"}
        try:
            browser = driver.chromium.launch(headless=True, **options)
        except Error as exc:
            raise ValueError("未能启动浏览器。请安装 Chrome 或运行 python -m playwright install chromium") from exc
        try:
            # No external requests or document scripts are needed to capture the slides.
            page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT},
                                    device_scale_factor=1920 / WIDTH, java_script_enabled=False,
                                    offline=True, reduced_motion="reduce")
            yield page
        except Error as exc:
            raise ValueError("放映版渲染失败: " + str(exc)) from exc
        finally:
            browser.close()


def slide_images(deck, page):
    """Yield one 1920×1080 PNG for each slide, without navigation or rounded corners."""
    html = generate_html_deck(deck).replace("<body>", '<body class="embed">', 1)
    page.set_content(html, wait_until="load")
    # Execute only our fixed layout helper, never script supplied in a deck.
    if page.locator(".pp-fit").count():
        page.evaluate("() => { const slides = document.querySelectorAll('section.slide'); " + FIT_SCRIPT + " }")
    if page.evaluate("() => Array.from(document.images).some(i => !i.complete || !i.naturalWidth)"):
        raise ValueError("放映版包含无法加载的图片")
    for i in range(len(deck.slides)):
        page.evaluate("""i => {
            const slides = document.querySelectorAll('.viewport > section.slide');
            if (!slides[i]) throw Error('Missing slide ' + i);
            slides.forEach((s,j) => s.classList.toggle('active', j === i));
        }""", i)
        yield page.screenshot(type="png", animations="disabled")


def generate_visual_pptx(deck, output_path, *, page=None):
    """Export fixed-layout slides alongside, never in place of, the editable deck."""
    from pptx import Presentation
    from pptx.util import Inches

    if page is None:
        with slide_browser() as browser_page:
            return generate_visual_pptx(deck, output_path, page=browser_page)
    presentation = Presentation()
    presentation.slide_width = Inches(40 / 3)
    presentation.slide_height = Inches(7.5)
    presentation.core_properties.title = deck.title
    presentation.core_properties.author = deck.author or "PrettyPPT"
    for source, png in zip(deck.slides, slide_images(deck, page)):
        slide = presentation.slides.add_slide(presentation.slide_layouts[6])
        picture = slide.shapes.add_picture(BytesIO(png), 0, 0, width=presentation.slide_width,
                                           height=presentation.slide_height)
        picture.name = source.title
        notes = [source.title, source.notes, *source.sources]
        if deck.is_demo:
            notes.append("演示示例 · 内容与数据为虚构占位")
        slide.notes_slide.notes_text_frame.text = "\n".join(v for v in notes if v)
    if not presentation.slides or len(presentation.slides) != len(deck.slides):
        raise ValueError("放映版缺页，未写入文件")
    presentation.save(str(output_path))
    return True
