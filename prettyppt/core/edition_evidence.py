"""Native, content-aware inner pages for the 26 named editions.

Choose a composition by the relationship between the items, then by edition.
The same statement is repeated only if it was repeated in the input. Geometry
is shared with PowerPoint. No slide here is rasterised into a background.
"""
from .evidence import (_Page, _docket, _focus, _pair, _percent, _plate,
                       _quantities, _register, _route, _spread)
from .layout import LayoutError, mix_color, readable_color


class _Sheet(_Page):
    """Two complementary text groups: heading and its supporting material."""

    def stack(self, fields, x, y, w, h, align="left", valign="middle", bg=None):
        start = len(self.c.nodes)
        super().stack(fields, x, y, w, h, align, valign, bg)
        if bg == self.accent:
            # Reverse out of saturated colour in the edition's paper tone.
            # Starting with the accent itself leaves grey on neon yellow.
            for node in self.c.nodes[start:]:
                node["color"] = readable_color(self.paper, bg, 7)

    def split(self, i, size=38, body=26):
        f = self.fields(i, size, body)
        cut = 1 if self.metrics else 2
        return f[:cut], f[cut:]

    def ordinal(self, i, x, y, w, h, size=60, bg=None):
        self.stack([("%02d" % (i + 1), "index", size, 16)], x, y, w, h, "center", bg=bg)

    def tint(self, opacity):
        return mix_color(self.paper, self.accent, opacity)


def _branch(p):
    """Read from the common question on the left to its named branches."""
    x = 445
    p.title(65, 81, x-105, 528, 53)
    h = 664 / p.n
    start = 367 - h * (p.n - 1) / 2
    p.c.line(x-12, 367, 62, p.ink, 2)
    p.c.block(x+48, start, 2, h*(p.n-1), p.ink)
    for i in range(p.n):
        cy = start + h*i
        p.c.line(x+48, cy, 58, p.ink, 2)
        p.disc(x+49, cy, 7, p.accent)
        p.disc(x+49, cy, 3, p.paper)
        front, back = p.split(i, 43, 26)
        p.stack(front, 574, cy-h/2+9, 326, h-18)
        p.stack(back, 935, cy-h/2+9, 430, h-18)
    return "主张与分支"


def _foot(p):
    """The key observation and headline form one block above quieter notes."""
    p.c.block(0, 0, 1440, 405, p.ink)
    p.title(68, 49, 487, 300, 59, bg=p.ink)
    p.c.block(600, 62, 1, 283, p.rule)
    p.stack(p.fields(0, 89, 29), 653, 40, 712, 328, "right", bg=p.ink)
    step = 1340 / (p.n-1)
    for i in range(1, p.n):
        x = 70 + (i-1)*step
        p.c.block(x, 449, 57, 6, p.accent)
        p.stack(p.fields(i, 44, 26), x, 478, step-40, 246, valign="top")
    return "主视觉与页下注释"


def _reverse(p):
    """A right-hand headline. Short marginal notes identify the rows."""
    paper = p.tint(.09)
    p.c.block(952, 0, 488, 730, paper)
    p.c.block(952, 62, 4, 106, p.accent)
    p.title(1003, 54, 377, 616, 63, valign="top", bg=paper)
    h = 666/p.n
    for i in range(p.n):
        y = 34 + i*h
        if i:
            p.c.line(66, y, 841, p.rule)
        front, back = p.split(i, 46)
        p.stack(front, 66, y+10, 309, h-20)
        p.stack(back, 415, y+10, 489, h-20)
    return "右置边题与对读"


def _chapters(p):
    """Oversized folio numbers divide short, self-contained arguments."""
    p.title(71, 29, 1298, 120, 53)
    h = 555/p.n
    for i in range(p.n):
        y = 173 + h*i
        p.c.line(72, y, 1296, p.ink if i == 0 else p.rule, 3 if i == 0 else 1)
        p.ordinal(i, 71, y+9, 146, h-18, 87)
        a, b = p.split(i, 42, 27)
        p.stack(a, 259, y+9, 403, h-18)
        p.stack(b, 704, y+9, 663, h-18)
    return "大号章节索引"


