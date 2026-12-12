"""Named editions. Place the same editable objects on screen and in PowerPoint."""
from pathlib import Path

from .directed_layout import _type, _title, _label, _image, _data, _title_spread, _long_read
from .direction import MEDIA
from .edition_covers import draw_cover
from .edition_evidence import draw_evidence
from .layout import LayoutError, mix_color, readable_color, units
from ..templates.editions import EDITIONS

# Illustration subjects, never a substitute for evidence in user material.
SCENES = {
    "pitch_deck": "多条业务线汇成一条工作流的示意图",
    "annual_review": "傍晚亮起灯的社区生鲜店",
    "product_launch": "金属包耳式耳机的概念样机",
    "research_report": "点群分布概念图，不表示实际观测值",
    "strategy_deck": "俯视远洋货轮与航迹",
    "brand_proposal": "茶杯与山形包装的品牌概念",
    "training_deck": "团队用便签复盘的桌面",
    "business_review": "不同路线汇入同一交付节点的示意图",
    "keynote_speech": "工作台上的城市街区模型",
    "portfolio": "钴蓝色印刷识别系统的概念样张",
}


def configure_edition(deck, brief, medium, code):
    design, t = EDITIONS[code], deck.theme
    if code == "A4":
        t.text_color = "#F1E7CB"
    if code == "A9":
        t.bg_color, t.accent_color, t.mode = "#00653F", "#FFD19E", "dark"
    if code in ("A9", "A10"):
        t.text_color = "#FFFFFF"
    for key in ("text_color", "accent_color", "secondary_accent"):
        setattr(t, key, readable_color(getattr(t, key), t.bg_color))
    info = dict(id=code, name=design.name, description=design.principle,
                medium=medium, medium_name=MEDIA[medium],
                sample_art=deck.is_demo and brief.get("sample_art") is True)
    if brief.get("cover_image"):
        path = Path(brief["cover_image"]).expanduser()
        if not path.is_file():
            raise ValueError("找不到本地封面图片 " + path.name)
        info["cover_image"] = str(path.resolve())
    deck.decisions["edition"] = info


def picture_note(deck, s, nodes, default):
    info = deck.decisions["edition"]
    if s.image_url:
        # Named editions keep a supplied picture intact except for a scene crop.
        if any(n.get("crop") for n in nodes):
            return default.replace("保留全图", "居中满裁")
        return default
    if any(n["kind"] == "image" for n in nodes):
        if s.slide_type == "cover" and info.get("cover_image"):
            return "封面使用本地主图，居中裁切。请检查主体是否完整。"
        return "示例配图为" + SCENES[deck.scenario_id] + "。用于交代场景，请勿当作实拍或实测证据。"
    if not s.art.get("image_role") and not s.art.get("image_brief"):
        if s.slide_type == "closing":
            return "让行动、责任人和时间保持醒目。无需增加背景图片。"
        if s.cards:
            return "用连线或序号交代步骤，操作演示可另附对应截图。" if s.slide_type == "process" else "用原生文字与图形呈现要点。需要实物说明时，可增加一张带图注的细节页。"
    return default


def _rows(c, items, box, mode="line", color=None):
    x, y, w, h = box
    t = c.theme
    mark = color or t.accent_color
    step = h / len(items)
    if mode == "path" and len(items) > 1:
        c.block(x+9, y+step/2, 2, step*(len(items)-1), mark)
    for i, value in enumerate(items):
        top = y+i*step
        space = 43 if mode in ("path", "dash") else 72
        if mode == "path":
            c.payload("ellipse", x, top+step/2-10, 20, 20, color=mark)
        elif mode == "dash":
            c.line(x, top+step/2, 24, mark, 4)
        else:
            c.line(x, top, w, mix_color(t.bg_color, mark, .52), 2)
            _type(c, "%02d" % (i+1), (x, top+3, 65, step-6), 30, minimum=19,
                  color=mark, font="Arial", bold=True, center=True)
        _type(c, value, (x+space, top+3, w-space, step-6), 31, minimum=21,
              color=color, center=True, leading=1.24, font="PingFang SC")


def _columns(c, items, y, h, *, markers=False, center=False):
    w = 1320 / len(items)
    for i, value in enumerate(items):
        x = 78+i*w
        if markers:
            _type(c, str(i+1).zfill(2), (x, y, w-40, 55), 42, font="Georgia",
                  color=c.theme.accent_color, bold=True)
        elif i:
            c.block(x-19, y+7, 2, h-18, c.theme.accent_color)
        offset = 62 if markers else 0
        _type(c, value, (x, y+offset, w-40, h-offset), 33, minimum=21,
              align="center" if center else "left", center=not markers, font="PingFang SC")


