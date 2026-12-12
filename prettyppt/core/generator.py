"""
Multi-Format Generator for PrettyPPT.

Generates:
1. High-fidelity, bespoke, interactive HTML presentations with authentic aesthetic
   layouts for all 26 styles across all slides, responsive scaling, full-screen mode,
   keyboard navigation, and print/PDF support. 100% offline, zero remote dependencies.
2. Native Microsoft PowerPoint (.pptx) widescreen presentations via python-pptx with
   native editable charts, tables, shapes, and speaker notes.
"""

import base64
import html
import io
import os
import re
from pathlib import Path
from typing import Optional, Dict, Any, List

from prettyppt.core.models import Presentation, Slide, Theme
from prettyppt.core.layout import WIDTH, HEIGHT, compose, wrap_text, LayoutError, readable_color, units
from prettyppt.core.content_html import is_showcase, CSS, FIT_SCRIPT


def _image_mime(image):
    # Python 3.8's system MIME database may omit WebP on Linux.
    mime = {"PNG": "image/png", "JPEG": "image/jpeg", "GIF": "image/gif",
            "WEBP": "image/webp"}.get(image.format)
    if not mime:
        raise ValueError("Use a local PNG, JPEG, GIF or WebP image")
    return mime


def _image_data(path):
    from PIL import Image
    source = Path(path).expanduser()
    if not source.is_file():
        raise ValueError("Image file does not exist: " + str(source))
    data = source.read_bytes()
    with Image.open(io.BytesIO(data)) as image:
        mime = _image_mime(image)
    return "data:%s;base64,%s" % (mime, base64.b64encode(data).decode("ascii"))


def _table_cells(data, width, height):
    if not isinstance(data, dict) or not data.get("headers") or not data.get("rows"):
        raise LayoutError("Table requires headers and data rows")
    rows = [data["headers"]] + data["rows"]
    if any(len(row) != len(data["headers"]) for row in rows):
        raise LayoutError("Table rows must match the header width")
    col_w, row_h = width / len(data["headers"]), height / len(rows)
    result = []
    for row in rows:
        cells = ["\n".join(wrap_text(str(value), (col_w - 26) / (23 * 1.04))) for value in row]
        if any(len(cell.split("\n")) * 32.66 > row_h - 16 for cell in cells):
            raise LayoutError("Table cell does not fit; shorten text or split the table")
        result.append(cells)
    return result


