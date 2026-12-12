"""Different reading paths, on the same native 1440 x 810 page in both exports."""
from .layout import LayoutError, mix_color, readable_color, units, wrap_text, typeset_display
from .direction import DIRECTIONS, MEDIA


def _type(c, text, box, size, *, minimum=23, bold=False, color=None, role="body",
          align="left", font=None, leading=1.32, center=False):
    if not text:
        return
    x, y, w, h = box
    # Pick the largest safe size. Never shorten a heading or discard body text.
    for pt in range(size, minimum-1, -1):
        value = text
        cap = w / (pt * 1.04)
        if role == "title":
            longest = max(units(a) for a in value.split("\n"))
            if (cap < longest <= cap * 1.25 or "\n" in value and cap < longest) and pt > minimum:
                continue
            lines = typeset_display(value, cap, True)
            value = "\n".join(lines)
        else:
            lines = wrap_text(value, cap)
        height = len(lines) * pt * leading
        if height <= h and all(units(line) <= cap + .01 for line in lines):
            c.text(value, x, y + ((h-height)/2 if center else 0), w, height, pt,
                   color, bold, align, role, font=font, line_height=pt*leading)
            return
    raise LayoutError("Text exceeds directed composition: " + text[:38])


def _title(c, s, box, size=76, **kwargs):
    _type(c, s.title, box, size, minimum=32, role="title", bold=True, leading=1.23, **kwargs)


def _label(c, s, x=75, y=51, w=1260, align="left"):
    _type(c, s.eyebrow, (x, y, w, 50), 19, minimum=15, role="eyebrow", bold=True,
          color=c.theme.accent_color, align=align, font="PingFang SC")


def _content(s):
    return "\n".join(v for v in (s.subtitle, s.body, *s.bullets) if v)


def _title_spread(c, s, key, medium, var):
    t = c.theme
    ink, mark, paper = t.text_color, t.accent_color, t.bg_color
    cover = s.slide_type == "cover"
    copy = _content(s)
    pause = s.slide_type in ("question", "closing", "decision") or s.title.endswith(("?", "？"))
    large = 105 if cover else 84 if medium in ("video", "stage") else 73
    if not cover and (units(copy) > 115 or copy.count("\n") >= 4):
        return _long_read(c, s, key, var)
    if (key == "cinema" and (var % 2 == 0 or pause or cover)) or (pause and key == "atlas"):
        _label(c, s, 120, 94, 1200, "center")
        _title(c, s, (100, 152, 1240, 290), large + 14, center=True, align="center")
        c.line(668, 472, 104, mark, 4)
        _type(c, copy, (160, 526, 1120, 183), 36, align="center", font="PingFang SC", minimum=24)
        return "幕间停顿" if not cover else "宽银幕片头"
    if key == "editorial" and (var % 2 == 0 or cover):
        _label(c, s)
        c.line(75, 116, 1288, ink, 2)
        _title(c, s, (68, 146, 1294, 305), large+11)
        c.block(76, 497, 113, 17, mark)
        _type(c, copy, (502, 482, 860, 232), 37, minimum=23)
        return "跨栏大标题"
    if key == "spatial" and (cover or var % 2 == 0):
        # Blueprint margins and a single route from headline to caption.
        _label(c, s, 107, 66)
        hair = mix_color(paper, ink, .26)
        for x in (65, 1375):
            c.block(x, 36, 1, 688, hair)
        for y in (133, 694):
            c.line(36, y, 1366, hair)
        c.block(63, 181, 8, 262, mark)
        _title(c, s, (110, 167, 1190, 292), large+3, center=True)
        c.line(110, 525, 240, mark, 3)
        c.payload("ellipse", 345, 518, 16, 16, color=mark)
        _type(c, copy, (401, 500, 920, 180), 33)
        return "图纸引线"
    if key == "dossier" and (var % 2 == 0 or cover):
        c.block(72, 61, 156, 18, mark)
        _label(c, s, 280, 56, 1055, "right")
        slip = mix_color(paper, ink, .92)
        c.block(74, 150, 1292, 540, slip)
        _title(c, s, (120, 192, 1180, 245), large, color=readable_color(paper, slip))
        for x in range(115, 1310, 28):
            c.line(x, 461, 15, mix_color(paper, ink, .50), 2)
        _type(c, copy, (123, 503, 1180, 150), 34, color=readable_color(paper, slip))
        return "档案扉页"
    if key == "swiss" and (var % 2 == 0 or cover):
        c.block(0, 0, 1440, 503, mark)
        signal_ink = readable_color(paper, mark)
        _type(c, s.eyebrow, (77, 51, 1250, 55), 19, minimum=15, bold=True, color=signal_ink)
        _title(c, s, (74, 120, 1298, 340), large+16, color=signal_ink, center=True)
        _type(c, copy, (370, 551, 982, 176), 34)
        c.block(74, 563, 212, 12, t.secondary_accent)
        return "色面断句"
    if key == "atlas" and (var % 2 == 0 or cover):
        _label(c, s, 85, 55)
        _title(c, s, (82, 143, 810, 495), large, center=True)
        c.block(929, 122, 1, 530, mix_color(ink, paper, .55))
        c.payload("ellipse", 922, 237, 15, 15, color=mark)
        _type(c, copy, (978, 208, 382, 430), 30, font="PingFang SC")
        return "标本旁注"
    # Alternating pages carry the eye from one edge of the spread to the other.
    flip = key in ("editorial", "dossier", "spatial")
    x, bx = (718, 78) if flip else (78, 794)
    _label(c, s, x, 73, 645)
    _title(c, s, (x, 170, 645, 456), large, center=True)
    c.line(bx, 258, 566, mark, 5)
    _type(c, copy, (bx, 303, 560, 376), 35, font="PingFang SC")
    return "左右对读" if not flip else "反向对读"