def _clock(p):
    """Parallel horizontal labels surround a single, connected vertical path."""
    p.title(70, 21, 1300, 120, 52, align="center")
    h = 559/p.n
    x = 619
    p.c.block(x-1, 163+h/2, 2, h*(p.n-1), p.accent)
    for i in range(p.n):
        y = 163+h*i
        cy = y+h/2
        p.disc(x, cy, 21, p.accent)
        p.disc(x, cy, 14, p.paper)
        p.disc(x, cy, 6, p.ink)
        front, back = p.split(i, 39, 27)
        p.stack(front, 71, y+6, 492, h-12, "right")
        p.stack(back, 680, y+6, 687, h-12)
    return "时间轴与执行说明"


def _swatch(p):
    """Three reading passes: headline, values/terms, then qualifications."""
    p.title(69, 42, 1298, 152, 67)
    p.c.block(0, 227, 1440, 214, p.accent)
    step = 1340 / p.n
    for i in range(p.n):
        x = 70 + i*step
        front, back = p.split(i, 53, 27)
        p.stack(front, x, 243, step-38, 182, bg=p.accent)
        p.stack(back, x, 475, step-38, 240, valign="top")
    return "通栏色带与图注"


def _spine(p):
    """Annotated timeline with free-standing labels above each stop."""
    p.title(70, 29, 1300, 125, 56)
    h = 558/p.n
    for i in range(p.n):
        y = 169+i*h
        cy = y+h/2
        if i+1 < p.n:
            p.c.block(168, cy, 2, h, p.ink)
        p.disc(169, cy, 35, p.paper)
        p.disc(169, cy, 30, p.accent)
        p.ordinal(i, 140, cy-29, 58, 58, 27, bg=p.accent)
        a, b = p.split(i, 37, 27)
        p.stack(a, 260, y+9, 402, h-18)
        p.stack(b, 701, y+9, 667, h-18)
    return "顺序编号与纵向动线"


def _stair(p):
    """Stepped chapter markers show order only. No fictitious data axis."""
    p.title(70, 36, 1299, 123, 52)
    stride = 1310 / p.n
    for i in range(p.n):
        x = 70+i*stride
        cy = 234+i*39
        if i:
            p.c.block(x-4, cy-39, 4, 39, p.accent)
        p.c.line(x-4, cy, stride, p.accent, 4)
        p.ordinal(i, x, cy-67, 78, 65, 49)
        p.stack(p.fields(i, 37, 26), x, cy+30, stride-37, 691-cy, valign="top")
    return "依次展开的阶梯"


def _index(p):
    """Keep the original identifier/dimension on the left, verdict on the right."""
    p.c.block(0, 0, 310, 728, p.tint(.12))
    p.title(351, 37, 1015, 133, 54)
    h = 523 / p.n
    for i in range(p.n):
        y = 195 + h*i
        p.c.line(56, y, 1313, p.ink if i == 0 else p.rule, 3 if i == 0 else 1)
        f = p.fields(i, 35, 26)
        first = f[:1] if f[0][0] else [("%02d" % (i+1), "index", 41, 20)]
        p.stack(first, 55, y+6, 221, h-12, "right", bg=p.tint(.12))
        p.stack(f[1:2], 351, y+6, 387, h-12)
        p.stack(f[2:], 778, y+6, 590, h-12)
    return "索引栏与对应说明"