def _chart_svg(data, width, height, theme):
    """Render real values, reserving space for labels even on mixed-sign axes."""
    from .native import chart_colors, native_ink

    ink, colors = native_ink(theme), chart_colors(theme)
    categories, series = data["categories"], data["series"]
    n, count = len(categories), len(series)
    kind = data.get("kind", "bar")
    numbers = [v for item in series for v in item["values"]]
    low, high = min(0, min(numbers)), max(0, max(numbers))
    if high == low:
        high = low + 1
    # Draw at a consistent resolution. The SVG scales with its viewport,
    # including very small charts placed by a free-layout brief.
    w, h = 1230, max(430, n * count * 18 + 90) if kind == "bar" else 430
    title = html.escape(str(data.get("title") or "数据图表"))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
             f'width="{width}" height="{height}" font-family="Arial, sans-serif" role="img" aria-label="{title}">']

    def label(x, y, value, limit, size=18, anchor="start", color=ink):
        text = str(value)
        # SVG does not wrap by default. A bounded textLength keeps the whole
        # label visible, rather than hiding digits or overlapping its neighbour.
        fit = ""
        if units(text) * size * 1.1 > limit:
            fit = f' textLength="{limit}" lengthAdjust="spacingAndGlyphs"'
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                     f'text-anchor="{anchor}"{fit}>{html.escape(text)}</text>')

    def rect(x, y, dx, dy, color):
        parts.append(f'<rect x="{x}" y="{y}" width="{dx}" height="{dy}" fill="{color}"/>')

    unit = " (" + data["unit"] + ")" if data.get("unit") else ""
    for i, item in enumerate(series):
        x = 12 + i * w / count
        rect(x, 10, 17, 17, colors[i])
        label(x + 28, 25, item["name"] + unit, w / count - 55)

    top = 56
    if kind == "bar":
        caption = min(360, max(100, max(units(c) for c in categories) * 20 + 20))
        space = min(190, max(45, max(units(str(v)) for v in numbers) * 18 + 15))
        left = caption + (space if low < 0 else 0)
        plot_w = w - left - space
        slot = (h - top - 10) / n
        bar_h = min(30, slot * .9 / count)
        zero = left - low / (high - low) * plot_w
        rect(zero, top, 1, n * slot, ink)
        for j, cat in enumerate(categories):
            center = top + (j + .5) * slot
            label(caption - 14, center + 6, cat, caption - 24, anchor="end")
            for i, item in enumerate(series):
                value = item["values"][j]
                end = left + (value - low) / (high - low) * plot_w
                y = center + (i - count / 2) * bar_h
                rect(min(zero, end), y, abs(end - zero), bar_h - 2, colors[i])
                label(end + (6 if value >= 0 else -6), y + bar_h / 2 + 4, value,
                      space - 10, min(17, bar_h * .78), "start" if value >= 0 else "end")
    else:
        # Dense or overlapping series use aligned rows below the plot. A
        # label at each point would hide equal-valued or closely spaced data.
        tabular = count > 1
        left = 40 if tabular else 10
        plot_h = h - top - 65 - (26 * count if tabular else 0)
        slot = (w - left - 10) / n
        bottom = top + plot_h
        def cy(value):
            return top + (high - value) / (high - low) * plot_h
        rect(left, cy(0), slot * n, 1, ink)
        for j, cat in enumerate(categories):
            x = left + (j + .5) * slot
            label(x, bottom + 40, cat, slot - 10, anchor="middle")
        for i, item in enumerate(series):
            points = []
            if tabular:
                rect(12, bottom + 54 + 26*i, 15, 15, colors[i])
            for j, value in enumerate(item["values"]):
                x = left + (j + .5) * slot
                if kind == "column":
                    bar_w = min(80, slot * .75 / count)
                    rect(x + (i - count / 2) * bar_w + 1, min(cy(0), cy(value)),
                         bar_w - 2, abs(cy(0) - cy(value)), colors[i])
                else:
                    points.append(f"{x},{cy(value)}")
                    parts.append(f'<circle cx="{x}" cy="{cy(value)}" r="5" fill="{colors[i]}"/>')
                y = bottom + 68 + 26*i if tabular else cy(value) + (-10 if value >= 0 else 19)
                label(x, y, value, slot - 10, 17, "middle")
            if kind == "line":
                parts.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{colors[i]}" stroke-width="3"/>')
    parts.append('</svg>')
    return "".join(parts)


