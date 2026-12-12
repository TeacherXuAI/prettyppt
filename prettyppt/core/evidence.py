"""Compose short lists and metrics with editable type and native shapes.

The first item leads in narrative layouts. For comparisons all items use
a common baseline. We never sort evidence or infer a total from its values.
"""
import math
import re

from .layout import LayoutError, mix_color, readable_color, units, typeset_display

_HEADINGS = {"title", "card_heading", "value"}
_SERIF = {"cinema", "editorial", "atlas"}


class _Page:
    def __init__(self, canvas, slide, direction, medium):
        self.c = canvas
        self.s = slide
        self.direction = direction
        self.metrics = bool(slide.metrics)
        self.items = slide.metrics or slide.cards
        self.n = len(self.items)
        self.bottom = 648 if medium == "video" else 726
        self.scale = {"reading": .92, "stage": 1.16, "video": 1.06}.get(medium, 1)
        theme = canvas.theme
        self.paper = theme.bg_color
        self.ink = readable_color(theme.text_color, self.paper)
        self.accent = theme.accent_color
        self.rule = mix_color(self.paper, self.ink, .3)

    def stack(self, fields, x, y, w, h, align="left", valign="middle", bg=None):
        """Fit a group as a unit. Keep numbers and their units on one line."""
        bg = bg or self.paper
        for step in range(21):
            boxes = []
            factor = 1 - step * .04
            for content, role, ideal, floor in fields:
                if not content:
                    continue
                size = max(floor, round(ideal * factor))
                leading = round(size * (1.21 if role in _HEADINGS else 1.35), 2)
                capacity = w / (size * 1.04)
                if units(content) > capacity * int(h / leading) + content.count("\n"):
                    break
                if (role in _HEADINGS and "\n" not in content
                        and capacity < units(content) < capacity * 1.22 and size > floor and factor > .8):
                    break
                lines = typeset_display(content, capacity, role in _HEADINGS)
                if ((role == "value" and len(lines) > 1 + content.count("\n"))
                        or any(units(line) > capacity + .01 for line in lines)):
                    break
                # Display CJK glyph boxes extend past a tight line-height in
                # some fonts. Also allow for the preceding line's point size.
                gap = max(5, round(size * .22), math.ceil(boxes[-1][2] * .14)) if boxes else 0
                boxes.append(("\n".join(lines), role, size, leading, leading * len(lines), gap))
            else:
                height = sum(box[-2] + box[-1] for box in boxes)
                if height <= h:
                    break
        else:
            raise LayoutError("Evidence does not fit: " + self.s.title)
        y += (h - height) * {"middle": .5, "top": 0, "bottom": 1}[valign]
        for content, role, size, leading, box_h, gap in boxes:
            y += gap
            accent = role in ("value", "tag", "delta", "metric", "eyebrow", "index")
            ink = self.paper if bg == self.ink else self.ink
            color = readable_color(self.accent if accent else ink, bg)
            font = "PingFang SC"
            if self.direction in _SERIF and role in ("title", "card_heading"):
                font = "Songti SC"
            if role in ("value", "index") and content.isascii():
                font = "Georgia" if self.direction in _SERIF else "Arial"
            self.c.text(content, x, y, w, box_h, size, color, role in _HEADINGS or role == "metric",
                        align, role, font=font, line_height=leading)
            y += box_h

    def title(self, x, y, w, h, size=56, **kwargs):
        self.stack([(self.s.eyebrow, "eyebrow", 18, 14),
                    (self.s.title, "title", size * self.scale, 29)], x, y, w, h, **kwargs)

    def fields(self, i, size, body=26):
        item = self.items[i]
        if self.metrics:
            return [(item.value, "value", size * 1.6, 26),
                    (item.label, "label", body * self.scale, 20),
                    (item.delta, "delta", body * .85, 17),
                    (item.subtext, "body", body * .85, 18)]
        return [(item.tag, "tag", min(22, body * .87), 16),
                (item.title, "card_heading", size, 23),
                (item.desc, "body", body * self.scale, 19),
                (item.metric, "metric", body, 18)]

    def disc(self, x, y, radius, color):
        self.c.payload("ellipse", x - radius, y - radius, radius * 2, radius * 2, color=color)