def _ribbon(p):
    """Separate times, work and outcomes on opposite sides of one baseline."""
    p.title(70, 45, 1286, 123, 51)
    stride = 1340 / p.n
    p.c.line(70, 385, 1298, p.ink, 2)
    for i in range(p.n):
        x = 70 + i*stride
        a, b = p.split(i, 38, 25)
        p.stack(a, x, 194, stride-40, 155, valign="bottom")
        p.c.block(x, 379, 14, 14, p.accent)
        p.stack(b, x, 425, stride-40, 286, valign="top")
    return "横轴上下对读"


def _agenda(p):
    """The time or topic stays in a dark margin; thread the outcome separately."""
    p.title(68, 37, 1300, 115, 55)
    p.c.block(68, 188, 451, 536, p.ink)
    h = 536/p.n
    for i in range(p.n):
        y = 188+h*i
        if i:
            p.c.line(95, y, 393, p.rule)
            p.c.line(555, y, 813, p.rule)
        a, b = p.split(i, 34, 24)
        p.stack(a, 94, y+9, 400, h-18, bg=p.ink)
        if p.metrics or not b[-1][0]:
            p.stack(b, 555, y+8, 813, h-16)
        else:
            p.stack(b[:1], 555, y+8, 556, h-16)
            p.stack(b[1:], 1139, y+8, 229, h-16, "right")
    return "日程与交付对照"


def _orbit(p):
    """Set the lead inside a lens; the support stays outside on a level baseline."""
    p.disc(317, 367, 276, p.tint(.10))
    p.disc(317, 367, 256, p.paper)
    p.disc(317, 367, 237, p.tint(.12))
    p.stack(p.fields(0, 66, 25), 137, 218, 360, 298, "center", bg=p.tint(.12))
    p.title(668, 56, 699, 182, 52)
    h = 448/(p.n-1)
    for i in range(1,p.n):
        y = 268+(i-1)*h
        p.c.line(671, y, 695, p.rule)
        a, b = p.split(i, 36, 24)
        p.stack(a, 671, y+6, 270, h-12)
        p.stack(b, 971, y+6, 396, h-12)
    return "圆形聚焦与边注"


def _marquee(p):
    """Hero on one side of a hinge; headline and short deck notes on the other."""
    p.c.block(0, 0, 710, 728, p.accent)
    p.title(60, 44, 589, 251, 58, bg=p.accent)
    p.c.line(62, 340, 118, readable_color(p.paper, p.accent), 6)
    p.stack(p.fields(0, 79, 29), 62, 365, 586, 328, valign="bottom", bg=p.accent)
    h = 664/(p.n-1)
    for i in range(1,p.n):
        y = 32+(i-1)*h
        if i > 1:
            p.c.line(783, y, 586, p.rule)
        p.stack(p.fields(i, 41, 25), 783, y+12, 586, h-24)
    return "半幅海报与纵向附注"


def _bulletin(p):
    """A lead on the left, an inverted headline and remaining entries on the right."""
    p.title(61, 42, 413, 263, 50)
    p.c.line(65, 344, 414, p.ink, 4)
    p.stack(p.fields(0, 72, 27), 64, 369, 414, 330)
    p.c.block(538, 44, 839, 656, p.tint(.09))
    h = 612/(p.n-1)
    for i in range(1,p.n):
        y = 66+(i-1)*h
        if i > 1:
            p.c.line(573, y, 765, p.rule)
        a, b = p.split(i, 37, 24)
        p.stack(a, 574, y+9, 300, h-18, bg=p.tint(.09))
        p.stack(b, 912, y+9, 425, h-18, bg=p.tint(.09))
    return "头条与侧版"


def _mast(p):
    """One large value, followed by a single run of smaller measurements."""
    p.title(67, 37, 517, 298, 64)
    p.c.block(635, 48, 1, 267, p.rule)
    p.stack(p.fields(0, 90, 28), 690, 32, 672, 324, "right")
    p.c.line(67, 385, 1305, p.ink, 3)
    stride = 1340/(p.n-1)
    for i in range(1,p.n):
        x = 68 + (i-1)*stride
        if i > 1:
            p.c.block(x-16, 415, 1, 291, p.rule)
        p.stack(p.fields(i, 45, 26), x, 421, stride-38, 286, valign="top")
    return "跨栏焦点与次级读数"