def _html_node(node, theme):
    esc = lambda s: html.escape(str(s), quote=True)
    position = "position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;" % tuple(node[k] for k in ("x", "y", "w", "h"))
    kind = node["kind"]
    if node.get("rotation"):
        position += "transform:rotate(%sdeg);" % node["rotation"]
    if kind == "ellipse":
        position += "border-radius:50%;"
    if kind == "text":
        style = position + "font-size:%spx;line-height:%spx;color:%s;font-weight:%s;text-align:%s;font-family:'%s','Noto Sans CJK SC',sans-serif;white-space:pre;" % (node["size"], node["line_height"], node["color"], 700 if node["bold"] else 400, node["align"], node["font"])
        return '<div class="text" data-role="%s" style="%s">%s</div>' % (esc(node.get("role", "body")), esc(style), html.escape(str(node["text"])))
    if kind in ("line", "rect", "ellipse"):
        return '<div aria-hidden="true" style="%sbackground:%s"></div>' % (position, esc(node["color"]))
    if kind == "image":
        return '<img alt="%s" style="%sobject-fit:%s" src="%s">' % (esc(node.get("alt", "用户提供的图片")), position, "cover" if node.get("crop") else "contain", _image_data(node["path"]))
    if kind == "table":
        rows = _table_cells(node["data"], node["w"], node["h"])
        table = '<table style="%sborder-collapse:collapse;table-layout:fixed;font-size:23px;color:%s">' % (position, readable_color(theme.text_color, theme.bg_color))
        for i, row in enumerate(rows):
            table += '<tr style="height:%spx">' % (node["h"] / len(rows))
            for value in row:
                tag = "th" if i == 0 else "td"
                table += '<%s style="text-align:left;vertical-align:middle;padding:8px 13px;white-space:pre;border-bottom:1px solid %s;line-height:32.66px">%s</%s>' % (tag, theme.accent_color, html.escape(str(value)), tag)
            table += '</tr>'
        return table + '</table>'
    if kind == "chart":
        return '<div style="%s">%s</div>' % (position, _chart_svg(node["data"], node["w"], node["h"], theme))
    raise ValueError("Unsupported element: " + str(kind))


from prettyppt.core.render16 import render_bespoke_slide as _render_16


def _render_bespoke_slide(style_id: str, idx: int, total: int, pres: Presentation, s: Slide, nodes: list) -> str:
    """Render a 16:9 slide with the selected style and supplied content."""
    return _render_16(style_id, idx, total, pres, s, _chart_svg, _image_data)