def _focus(p):
    """Opening detail and secondary captions, with a wide letterbox pause."""
    p.title(86, 39, 1268, 134, 50)
    p.c.line(86, 196, 1268, p.rule)
    p.c.line(86, 194, 116, p.accent, 5)
    if p.n == 1:
        p.stack(p.fields(0, 148, 36), 108, 207, 1224, p.bottom - 231, "center")
    else:
        p.stack(p.fields(0, 100, 31), 86, 224, 616, p.bottom - 252)
        row = (p.bottom - 224) / (p.n - 1)
        for i in range(1, p.n):
            y = 212 + (i - 1) * row
            p.c.block(770, y + row / 2 - 18, 4, 36, p.accent)
            p.stack(p.fields(i, 44, 24), 805, y + 7, 549, row - 14)
    p.c.line(86, p.bottom - 5, 1268, p.rule)
    return "数字特写与旁注" if p.metrics else "首条特写与分镜"


def _spread(p):
    """Magazine display type in the lead, subordinate columns below the fold."""
    p.title(70, 28, 1300, 130, 68, align="center")
    p.c.line(70, 171, 1300, p.ink, 3)
    p.c.line(70, 180, 1300, p.ink)
    fold = p.bottom if p.n == 1 else round(p.bottom * .575) + 29
    lead = p.fields(0, 98 if p.n == 1 else 76, 30)
    cut = 1 if p.metrics else 2
    p.stack(lead[:cut], 70, 200, 604, fold - 220)
    p.stack(lead[cut:], 733, 200, 637, fold - 220)
    if p.n > 1:
        p.c.line(70, fold, 1300, p.ink, 2)
        col = 1344 / (p.n - 1)
        for i in range(1, p.n):
            x = 70 + col * (i - 1)
            if i > 1:
                p.c.block(x - 22, fold + 21, 1, p.bottom - fold - 31, p.rule)
            p.stack(p.fields(i, 40, 25), x, fold + 21, col - 44, p.bottom - fold - 23, valign="top")
    return "头条与分栏"


def _docket(p):
    """A single punched sheet on a contrasting field, indexed down the edge."""
    sheet = mix_color(p.paper, p.ink, .055)
    p.c.block(0, 0, 474, p.bottom, p.ink)
    p.c.block(482, 0, 958, p.bottom, sheet)
    p.c.block(66, 65, 72, 11, readable_color(p.accent, p.ink, 3))
    p.title(66, 120, 356, p.bottom - 200, 59, bg=p.ink)
    row = (p.bottom - 74) / p.n
    for i in range(p.n):
        y = 37 + row * i
        p.disc(482, y + row / 2, 13, p.paper)
        p.stack([("%02d" % (i + 1), "index", 22, 18)], 518, y, 47, row, bg=sheet)
        fields = p.fields(i, 61 if p.n < 3 else 36, 26)
        cut = 1 if p.metrics else 2
        p.stack(fields[:cut], 589, y + 8, 319, row - 16, bg=sheet)
        p.stack(fields[cut:], 947, y + 8, 415, row - 16, bg=sheet)
        if i:
            p.c.line(518, y, 844, p.rule)
    return "卷宗索引"


def _plate(p):
    """Classification plate. The title is the hub, not an invented specimen."""
    y = p.bottom * .51
    radius = 202
    fill = mix_color(p.paper, p.accent, .13)
    p.disc(720, y, radius, p.ink)
    p.disc(720, y, radius - 2, fill)
    p.title(562, y - 108, 316, 216, 46, align="center", bg=fill)
    for i in range(p.n):
        right = i % 2
        paired = i + 2 < p.n or i >= 2
        cy = y + ((-1 if i < 2 else 1) * p.bottom * .225 if paired else 0)
        x = 1010 if right else 67
        reach = (radius ** 2 - (cy - y) ** 2) ** .5
        a, b = (720 + reach, 984) if right else (456, 720 - reach)
        p.c.line(a, cy, b - a, p.ink, 1.5)
        p.disc(a if right else b, cy, 7, p.accent)
        height = p.bottom * (.405 if paired else .8)
        fields = p.fields(i, 38 if paired else 52, 25)
        if not p.metrics and not p.items[i].tag:
            fields[0] = ("%02d" % (i + 1), "index", 20, 16)
        p.stack(fields, x, cy - height / 2, 363, height, "left" if right else "right")
    return "中心图与引线标注"