def _illustrated(c, s, design, photo, alt, cover=False):
    """Keep text off image pixels, including when the input's brightness is unknown."""
    head = "\n".join(x for x in (s.subtitle, s.body) if x)
    variant = design.photo
    mark = c.theme.accent_color
    if variant in ("left", "bleed") or cover:
        left = variant in ("left", "spread", "inset")
        width = 585 if cover else 515
        x = width+59 if left else 70
        w = 1440-width-125
        box = (0 if left else 1440-width, 0, width, 738)
        _label(c, s, x, 61, w)
        _title(c, s, (x, 141 if cover else 114, w, 339 if cover else 169), 80 if cover else 63, center=True)
        if cover:
            c.line(x, 493, 90, mark, 8)
            _type(c, head, (x, 533, w, 165), 33)
        else:
            _type(c, head, (x, 299, w, 152), 30, minimum=21, center=True)
            _rows(c, s.bullets, (x, 471, w, 245), "dash")
        name = "左幅主图" if left else "右幅主图"
    elif variant == "bauhaus":
        # A photo, a blue square, a red disc and a yellow joining strip share one grid.
        box = (67, 59, 539, 419)
        c.block(67, 478, 539, 24, "#F1C536")
        c.payload("ellipse", 67, 541, 155, 155, color="#CC3520")
        c.block(249, 541, 357, 155, "#1746AD")
        _label(c, s, 674, 61, 674)
        _title(c, s, (670, 119, 683, 172), 67, center=True)
        _type(c, head, (674, 304, 681, 150), 29, center=True, minimum=21)
        _rows(c, s.bullets, (674, 464, 685, 246), "dash")
        name = "原色构成与图版"
    elif variant in ("album", "signal"):
        album = variant == "album"
        x, align = (804, "right") if album else (73, "left")
        box = (75, 91, 665, 374) if album else (710, 46, 655, 424)
        _label(c, s, x, 55, 562, align)
        _title(c, s, (x, 111, 562, 182), 62, center=True, align=align)
        _type(c, head, (x, 301, 562, 181), 28, minimum=21, center=True, align=align)
        if album:
            c.block(75, 57, 19, 19, mark)
            c.line(114, 65, 624, c.theme.secondary_accent, 1)
            _columns(c, s.bullets, 528, 182)
        else:
            c.line(75, 517, 1289, mark, 2)
            step = 1320 / len(s.bullets)
            for i, point in enumerate(s.bullets):
                px = 80 + i * step
                c.payload("ellipse", px, 507, 22, 22, color=mark)
                _type(c, point, (px, 562, step-52, 154), 32, minimum=21)
        name = "横卷与题签" if album else "信号节点与图注"
    elif variant in ("film", "spec"):
        film = variant == "film"
        box = (97, 249, 659, 407) if film else (738, 236, 603, 439)
        if film:
            c.block(76, 210, 701, 485, c.theme.text_color)
            for x in range(99, 755, 39):
                for y in (224, 669):
                    c.block(x, y, 24, 12, c.theme.bg_color)
        else:
            c.block(70, 53, 17, 137, mark)
            c.line(69, 207, 1298, c.theme.text_color, 4)
            for x in range(740, 1341, 20):
                c.block(x, 688, 2, 23 if x % 100 == 40 else 11, mark)
        x, w = (831, 536) if film else (76, 608)
        _label(c, s, 74 if film else 115, 42, 1240)
        _title(c, s, (73 if film else 114, 87, 1244, 109), 59, center=True)
        _type(c, head, (x, 227, w, 182), 29, minimum=21, center=True)
        _rows(c, s.bullets, (x, 426, w, 282), "dash" if film else "line")
        name = "胶片与手记" if film else "实物与刻度"
    elif variant in ("poster", "flash", "track"):
        poster = variant == "poster"
        flash = variant == "flash"
        bar = "#FFF3BB" if poster else "#FE651C" if flash else c.theme.bg_color
        c.block(62 if poster else 0, 32 if poster else 0, 1316 if poster else 1440, 219, bar)
        color = readable_color(c.theme.text_color, bar)
        _type(c, s.eyebrow, (101, 56, 1239, 42), 19, bold=True, color=color,
              align="center" if poster else "left", minimum=15)
        _title(c, s, (96, 104, 1250, 121), 72, center=True, color=color, align="center" if poster else "left")
        if variant == "track":
            for y in (230, 243, 256):
                c.line(0, y, 1440, mark, 3)
        x, w = (74, 668) if flash else (714, 648)
        box = (791, 219, 649, 518) if flash else (62, 281, 583, 434)
        _type(c, head, (x, 276, w, 169), 30, minimum=21, center=True)
        _rows(c, s.bullets, (x, 459, w, 258), "path" if variant == "track" else "dash")
        name = "画报题头" if poster else "橙色开场" if flash else "平行跑道"
    elif variant in ("inset", "window"):
        centered = variant == "window"
        _label(c, s, 74, 49, 1292, "center" if centered else "left")
        _title(c, s, (70, 98, 1298, 151), 63, align="center" if centered else "left", center=True)
        w = 663 if centered else 606
        box = (70 if centered else 1368-w, 277, w, 431)
        x = 788 if centered else 73
        c.line(x, 278, 96, mark, 6)
        _type(c, head, (x, 296, 1238-w, 167), 30, minimum=21, center=True)
        _rows(c, s.bullets, (x, 475, 1238-w, 242), "dash")
        name = "画框与注释" if centered else "内嵌图版"
    else:
        spread = variant == "spread"
        box = (0, 0, 738, 480) if spread else (749, 49, 617, 420)
        x, w = (795, 574) if spread else (72, 615)
        _label(c, s, x, 54, w)
        _title(c, s, (x, 111, w, 185), 59, center=True)
        _type(c, head, (x, 302, w, 173), 28, minimum=21, center=True)
        c.line(74, 511, 1290, mark, 3)
        _columns(c, s.bullets, 538, 180)
        name = "跨栏主图" if spread else "头版配图"
    c.payload("image", *box, path=str(photo), crop=True, alt=alt)
    return name