def _bands(p, percentages=None):
    """The data columns share a caption baseline below the main band."""
    p.title(70, 30, 1272, 134, 58)
    stride = 1340/p.n
    for i in range(p.n):
        x = 70 + i*stride
        a, b = p.split(i, 51, 26)
        p.stack(a, x, 209, stride-40, 180, valign="bottom")
        if percentages is None:
            p.c.line(x, 415, stride-40, p.accent, 6)
        else:
            p.c.line(x, 415, stride-40, p.rule, 12)
            if percentages[i]:
                p.c.line(x, 415, (stride-40) * percentages[i] / 100, p.accent, 12)
        p.stack(b, x, 451, stride-40, 246, valign="top")
    return "分栏百分比对照" if percentages is not None else "共用基线的分栏读数"


def _reverse_ledger(p):
    """Measurement label and context first. The value is the final column."""
    p.title(71, 24, 1295, 139, 57)
    h = 535/p.n
    for i in range(p.n):
        y = 182+i*h
        p.c.line(71, y, 1297, p.rule if i else p.ink, 1 if i else 4)
        f = p.fields(i, 50, 29)
        p.stack(f[1:2], 71, y+8, 341, h-16)
        p.stack(f[2:], 454, y+8, 498, h-16)
        p.stack(f[:1], 986, y+8, 382, h-16, "right")
    return "条件在前与尾列读数"