def _route(p):
    """Ordered stops on one horizontal line, labels on alternate sides."""
    p.title(70, 31, 1300, 114, 54)
    axis = round((p.bottom + 145) / 2)
    stride = 1300 / p.n
    p.c.line(70, axis - 2, 1300, p.ink, 4)
    p.c.block(70, axis - 12, 3, 24, p.ink)
    p.c.block(1367, axis - 12, 3, 24, p.ink)
    for i in range(p.n):
        x = 70 + (i + .5) * stride
        up = i % 2 == 0
        w = min(stride * 1.56, 615 if p.n == 3 else 755)
        tx = max(70, min(x - w / 2, 1370 - w))
        p.c.block(x - 1, axis - 43 if up else axis + 12, 2, 31, p.ink)
        p.disc(x, axis, 22, p.ink)
        p.disc(x, axis, 16, p.accent)
        p.disc(x, axis, 7, p.paper)
        y, h = (155, axis - 204) if up else (axis + 49, p.bottom - axis - 49)
        p.stack(p.fields(i, 47, 27), tx, y, w, h,
                "left" if i == 0 else "right" if i == p.n - 1 else "center",
                "bottom" if up else "top")
    return "交错动线与节点"


def _register(p):
    """Comparable rows with the headline anchored beneath the data."""
    end = p.bottom - 168
    row = (end - 44) / p.n
    for i in range(p.n):
        y = 44 + i * row
        p.c.line(70, y, 1300, p.rule)
        fields = p.fields(i, 65 if p.n < 3 else 47, 27)
        if p.metrics:
            p.stack(fields[:1], 70, y + 5, 366, row - 10)
            p.stack(fields[1:2], 455, y + 5, 362, row - 10)
            p.stack(fields[2:], 838, y + 5, 532, row - 10, "right")
        else:
            p.stack(fields[:2], 70, y + 5, 415, row - 10)
            p.stack(fields[2:3], 524, y + 5, 586 if fields[3][0] else 846, row - 10)
            p.stack(fields[3:], 1142, y + 5, 228, row - 10, "right")
    p.c.line(70, end, 1300, p.ink, 7)
    p.title(70, end + 18, 1300, 147, 66)
    return "同基线对读"


def _pair(p):
    """Read two alternatives across the gutter without ranking either one."""
    p.title(72, 32, 1296, 143, 57, align="center")
    p.c.line(70, 195, 1300, p.rule)
    p.c.block(719, 238, 2, p.bottom - 292, p.ink)
    p.disc(720, 462, 15, p.paper)
    p.disc(720, 462, 8, p.accent)
    for i in range(2):
        fields = p.fields(i, 76, 32)
        x = 72 if i == 0 else 785
        align = "right" if i == 0 else "left"
        cut = 1 if p.metrics else 2
        p.stack(fields[:cut], x, 226, 583, 222, align, "bottom")
        p.stack(fields[cut:], x, 482, 583, p.bottom - 488, align, "top")
    return "双侧平行对照"


def _quantities(p):
    """Use units only when explicitly present and identical across the slide."""
    if not p.metrics:
        return None
    parts = [re.fullmatch(r"(\d+(?:\.\d+)?)\s*([%％单笔张件人份次])", m.value.strip()) for m in p.items]
    if not all(parts) or len({part[2] for part in parts}) != 1:
        return None
    if parts[0][2] in "%％":
        values = [float(part[1]) for part in parts]
        if p.direction in ("swiss", "spatial") and max(values) <= 100:
            return _percent, values
    elif p.direction == "dossier" and all(re.fullmatch(r"\d{1,2}", part[1]) for part in parts):
        values = [int(part[1]) for part in parts]
        if max(values) <= 12 and 0 < sum(values) <= 32:
            return _tokens, values
    return None