def _story(c, s, style):
    t = c.theme
    mark, ink, paper = t.accent_color, t.text_color, t.bg_color
    reverse = readable_color(paper, mark)
    head = "\n".join(x for x in (s.subtitle, s.body) if x)
    if style in ("ledger", "route", "margin", "fold"):
        right = style == "margin"
        x, w = (828, 543) if right else (70, 547)
        align = "right" if right else "left"
        if style == "fold":
            c.block(0, 0, 673, 739, mark)
            _type(c, s.eyebrow, (x, 67, w, 66), 19, minimum=15, bold=True, color=reverse)
        else:
            _label(c, s, x, 70, w, align)
        inverse = reverse if style == "fold" else None
        _title(c, s, (x, 154, w, 258 if head else 468), 69, center=True, align=align, color=inverse)
        if head:
            _type(c, head, (x, 450, w, 245), 31, minimum=21, align=align, color=inverse, leading=1.44)
        if right:
            c.block(766, 78, 3, 602, mark)
        _rows(c, s.bullets, (74 if right else 734, 96, 630, 599),
              {"margin": "dash", "route": "path"}.get(style, "line"))
        return {"margin": "右题左注", "route": "顺序节点", "fold": "反白对开", "ledger": "左论右证"}[style]
    if style == "banner":
        c.block(0, 0, 1440, 296, mark)
        _type(c, s.eyebrow, (74, 44, 1280, 53), 19, minimum=15, color=reverse, bold=True)
        _title(c, s, (70, 99, 1290, 163), 68, color=reverse, center=True)
        _type(c, head, (78, 328, 1280, 142), 34, minimum=22, center=True)
        _columns(c, s.bullets, 496, 220, markers=True)
        return "反白横幅"
    align = "center" if style == "echo" else "left"
    _label(c, s, 74, 52, 1288, align)
    if style in ("register", "essay"):
        essay = style == "essay"
        _title(c, s, (74, 111, 1288, 155), 62, center=True)
        c.line(76, 285, 1290, mark, 2 if essay else 7)
        if head:
            _type(c, head, (864 if essay else 76, 331, 495 if essay else 372, 363),
                  34, minimum=21, color=mark, leading=1.44)
        x, w = (74, 1285) if not head else (74, 718) if essay else (515, 847)
        _rows(c, s.bullets, (x, 322, w, 389), "dash" if essay else "line")
        return "正文与边注" if essay else "摘要清单"
    if style == "index":
        c.line(76, 105, 1286, ink, 5)
        _title(c, s, (72, 141, 750 if head else 1290, 243), 72, center=True)
        _type(c, head, (877, 143, 483, 242), 30, minimum=21, center=True)
        c.line(76, 413, 1288, mark, 2)
        _columns(c, s.bullets, 452, 262, markers=True)
        return "头条与分栏"
    _title(c, s, (72, 125, 1296, 226), 86, align=align, center=True)
    _type(c, head, (123 if align == "center" else 77, 361, 1194, 147), 34, minimum=22,
          center=True, align=align, color=mark)
    c.line(658 if align == "center" else 77, 535, 124 if align == "center" else 1285, mark, 4)
    _columns(c, s.bullets, 565, 151, center=align == "center")
    return "居中回声" if style == "echo" else "大字收束"