def _long_read(c, s, key, var):
    _label(c, s)
    mark = c.theme.accent_color
    body = _content(s)
    if units(body) < 225 and key in ("dossier", "editorial", "spatial") and var % 2 == 0:
        _title(c, s, (77, 141, 445, 534), 62)
        c.block(575, 149, 3, 534, mark)
        _type(c, body, (640, 142, 722, 572), 31, minimum=23, leading=1.48, font="PingFang SC")
        return "边栏长文"
    _title(c, s, (75, 112, 1290, 147), 56)
    c.line(75, 278, 1289, mark, 2)
    _type(c, body, (76, 307, 1288, 414), 32, minimum=22, leading=1.43, font="PingFang SC")
    return "通栏精读"


def _points(c, s, key, medium, var):
    t, n = c.theme, len(s.bullets)
    head = "\n".join(a for a in (s.subtitle, s.body) if a)
    mark = t.accent_color
    _label(c, s)
    if key in ("cinema", "atlas") and var % 2 == 0 or s.slide_type in ("closing", "decision"):
        _title(c, s, (76, 133, 560, 299 if head else 470), 68, center=not head)
        _type(c, head, (76, 464, 551, 244), 29, minimum=21)
        x, y, w, bottom = 708, 120, 651, 707
    else:
        _title(c, s, (75, 107, 1280, 158), 60)
        if head:
            _type(c, head, (78, 277, 373, 420), 30, minimum=21, color=mark)
        x, y, w, bottom = (533, 282, 829, 708) if head else (85, 282, 1277, 708)
    h = (bottom-y)/n
    route = key in ("spatial", "atlas") or s.slide_type == "process"
    if route and n > 1:
        c.block(x+12, y+h/2, 2, (n-1)*h, mark)
    for i, value in enumerate(s.bullets):
        top = y+i*h
        if route:
            c.payload("ellipse", x+1, top+h/2-12, 24, 24, color=mark)
        else:
            c.line(x, top, w, mix_color(mark, t.bg_color, .40), 2)
            _type(c, "%02d" % (i+1), (x, top+4, 74, h-9), 33, bold=True, color=mark,
                  center=True, font="Arial")
        _type(c, value, (x+82, top+4, w-82, h-9), 34 if medium != "reading" else 31,
              minimum=21, center=True, font="PingFang SC")
    return "节点路径" if route else "行动清单" if x == 708 else "分栏索引"