def _quad(p):
    """Four entries occupy a continuous field. Two are read on each baseline."""
    p.title(71, 39, 1295, 127, 55, align="center")
    p.c.line(71, 189, 1296, p.ink, 2)
    p.c.line(71, 451, 1296, p.rule)
    p.c.block(719, 223, 1, 466, p.rule)
    for i in range(4):
        x = 71 + (i%2)*688
        y = 207 + (i//2)*260
        a, b = p.split(i, 49, 25)
        p.stack(a, x, y, 266, 221)
        p.stack(b, x+288, y, 316, 221)
    return "四项并读"


# The order within each edition is proposal, measurement, process. Adjacent
# pages use contrasting reading paths rather than a single re-coloured grid.
_EDITION = {
    "W1": (_focus,    _orbit,          _route),
    "W2": (_branch,   _reverse_ledger, _agenda),
    "W3": (_marquee,  _bands,          _spine),
    "W4": (_spread,   _mast,           _reverse),
    "W5": (_bulletin, _register,       _ribbon),
    "W6": (_index,    _quad,           _stair),
    "W7": (_swatch,   _marquee,        _chapters),
    "W8": (_plate,    _focus,          _clock),
    "C1": (_docket,   _index,          _spine),
    "C2": (_foot,     _swatch,         _stair),
    "C3": (_agenda,   _quad,           _clock),
    "C4": (_branch,   _register,       _reverse),
    "C5": (_orbit,    _spread,         _ribbon),
    "C6": (_bands,    _docket,         _route),
    "C7": (_reverse,  _reverse_ledger, _index),
    "C8": (_reverse,  _plate,          _clock),
    "A1": (_mast,     _bulletin,       _route),
    "A2": (_spread,   _quad,           _chapters),
    "A3": (_agenda,   _foot,           _spine),
    "A4": (_plate,    _swatch,         _ribbon),
    "A5": (_bulletin, _orbit,          _index),
    "A6": (_chapters, _plate,          _stair),
    "A7": (_marquee,  _reverse,        _clock),
    "A8": (_swatch,   _focus,          _spine),
    "A9": (_foot,     _agenda,         _route),
    "A10":(_index,    _foot,           _docket),
}
_SERIF = {"W4", "C7", "C8", "A1", "A2", "A3", "A4"}
_COUNT = {"C1", "C5", "C6", "W6", "A6"}

# Each alternative retains the primary reading direction or its typographic
# cue. Keep successive pages in the same family even when they change tempo.
_COMPANION = {
    _branch: _reverse, _reverse: _branch, _marquee: _foot, _foot: _marquee,
    _spread: _bulletin, _bulletin: _spread, _docket: _index, _index: _docket,
    _swatch: _bands, _bands: _swatch, _register: _reverse_ledger,
    _reverse_ledger: _register, _plate: _orbit, _orbit: _plate,
    _mast: _focus, _focus: _mast, _quad: _agenda, _agenda: _chapters,
    _chapters: _agenda,
}
_NEXT_STEP = {
    _route: _stair, _stair: _ribbon, _ribbon: _route, _clock: _spine,
    _spine: _clock, _reverse: _docket, _docket: _reverse,
    _index: _agenda, _agenda: _chapters, _chapters: _index,
}


def _choices(p, code, scenario, variation):
    proposal, measurement, process = _EDITION[code]
    if p.n == 1:
        if code in _SERIF:
            yield _spread
        elif code in _COUNT:
            yield _docket
        yield _focus
        yield _register
        return
    # Interpret units conservatively. A list of dissimilar KPIs is never
    # transformed into a quantitative ranking, even if it contains numbers.
    if p.metrics:
        quantity = _quantities(p)
        if quantity:
            renderer, values = quantity
            if renderer == _percent and measurement in (_bands, _quad, _swatch, _foot, _marquee):
                yield lambda page: _bands(page, values)
            yield lambda page: renderer(page, values)
    if p.s.slide_type in ("comparison", "contrast", "compare"):
        if p.n == 2:
            yield _pair
        if p.n == 4 and measurement in (_quad, _plate, _orbit):
            yield _quad
        if measurement in (_bands, _swatch, _agenda, _index):
            yield measurement
        yield _register
        yield _index
        return
    if p.metrics:
        if variation % 2:
            yield _COMPANION[measurement]
        yield measurement
        yield _reverse_ledger
    elif p.s.slide_type in ("process", "timeline", "roadmap", "steps"):
        if variation % 2:
            yield _NEXT_STEP[process]
        yield process
        yield _agenda
    else:
        # Use actual group tags to recognise an ordered procedure. Do not
        # rearrange arbitrary user material simply because it is a course.
        phased = all((item.tag or "").upper().startswith(("STEP ", "ERA ", "阶段")) for item in p.items)
        if phased and scenario in ("training_deck", "keynote_speech"):
            # Emphasise the sequence instead of isolating the first step.
            ordered = {_foot: _ribbon, _orbit: _route, _marquee: _stair,
                       _mast: _spine, _focus: _clock, _plate: _chapters}
            if proposal in ordered:
                yield ordered[proposal]
        if variation % 2:
            yield _COMPANION[proposal]
        yield proposal
    yield _register
    yield _docket


def draw_evidence(c, s, code, scenario, medium, variation):
    """Lay out a complete evidence page. Leave the canvas intact on failure."""
    if code not in _EDITION:
        raise LayoutError("Unknown edition: " + str(code))
    if bool(s.cards) == bool(s.metrics) or len(s.cards or s.metrics) > 4:
        raise LayoutError("Expected 1–4 cards or 1–4 metrics")
    # Video safe margins are handled once by the edition renderer.
    direction = "editorial" if code in _SERIF else "dossier" if code in _COUNT else "swiss"
    p = _Sheet(c, s, direction, "meeting" if medium == "video" else medium)
    start = len(c.nodes)
    for layout in dict.fromkeys(_choices(p, code, scenario, variation)):
        if layout == _quad and p.n != 4:
            continue
        try:
            return layout(p)
        except LayoutError:
            del c.nodes[start:]
    raise LayoutError("Evidence needs another page: " + s.title)