def _prose(c, s, design, medium, var):
    """Keep an edition recognizable when the input is just an outline."""
    text = "\n".join(v for v in (s.subtitle, s.body) if v)
    style = design.close if s.slide_type in ("closing", "decision") else (
        design.story, design.next_page, design.close)[var % 3]
    t = c.theme
    mark, paper = t.accent_color, t.bg_color
    if not text or units(text) > 200 or text.count("\n") > 5:
        return _title_spread(c, s, design.image_direction, medium, var)
    try:
        if style in ("stage", "echo", "banner", "index", "route", "register"):
            key = {"stage": "editorial", "echo": "cinema", "banner": "swiss",
                   "index": "atlas", "route": "spatial", "register": "dossier"}[style]
            return _title_spread(c, s, key, medium, 0)
        right = style in ("margin", "essay")
        x, bx = (864, 74) if right else (72, 673)
        inverse = None
        if style == "fold":
            c.block(0, 0, 609, 739, mark)
            inverse = readable_color(paper, mark)
        if style == "margin":
            c.block(802, 83, 3, 570, mark)
        align = "right" if right else "left"
        _type(c, s.eyebrow, (x, 79, 500, 66), 19, minimum=15, color=inverse or mark, bold=True, align=align)
        _title(c, s, (x, 162, 500, 456), 77, center=True, align=align, color=inverse)
        if style != "margin":
            c.line(bx, 106, 678 if style == "ledger" else 105, mark, 4)
        _type(c, text, (bx, 136, 678, 540), 40, minimum=22, leading=1.48,
              center=style != "essay", font="PingFang SC")
        return {"margin": "题签与释文", "essay": "随笔与旁题",
                "ledger": "提要与原文", "fold": "色面对读"}[style]
    except LayoutError:
        c.nodes.clear()
        return _long_read(c, s, design.image_direction, var)


def _table(c, s, variant):
    align = variant if variant in ("right", "center") else "left"
    bottom = variant == "foot"
    _label(c, s, 76, 534 if bottom else 46, 1286, align)
    _title(c, s, (74, 581 if bottom else 94, 1288, 144), 62, align=align, center=True)
    if variant == "left":
        c.block(38, 52, 10, 175, c.theme.accent_color)
    elif variant == "rule":
        c.line(75, 245, 1290, c.theme.text_color, 9)
    elif variant == "top":
        c.line(74, 29, 1291, c.theme.accent_color, 3)
    c.payload("table", 74, 62 if bottom else 275, 1292, 441, data=s.table)
    return {"foot": "先表后论", "right": "右题账表", "rule": "粗线对照", "center": "居中对照",
            "left": "侧标表格", "top": "通栏账表"}[variant]


def _draw(c, pres, s, info, design):
    code, medium, var = info["id"], info["medium"], s.art["variation"]
    key = design.image_direction
    if code in ("W2", "W4", "C3", "C7", "C8", "A1", "A2", "A3", "A4", "A9"):
        c.font = "Songti SC"
    sample = None
    if pres.is_demo and info.get("sample_art") and pres.scenario_id in SCENES:
        sample = Path(__file__).resolve().parents[1] / "assets" / (pres.scenario_id + ".jpg")
    if s.slide_type == "cover":
        hero = info.get("cover_image")
        name = draw_cover(c, s, code, hero or sample)
        if hero and not any(n["kind"] == "image" for n in c.nodes):
            c.nodes.clear()
            return _illustrated(c, s, design, hero, s.title, True)
        return name
    if s.image_url:
        return _image(c, s, "atlas" if s.art.get("focus") else key, var)
    if s.cards or s.metrics:
        return draw_evidence(c, s, code, pres.scenario_id, medium, var)
    if s.table:
        return _table(c, s, design.table if var % 2 == 0 else ("top" if design.table == "foot" else "foot"))
    if s.chart:
        return _data(c, s, key, var)
    if not s.bullets:
        return _prose(c, s, design, medium, var)
    if sample and s.slide_type == "context":
        return _illustrated(c, s, design, sample, SCENES[pres.scenario_id])
    if s.slide_type in ("closing", "decision"):
        style = design.close
    else:
        style = (design.story, design.next_page, design.close)[var % 3]
    try:
        return _story(c, s, style)
    except LayoutError:
        c.nodes.clear()
        return _story(c, s, "ledger" if style != "ledger" else "register")


def draw(c, pres, s):
    info = pres.decisions["edition"]
    design = EDITIONS.get(info["id"])
    if not design or info["medium"] not in MEDIA:
        raise LayoutError("Unknown template or medium")
    name = _draw(c, pres, s, info, design)
    if info["medium"] == "video":
        for n in c.nodes:
            for field in ("x", "y", "w", "h", "size", "line_height"):
                if field in n:
                    n[field] *= .90
            n["x"] += 72
    return name