def _image(c, s, key, var):
    img_role = s.art.get("image_role")
    crop = key == "cinema" and img_role == "scene"
    copy = _content(s)
    mark = c.theme.accent_color
    # Prefer full-frame display for screenshots and diagrams. No text on unknown pixels.
    if key == "cinema" and (var % 2 == 0 or crop):
        box = (0, 0, 1440, 518)
        _label(c, s, 72, 539, 1260)
        _title(c, s, (70, 591, 770 if copy else 1290, 140), 55)
        _type(c, copy, (885, 592, 485, 139), 26, minimum=19, font="PingFang SC")
        name = "宽银幕与字幕"
    elif key == "editorial":
        # A magazine plate stretches through the upper margin. The title and
        # photo credit live on a separate baseline underneath the plate.
        box = (70, 0, 1100, 494)
        c.block(75, 0, 13, 114, mark)
        c.line(75, 528, 1288, c.theme.text_color, 2)
        _label(c, s, 1190, 427, 186)
        _title(c, s, (71, 552, 832, 175), 68, center=True)
        _type(c, copy, (921, 571, 431, 146), 30, minimum=20, font="PingFang SC")
        name = "跨栏图版"
    elif key == "dossier":
        _label(c, s)
        _title(c, s, (75, 110, 1288, 115), 51)
        c.line(76, 242, 1286, mark, 2)
        box = (77, 271, 849 if copy else 1285, 450)
        if copy:
            c.block(970, 289, 68, 8, mark)
            _type(c, copy, (970, 335, 394, 366), 29, minimum=20)
        name = "实物与批注"
    elif key == "swiss" and var % 2 == 1:
        box = (65, 41, 895, 666)
        c.block(982, 0, 458, 727, mark)
        inverse = readable_color(c.theme.bg_color, mark)
        _type(c, s.eyebrow, (1025, 66, 374, 64), 18, color=inverse, minimum=15)
        _title(c, s, (1025, 150, 372, 313), 58, color=inverse)
        _type(c, copy, (1025, 467, 361, 220), 27, minimum=20, color=inverse)
        name = "反白图说"
    elif key == "swiss":
        box = (444, 48, 935, 668)
        _label(c, s, 62, 61, 345)
        _title(c, s, (60, 128, 345, 323), 58)
        c.line(60, 476, 334, mark, 8)
        _type(c, copy, (60, 519, 343, 196), 27, minimum=20)
        name = "窄栏图说"
    else:
        flip = (key in ("atlas", "cinema")) != bool(var % 2)
        x = 75 if flip else 994
        box = (520 if flip else 56, 57, 865, 652)
        _label(c, s, x, 88, 385)
        _title(c, s, (x, 177, 389, 292), 59, center=True)
        c.line(x, 491, 95, mark, 4)
        _type(c, copy, (x, 530, 383, 187), 27, minimum=20, font="PingFang SC")
        if key == "spatial":
            xx, yy, ww, hh = box
            for ix in (xx, xx+ww-19):
                for iy in (yy, yy+hh):
                    c.line(ix, iy, 19, mark, 3)
                    c.block(ix if ix == xx else ix+16, iy if iy == yy else iy-16, 3, 19, mark)
            name = "取景定位"
        else:
            name = "右图左注" if flip else "左图右注"
    c.payload("image", *box, path=s.image_url, crop=crop, alt=s.art.get("alt") or s.title)
    focus = s.art.get("focus")
    if focus and key in ("atlas", "spatial") and img_role != "evidence":
        # Map the original normalized point to the image, excluding letterboxing.
        from PIL import Image
        with Image.open(s.image_url) as im:
            width, height = im.size
        ix, iy, iw, ih = box
        ratio = min(iw / width, ih / height)
        tx = ix + iw / 2 + (focus[0] - .5) * width * ratio
        ty = iy + ih / 2 + (focus[1] - .5) * height * ratio
        edge = 487 if flip else 968
        length = abs(tx-edge)
        c.line(min(tx, edge), ty-2, length, c.theme.bg_color, 5)
        c.line(min(tx, edge), ty-1, length, mark, 2)
        c.payload("ellipse", tx-11, ty-11, 22, 22, color=c.theme.bg_color)
        c.payload("ellipse", tx-7, ty-7, 14, 14, color=mark)
        c.block(edge-1, ty-11, 2, 22, mark)
        name = "局部引线标注"
    return name


def _data(c, s, key, var):
    _label(c, s)
    t = c.theme
    what = "table" if s.table else "chart"
    # Preserve real chart and table objects (and their workbooks) in PowerPoint.
    if s.chart and key in ("editorial", "cinema", "spatial") and var % 2 == 0:
        _title(c, s, (75, 125, 335, 516), 53, center=True)
        c.block(450, 135, 2, 521, t.accent_color)
        c.payload(what, 480, 120, 900, 566, data=s.chart)
        return "旁题图表"
    _title(c, s, (75, 104, 1288, 140), 56)
    c.line(76, 250, 1287, t.accent_color, 4)
    c.payload(what, 76, 278, 1287, 440, data=s.table or s.chart)
    return "横向对照表" if s.table else "通栏数据图"


def draw(c, pres, s):
    info = pres.decisions["direction"]
    key, medium = info["id"], info["medium"]
    if key not in DIRECTIONS or medium not in MEDIA:
        raise LayoutError("Unknown design direction or medium")
    var = s.art["variation"]
    if key in ("atlas", "cinema", "editorial"):
        c.font = "Songti SC"
    if s.image_url:
        name = _image(c, s, key, var)
    elif s.cards or s.metrics:
        from .evidence import compose_evidence
        name = compose_evidence(c, s, key, medium, var)
    elif s.table or s.chart:
        name = _data(c, s, key, var)
    elif s.bullets:
        name = _points(c, s, key, medium, var)
    else:
        name = _title_spread(c, s, key, medium, var)
    if medium == "video" and not (s.metrics or s.cards):
        # Reserve the bottom 108px for subtitles. Text stays editable.
        for n in c.nodes:
            if n["kind"] == "table":
                n["y"] = 237
                n["h"] = 420
                continue
            if n["y"] == 0 and n["h"] == 810:
                continue
            for k in ("x", "y", "w", "h", "size", "line_height"):
                if k in n:
                    n[k] *= .91
            n["x"] += 64
    return name