def generate_html_deck(pres: Presentation) -> str:
    """
    Renders a standalone interactive HTML presentation with bespoke multi-slide aesthetic engine.
    - 100% offline, zero remote dependencies (no gstatic.com, no http scripts).
    - Checks theme colors and table cells for overflow/security, raising LayoutError when required.
    - Preserves all user-provided facts and markdown source strings.
    """
    theme = pres.theme
    if not pres.slides:
        raise LayoutError("A presentation must contain at least one slide")
    use_content_styles = pres.mode != "free" and not pres.decisions.get("direction") and not pres.decisions.get("edition") and not is_showcase(pres)

    # Validate source data and native layout capacity. The separate HTML layout
    # also needs browser rendering checks before delivery.
    composed_nodes_per_slide = []
    for i, slide in enumerate(pres.slides):
        nodes = compose(pres, slide, i)
        # Check table overflow if table exists
        for node in nodes:
            if node["kind"] == "table":
                _table_cells(node["data"], node["w"], node["h"])
        composed_nodes_per_slide.append(nodes)

    # Step 2: Render each slide with authentic bespoke styling
    slides_rendered = []
    total_slides = len(pres.slides)

    for i, slide in enumerate(pres.slides):
        is_active = "active" if i == 0 else ""
        nodes = composed_nodes_per_slide[i]

        # Free composition must honour the requested coordinates and colours.
        if pres.mode == "free" or slide.layout == "custom" or slide.elements or "variation" in slide.art:
            from dataclasses import replace
            page_theme = replace(theme, bg_color=slide.background or theme.bg_color)
            content = "".join(_html_node(n, page_theme) for n in nodes)
            slide_html = f"""
            <section class="slide {is_active}" id="slide-{i}" data-index="{i}" data-layout="{html.escape(slide.layout or '')}" aria-label="{html.escape(slide.title, quote=True)}" style="width:1440px;height:810px;position:absolute;left:0;top:0;background:{page_theme.bg_color};overflow:hidden;">
              {content}
            </section>
            """
        else:
            slide_inner = _render_bespoke_slide(pres.style_id, i, total_slides, pres, slide, nodes)
            slide_html = f"""
            <section class="slide {is_active}" id="slide-{i}" data-index="{i}" data-layout="{html.escape(slide.layout or '')}" aria-label="{html.escape(slide.title, quote=True)}" style="width:1440px;height:810px;position:absolute;left:0;top:0;overflow:hidden;">
              {slide_inner}
            </section>
            """
        slides_rendered.append(slide_html)

    all_slides = "".join(slides_rendered)
    title = html.escape(pres.title)
    theme_name = html.escape(theme.name_zh if theme else "经典")

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#17191c;font-family:'PingFang SC',-apple-system,sans-serif}}
main{{height:calc(100vh - 58px);display:flex;align-items:center;justify-content:center;overflow:hidden}}
body.embed main{{height:100vh;width:100vw}}
body.embed nav{{display:none!important}}
body.embed .slide{{border-radius:0;box-shadow:none}}
.viewport{{position:relative;width:1440px;height:810px}}
.slide{{width:1440px;height:810px;position:absolute;left:0;top:0;transform-origin:top left;display:none;overflow:hidden;border-radius:6px;box-shadow:0 20px 50px rgba(0,0,0,.4)}}
.slide.active{{display:block}}
nav{{height:58px;display:flex;gap:18px;align-items:center;justify-content:center;color:#ddd;font-size:14px;background:#111113;border-top:1px solid #27272A}}
button{{background:#30343a;border:1px solid #555;color:white;padding:7px 14px;border-radius:5px;cursor:pointer}}
button:focus-visible{{outline:3px solid #80baff}}
button:disabled{{opacity:0.4;cursor:not-allowed}}
#theme{{max-width:30vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#A1A1AA}}
.text{{margin:0;padding:0}}
svg{{width:100%;height:100%}}
{CSS if use_content_styles else ""}
@media (max-width:640px){{
  #theme{{display:none}}
  nav{{gap:7px;font-size:12px}}
  button{{padding:7px;font-size:12px}}
}}
@media (max-width:320px){{#print{{display:none}}}}
@page{{size:1440px 810px;margin:0}}
@media print{{
  body{{background:white}}
  main{{display:block;height:auto;overflow:visible}}
  .viewport{{width:auto!important;height:auto!important}}
  .slide{{display:block!important;position:relative!important;transform:none!important;break-after:page;page-break-after:always;box-shadow:none;border-radius:0;margin-bottom:0}}
  .slide:last-child{{break-after:auto}}
  nav{{display:none}}
  *{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
}}
</style>
</head>
<body>
<main>
  <div class="viewport">
    {all_slides}
  </div>
</main>
<nav aria-label="演示控制">
  <button id="prev">上一页</button>
  <span id="counter" aria-live="polite">1 / {total_slides}</span>
  <button id="next">下一页</button>
  <button id="full">全屏</button>
  <button id="print">导出 PDF</button>
  <span id="theme">{theme_name}</span>
</nav>
<script>
const slides=[...document.querySelectorAll('.slide')];
{FIT_SCRIPT if use_content_styles else ""}
let current=0;
function show(i){{
  current=Math.max(0,Math.min(i,slides.length-1));
  slides.forEach((s,n)=>s.classList.toggle('active',n===current));
  document.querySelector('#counter').textContent=(current+1)+' / '+slides.length;
  document.querySelector('#prev').disabled=current===0;
  document.querySelector('#next').disabled=current===slides.length-1;
}}
function fit(){{
  const isEmbed=document.body.classList.contains('embed');
  const w=document.documentElement.clientWidth||innerWidth||1440;
  const h=document.documentElement.clientHeight||innerHeight||810;
  const scale=isEmbed?Math.max(0.05,Math.min(w/1440,h/810)):Math.max(0.05,Math.min((w-24)/1440,(h-82)/810));
  const v=document.querySelector('.viewport');
  v.style.width=(1440*scale)+'px';
  v.style.height=(810*scale)+'px';
  slides.forEach(s=>s.style.transform='scale('+scale+')');
}}
document.querySelector('#prev').onclick=()=>show(current-1);
document.querySelector('#next').onclick=()=>show(current+1);
document.querySelector('#print').onclick=()=>print();
const full=document.querySelector('#full');
full.hidden=!document.fullscreenEnabled;
full.onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
document.addEventListener('fullscreenchange',()=>{{full.textContent=document.fullscreenElement?'退出全屏':'全屏';fit()}});
let touch=null;
const surface=document.querySelector('main');
surface.addEventListener('touchstart',e=>{{touch=e.touches.length===1?e.touches[0]:null}},{{passive:true}});
surface.addEventListener('touchend',e=>{{
  if(!touch || !e.changedTouches.length)return;
  const dx=e.changedTouches[0].clientX-touch.clientX,dy=e.changedTouches[0].clientY-touch.clientY;
  if(Math.abs(dx)>Math.max(40,Math.abs(dy)*1.5))show(current+(dx<0?1:-1));
  touch=null;
}},{{passive:true}});
document.addEventListener('keydown',e=>{{
  if(e.altKey||e.ctrlKey||e.metaKey||e.key===' '&&e.target.tagName==='BUTTON')return;
  if(e.key==='Home'){{e.preventDefault();show(0)}}
  if(e.key==='End'){{e.preventDefault();show(slides.length-1)}}
  if(['ArrowRight','PageDown',' '].includes(e.key)){{e.preventDefault();show(current+1)}}
  if(['ArrowLeft','PageUp'].includes(e.key)){{e.preventDefault();show(current-1)}}
}});
addEventListener('resize',fit);
if(typeof ResizeObserver!=='undefined')new ResizeObserver(fit).observe(document.documentElement);
show(0);
fit();
</script>
</body>
</html>
"""


def generate_pptx_deck(pres: Presentation, output_path: str) -> bool:
    """Exports native Microsoft PowerPoint (.pptx) file using python-pptx with editable shapes, charts, and tables."""
    try:
        from pptx import Presentation as PptxPresentation
        from pptx.util import Inches, Pt
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
        from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION
        from pptx.chart.data import CategoryChartData
        from pptx.oxml.xmlchemy import OxmlElement
        from pptx.oxml.ns import qn
        from PIL import Image
        from .layout import mix_color, readable_color
        from .native import native_nodes, native_ink, chart_colors

        rgb = lambda value: RGBColor.from_string(value.lstrip('#'))
        px = lambda value: Inches(value / 108)

        def east_asian_font(paragraph, font):
            for run in paragraph.runs:
                rpr = run._r.get_or_add_rPr()
                ea = OxmlElement('a:ea')
                ea.set('typeface', font)
                rpr.append(ea)

        if not pres.slides or pres.theme is None:
            raise LayoutError("PowerPoint export requires slides and a theme")
        prs = PptxPresentation()
        prs.core_properties.title = pres.title[:255]
        prs.core_properties.author = (pres.author or "")[:255]
        prs.slide_width, prs.slide_height = px(WIDTH), px(HEIGHT)

        for i, source in enumerate(pres.slides):
            nodes = native_nodes(pres, source, compose(pres, source, i))
            free = pres.mode == "free" or source.layout == "custom"
            from dataclasses import replace
            page_theme = replace(pres.theme, bg_color=source.background or pres.theme.bg_color)
            ink = native_ink(page_theme)
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            slide.background.fill.solid()
            slide.background.fill.fore_color.rgb = rgb(page_theme.bg_color)

            for node in nodes:
                x, y, w, h = [px(node[k]) for k in ('x', 'y', 'w', 'h')]
                kind = node['kind']
                if kind == 'text':
                    box = slide.shapes.add_textbox(x, y, w, h)
                    box.rotation = node.get("rotation", 0)
                    tf = box.text_frame
                    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                    tf.word_wrap = False
                    tf.auto_size = MSO_AUTO_SIZE.NONE
                    tf.vertical_anchor = MSO_ANCHOR.TOP
                    for number, line in enumerate(node['text'].split('\n')):
                        p = tf.paragraphs[0] if number == 0 else tf.add_paragraph()
                        p.text = line
                        p.font.name = node['font']
                        p.font.size = Pt(node['size'] * 2 / 3)
                        p.font.bold = node['bold']
                        p.font.color.rgb = rgb(node['color'])
                        p.line_spacing = Pt(node['line_height'] * 2 / 3)
                        p.space_before = p.space_after = Pt(0)
                        p.alignment = {'left': PP_ALIGN.LEFT, 'right': PP_ALIGN.RIGHT, 'center': PP_ALIGN.CENTER}[node['align']]
                        east_asian_font(p, node['font'])
                elif kind in ('line', 'rect', 'ellipse'):
                    shape_type = MSO_SHAPE.OVAL if kind == 'ellipse' else MSO_SHAPE.RECTANGLE
                    shape = slide.shapes.add_shape(shape_type, x, y, w, h)
                    shape.rotation = node.get("rotation", 0)
                    shape.fill.solid()
                    shape.fill.fore_color.rgb = rgb(node['color'])
                    shape.line.fill.background()
                    shape._element.spPr.append(OxmlElement('a:effectLst'))
                    for effect in shape._element.xpath('.//a:effectRef'):
                        effect.set('idx', '0')
                elif kind == 'image':
                    source_path = str(Path(node['path']).expanduser())
                    with Image.open(source_path) as image:
                        _image_mime(image)
                        iw, ih = image.size
                        if image.format == 'WEBP':
                            picture_source = io.BytesIO()
                            image.convert('RGBA').save(picture_source, format='PNG')
                            picture_source.seek(0)
                        else:
                            picture_source = source_path
                    if node.get('crop'):
                        picture = slide.shapes.add_picture(picture_source, x, y, width=w, height=h)
                        ratio = max(w / iw, h / ih)
                        picture.crop_left = picture.crop_right = max(0, (1 - w / (iw * ratio)) / 2)
                        picture.crop_top = picture.crop_bottom = max(0, (1 - h / (ih * ratio)) / 2)
                    else:
                        ratio = min(w / iw, h / ih)
                        pw, ph = int(iw * ratio), int(ih * ratio)
                        picture = slide.shapes.add_picture(picture_source, int(x + (w - pw) / 2), int(y + (h - ph) / 2), width=pw, height=ph)
                    picture.rotation = node.get("rotation", 0)
                    if node.get("alt"):
                        picture._element.nvPicPr.cNvPr.set("descr", str(node["alt"]))
                elif kind == 'table':
                    rows = _table_cells(node['data'], node['w'], node['h'])
                    table = slide.shapes.add_table(len(rows), len(rows[0]), x, y, w, h).table
                    table.first_row = table.horz_banding = False
                    for r, values in enumerate(rows):
                        for col, value in enumerate(values):
                            cell = table.cell(r, col)
                            cell.text = value
                            cell.margin_left = cell.margin_right = px(13)
                            cell.margin_top = cell.margin_bottom = px(8)
                            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                            cell.fill.solid()
                            surface = page_theme.bg_color
                            if not free:
                                if r == 0:
                                    surface = pres.theme.accent_color
                                elif r % 2 == 0:
                                    surface = mix_color(surface, pres.theme.accent_color, .08)
                            cell.fill.fore_color.rgb = rgb(surface)
                            cell_ink = ink if free else readable_color(ink, surface)
                            cell.text_frame.word_wrap = False
                            for p in cell.text_frame.paragraphs:
                                p.font.name = 'PingFang SC'
                                p.font.size = Pt(23 * 2 / 3)
                                p.font.bold = (r == 0)
                                p.font.color.rgb = rgb(cell_ink)
                                p.line_spacing = Pt(32.66 * 2 / 3)
                                p.space_before = p.space_after = Pt(0)
                                east_asian_font(p, "PingFang SC")
                elif kind == 'chart':
                    data = node['data']
                    chart_data = CategoryChartData()
                    chart_data.categories = data['categories']
                    for series in data['series']:
                        chart_data.add_series(series['name'], series['values'])
                    chart_type = {'bar': XL_CHART_TYPE.BAR_CLUSTERED, 'column': XL_CHART_TYPE.COLUMN_CLUSTERED, 'line': XL_CHART_TYPE.LINE_MARKERS}[data.get('kind', 'bar')]
                    chart = slide.shapes.add_chart(chart_type, x, y, w, h, chart_data).chart
                    chart.has_title = False
                    deleted = chart._chartSpace.chart.find(qn('c:autoTitleDeleted'))
                    if deleted is None:
                        deleted = OxmlElement('c:autoTitleDeleted')
                        chart._chartSpace.chart.insert(0, deleted)
                    deleted.set('val', '1')
                    chart.has_legend = True
                    chart.legend.position = XL_LEGEND_POSITION.TOP
                    chart.legend.font.name = 'PingFang SC'
                    chart.legend.font.size = Pt(14)
                    chart.legend.font.color.rgb = rgb(ink)
                    for axis in (chart.category_axis, chart.value_axis):
                        axis.tick_labels.font.name = 'PingFang SC'
                        axis.tick_labels.font.size = Pt(13)
                        axis.tick_labels.font.color.rgb = rgb(ink)
                    chart.value_axis.has_major_gridlines = False
                    nums = [v for s in data['series'] for v in s['values']]
                    # Leave room for outside labels on both sides of zero.
                    low, high = min(0, min(nums)), max(0, max(nums))
                    margin = (high - low) * .15
                    chart.value_axis.minimum_scale = low - margin if low < 0 else 0
                    chart.value_axis.maximum_scale = high + margin if high > 0 else (1 if low == 0 else 0)
                    chart.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
                    palette = ([pres.theme.accent_color, pres.theme.secondary_accent, ink]
                               if free else chart_colors(pres.theme))
                    for j, series in enumerate(chart.series):
                        color = palette[j % len(palette)]
                        if data.get('kind') == 'line':
                            series.format.line.color.rgb = rgb(color)
                            series.marker.format.fill.solid()
                            series.marker.format.fill.fore_color.rgb = rgb(color)
                            series.marker.format.line.color.rgb = rgb(color)
                        else:
                            series.format.fill.solid()
                            series.format.fill.fore_color.rgb = rgb(color)
                    chart.plots[0].has_data_labels = True
                    labels = chart.plots[0].data_labels
                    labels.font.name = 'PingFang SC'
                    labels.font.size = Pt(11)
                    labels.font.color.rgb = rgb(ink)
                    labels.show_value = True
                    labels.position = (XL_LABEL_POSITION.ABOVE if data.get('kind') == 'line'
                                       else XL_LABEL_POSITION.OUTSIDE_END)
                    if data.get('unit'):
                        chart.value_axis.has_title = True
                        chart.value_axis.axis_title.text_frame.text = data['unit']
                        for p in chart.value_axis.axis_title.text_frame.paragraphs:
                            p.font.name = 'PingFang SC'
                            p.font.size = Pt(13)
                            p.font.color.rgb = rgb(ink)
                else:
                    raise ValueError('Unsupported element: ' + str(kind))

            note = source.notes or ""
            if source.sources:
                note += '\n\n资料来源\n' + '\n'.join(source.sources)
            if pres.is_demo:
                note += '\n模板演示，内容与数据为虚构占位。'
            if note.strip():
                slide.notes_slide.notes_text_frame.text = note.strip()

        prs.save(str(output_path))
        return True
    except ImportError as exc:
        raise ImportError('PPTX export requires python-pptx and Pillow. Install PrettyPPT with its dependencies.') from exc