def _percent(p, values):
    p.title(70, 30, 1300, 132, 59)
    row = (p.bottom - 206) / p.n
    for i, value in enumerate(values):
        y = 183 + i * row
        fields = p.fields(i, 51, 27)
        p.stack(fields[:1], 70, y, 306, row)
        p.stack(fields[1:2], 407, y, 474, row - 30, valign="bottom")
        p.stack(fields[2:], 891, y, 479, row - 30, "right", "bottom")
        p.c.line(407, y + row - 13, 963, p.rule, 10)
        if value:
            p.c.line(407, y + row - 13, 963 * value / 100, p.accent, 10)
    return "百分比共用零点与满刻度"


def _tokens(p, values):
    unit = p.items[0].value.strip()[-1]
    stride = min(79, 650 / max(values))
    p.title(70, 30, 1300, 132, 60)
    row = (p.bottom - 189) / p.n
    for i, count in enumerate(values):
        y = 178 + i * row
        fields = p.fields(i, 54, 26)
        p.stack(fields[:1], 70, y + 6, 247, row - 12)
        p.stack(fields[1:], 338, y + 6, 344, row - 12)
        p.c.line(70, y, 1300, p.rule)
        # Every unit is editable. No made-up order numbers or receipts.
        for j in range(count):
            x, cy = 729 + j * stride, y + row / 2
            if unit == "人":
                p.disc(x + 22, cy - 18, 14, p.accent)
                p.c.payload("ellipse", x, cy + 1, 44, 35, color=p.ink)
                p.c.block(x, cy + 18, 44, 18, p.ink)
            elif unit in "单笔张份":
                p.c.block(x, cy - 32, 44, 64, p.ink)
                p.c.block(x + 6, cy + 14, 32, 4, p.paper)
                p.disc(x, cy + 6, 4, p.paper)
                p.disc(x + 44, cy + 6, 4, p.paper)
            else:
                p.disc(x + 22, cy, 20, p.accent)
    return "逐枚计数"


def compose_evidence(c, slide, direction, medium, variation):
    """Add a complete evidence page above the common footer. Return its layout."""
    if bool(slide.cards) == bool(slide.metrics) or len(slide.cards or slide.metrics) > 4:
        raise LayoutError("Evidence pages need 1–4 cards or 1–4 metrics")
    page = _Page(c, slide, direction, medium)
    quantified = _quantities(page)
    # Repeated measurements retain the same scale. Procedural cards keep
    # their order clear, including in long sequences split across slides.
    if quantified:
        scaler, values = quantified
        layouts = [lambda p: scaler(p, values)]
    elif slide.slide_type in ("comparison", "compare", "contrast") and page.n >= 2:
        if direction == "dossier":
            layouts = [_docket]
        elif page.n == 2 and direction != "swiss":
            layouts = [_pair]
        else:
            layouts = [_register]
    elif page.n == 1:
        layouts = {"dossier": [_docket], "editorial": [_spread],
                   "swiss": [_register]}.get(direction, [_focus])
    elif slide.slide_type in ("process", "timeline", "roadmap", "steps") and not page.metrics:
        layouts = {"cinema": [_focus, _route], "editorial": [_spread, _route],
                   "swiss": [_register, _docket], "dossier": [_docket, _register],
                   "atlas": [_plate, _docket]}.get(direction, [_route])
    else:
        layouts = {"cinema": [_focus, _spread], "editorial": [_spread, _register],
                   "swiss": [_register, _focus], "dossier": [_docket, _plate],
                   "atlas": [_plate, _docket], "spatial": [_route, _plate]}[direction]
    if variation % 2:
        layouts = layouts[::-1]
    # Try another composition before reducing the amount of information.
    start = len(c.nodes)
    for draw in dict.fromkeys(layouts + [_register]):
        try:
            return draw(page)
        except LayoutError:
            del c.nodes[start:]
    raise LayoutError("Evidence page needs pagination: " + slide.title)
