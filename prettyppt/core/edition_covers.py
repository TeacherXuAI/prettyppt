"""Original title plates for the 26 named editions.

Only the three supplied text fields are typeset. Nothing is baked into a
background image. A photo is optional and may be cropped, so callers should
pass concept artwork here and keep evidence on a dedicated uncropped page.
"""
import math
import re
from functools import lru_cache

from .layout import LayoutError, mix_color, readable_color, typeset_display, units, phrase_boundaries


# Keep common Chinese heading units and proper names together, including an
# unbroken "2027–2029" range. Long identifiers still fall back to character fit.
_PHRASE = re.compile(
    r"[A-Za-z0-9]+(?:[.,/–%-][A-Za-z0-9]+)*|[一二三四五六七八九十两]+[人年月日周]|"
    r"生成式|白皮书|工作坊|结构化|全球化|创造力|作品集|空间音频|"
    r"工作流|操作系统|智能体|总结|目标|业绩|项目|行业|年度|大区|商业|"
    r"系统化|数字化|全球|区域|跨区域|企业|重塑|真实|克制|渗透率|视觉|传播|市场|"
    r"融资|路演|客户|交付|增长|评审|团队|时代|品牌|全案|焕新|提案|运营|"
    r"经营|复盘|报告|方案|战略|规划|耳机|发布|大会|管理|行动|计划|"
    r"效率|系统|分析|课程|设计|产品|创意|实战|组织|工作|用户|体验"
)
_NO_START = "，。；：！？、）》】”’…,.!?:;% ·的儿)]}"
_NO_END = "（《【“‘([{与和到从及的"


@lru_cache(maxsize=512)
def _breaks(text, count):
    """Candidate breakpoints per paragraph. Reused across size iterations."""
    invalid = {i for m in _PHRASE.finditer(text) for i in range(m.start()+1, m.end())}
    invalid.update(phrase_boundaries(text)[0])
    breaks = []
    for i in range(1, len(text)):
        a, b = text[i-1], text[i]
        if i not in invalid and a not in _NO_END and b not in _NO_START:
            if text[:i].endswith("· "):
                bonus = 26
            elif a in "，：。！？、；":
                bonus = 14
            elif b in "与和到从为":
                bonus = 4
            else:
                bonus = 2 if a == " " else 0
            breaks.append((i, bonus))
    # The geometry permits at most a few display lines. Use dynamic programming
    # rather than testing thousands of possible 3- and 4-line permutations.
    target = units(text)/count
    previous = {0: (0, [])}
    for line in range(count):
        following = {}
        for end, bonus in ([(len(text), 0)] if line == count-1 else breaks):
            options = []
            for start, (cost, lines) in previous.items():
                if end <= start:
                    continue
                phrase = text[start:end]
                width = units(phrase)
                score = cost + (width-target)**2 - bonus + (9 if width < 2 else 0)
                options.append((score, lines+[phrase]))
            if options:
                following[end] = min(options)
        previous = following
    return previous.get(len(text), (None, []))[1]


def _lines(text, capacity, prefer_phrases):
    result = []
    for part in text.split("\n"):
        if units(part) <= capacity:
            result.append(part)
            continue
        count = int(math.ceil(units(part) / capacity))
        if len(part) <= 75 and count <= 4:
            lines = _breaks(part, count)
            if lines and all(units(line) <= capacity for line in lines):
                result.extend(lines)
                continue
            if prefer_phrases:
                return []  # try a slightly smaller size before breaking words
        result.extend(typeset_display(part, capacity, True))
    return result


class _Plate:
    """Geometry common to the editable HTML and PowerPoint compositions."""

    def __init__(self, canvas, slide, photo):
        self.c, self.s, self.photo = canvas, slide, photo
        self.bg = canvas.theme.bg_color
        self.ink = readable_color(canvas.theme.text_color, self.bg)
        self.mark = canvas.theme.accent_color
        self.alt = canvas.theme.secondary_accent
        self.rule = mix_color(self.ink, self.bg, .64)
        self.rect = canvas.block

    def oval(self, x, y, w, h, color, angle=0):
        self.c.payload("ellipse", x, y, w, h, color=color, rotation=angle)

    def dot(self, x, y, r, color):
        self.oval(x-r, y-r, 2*r, 2*r, color)

    def bar(self, x, y, w, h, angle, color):
        """Rotate native rectangles around a shared centre."""
        self.c.payload("rect", x-w/2, y-h/2, w, h, color=color, rotation=angle)

    def image(self, x, y, w, h):
        if self.photo:
            self.c.payload("image", x, y, w, h, path=str(self.photo),
                           crop=True, alt=self.s.title)
            return True
        return False

    def _type(self, role, value, box, size, align="left", color=None,
              paper=None, serif=False, bold=False):
        if not value:
            return
        x, y, w, h = box
        title = role == "title"
        minimum = 30 if title else 17 if role == "subtitle" else 14
        paragraphs = value.split("\n")
        max_width = max(map(units, paragraphs))
        font = "Songti SC" if serif else "PingFang SC"
        if value.isascii():
            font = "Georgia" if serif else "Arial"
        ink = readable_color(color or self.ink, paper or self.bg)
        # Balance all lines, including Chinese subtitles. Prefer scaling down
        # a little to splitting short phrases or an author's deliberate break.
        for pt in range(size, minimum-1, -1):
            leading = round(pt * (1.22 if title else 1.37), 2)
            capacity = w / (pt * 1.045)
            if pt > minimum and capacity < max_width <= capacity * 1.21 and pt > size * .80:
                continue
            if title and pt > size*.82 and 2*capacity < max_width <= 2.38*capacity:
                continue
            if (len(paragraphs) > 1 and pt > minimum and max_width > capacity
                    and max_width <= w / (minimum * 1.045) and len(paragraphs) * leading <= h):
                continue
            if units(value) - value.count("\n") > capacity * int(h / leading):
                continue
            lines = _lines(value, capacity, pt > minimum and (title or pt > size*.8))
            if not lines:
                continue
            height = leading * len(lines)
            if height <= h and all(units(line) <= capacity + .001 for line in lines):
                self.c.text("\n".join(lines), x, y + (h-height)/2, w, height, pt,
                            ink, bold, align, role, font=font, line_height=leading)
                return
        raise LayoutError("Cover " + role + " is too long: " + value[:40])

    def head(self, box, size=88, **options):
        self._type("title", self.s.title, box, size, bold=True, **options)

    def sub(self, box, size=30, **options):
        self._type("subtitle", self.s.subtitle, box, size, **options)

    def brow(self, box, size=19, **options):
        options.setdefault("color", self.mark)
        self._type("eyebrow", self.s.eyebrow, box, size, bold=True, **options)


# Western editorial traditions -------------------------------------------------

def _titanium(p):
    if not p.image(365, 14, 710, 380):
        # An eccentric machined rim. No made-up product rendered in the dark.
        for i in range(16):
            p.oval(404 + i*8, 55 + i*5, 632 - 16*i, 300 - 9*i,
                   mix_color("#E7E9EE", p.bg, (i/15)**.42), -14)
        p.oval(449, 99, 545, 241, p.bg, -14)
    p.brow((120, 399, 1200, 54), align="center")
    p.head((66, 462, 1308, 171), 103, align="center")
    p.sub((141, 640, 1158, 88), 28, color="#D9D9E1", align="center")
    return "暗场聚光"


def _institution(p):
    navy = "#082F55"
    p.rect(0, 0, 1440, 533, navy)
    p.rect(0, 528, 1440, 5, "#BC9E67")
    p.rect(93, 87, 88, 2, "#D3B581")
    p.brow((211, 61, 1066, 55), color="#EDD5A3", paper=navy)
    for i in range(12):
        p.rect(1330+i*9, 0, 2, 515-i*21, mix_color(navy, "#FFF0D5", .15+i/50))
    p.head((90, 185, 1187, 273), 91, color="#FFFFFF", paper=navy, serif=True)
    p.sub((92, 570, 1070, 122), 32)
    return "藏蓝函套"


def _silicon(p):
    blue, azure = "#574CFA", "#60E1ED"
    p.rect(780, 192, 633, 458, azure)
    p.rect(813, 154, 627, 462, blue)
    if not p.image(855, 114, 585, 459):
        p.rect(855, 114, 585, 459, "#E4E4FF")
        for n in range(5):
            p.oval(929+n*25, 156+n*37, 362, 191, blue if n % 2 == 0 else azure, -19)
        p.dot(1160, 412, 46, "#FFFDFB")
    p.brow((80, 100, 649, 77))
    p.head((74, 186, 660, 330), 90)
    p.sub((80, 549, 630, 149), 28)
    return "错层样片"


def _couture(p):
    if not p.image(0, 0, 664, 733):
        p.rect(0, 0, 664, 733, "#DBCCB6")
        p.oval(81, 61, 478, 584, "#E9DCBE", -19)
        p.oval(100, 155, 358, 560, "#191710", 21)
        p.oval(222, 139, 349, 498, "#977445", 38)
        p.oval(261, 176, 279, 413, "#DBCCB6", 38)
    p.rect(705, 47, 1, 626, "#B4A485")
    p.brow((765, 62, 593, 87), 18, align="right")
    p.head((754, 202, 610, 303), 82, serif=True, align="right")
    p.rect(1224, 547, 138, 2, p.mark)
    p.sub((779, 575, 581, 129), 27, align="right", serif=True)
    return "侧页画册"


def _swiss(p):
    red = "#D72329"
    p.rect(61, 58, 1297, 10, p.ink)
    p.dot(220, 255, 155, red)
    p.brow((448, 111, 895, 71), 21)
    p.sub((448, 216, 887, 160), 36)
    p.head((58, 429, 1320, 280), 114)
    return "头版红点"


def _industry(p):
    dark, signal = "#21262A", "#FF5A12"
    p.rect(42, 41, 1356, 654, dark)
    p.rect(47, 46, 1346, 644, "#E6EAEE")
    p.rect(52, 52, 1336, 74, dark)
    for i in range(11):
        p.bar(1056+i*28, 89, 13, 53, 21, signal)
    p.brow((88, 57, 908, 61), color="#F8F9F9", paper=dark)
    p.head((90, 188, 639, 287), 82, color=dark, paper="#E6EAEE")
    p.sub((94, 513, 650, 132), 27, color=dark, paper="#E6EAEE")
    if not p.image(789, 169, 562, 468):
        for r, color in [(211, "#B9C0C5"), (200, dark), (187, "#626971"),
                         (172, "#D7DBDF"), (146, dark), (131, "#93989C"),
                         (118, "#B6BCC2"), (94, "#E6EAEE"), (34, signal)]:
            p.dot(1072, 403, r, color)
        for i in range(6):
            a = math.pi * i/3
            p.dot(1072+160*math.cos(a), 403+160*math.sin(a), 9, dark)
    return "工业铭牌"


def _cut(p):
    lime = "#E1FA16"
    p.rect(0, 0, 710, 339, lime)
    if not p.image(710, 0, 730, 339):
        p.rect(710, 0, 730, 339, "#363338")
        for i in range(4):
            p.bar(850+i*136, 170, 65, 310, 36, "#FBF7EE")
    p.sub((74, 43, 551, 223), 36, color="#101010", paper=lime)
    # Stagger narrow parallel rules across the seam of the photograph.
    for x in (679, 705, 731):
        p.bar(x, 171, 17, 326, 16, p.bg)
    p.head((71, 363, 1310, 254), 110)
    p.brow((80, 638, 1260, 56), 21, align="right")
    return "斜切跨栏"


def _aurora(p):
    # Nested native ellipses form a lit circular aperture with a deep centre.
    for i in range(19):
        size = 611 - 26*i
        color = mix_color("#12303F", "#45FCE1", (i/18)**2)
        p.oval(779+i*16, 53+i*11, size, size, color)
    p.dot(1127, 345, 58, "#D8FFF9")
    p.dot(1127, 345, 29, "#12303F")
    p.brow((77, 105, 641, 96), 18)
    p.head((71, 236, 660, 322), 87)
    p.sub((77, 599, 652, 120), 28, color="#A1E9EB")
    return "深海光圈"


# Workplace and presentation styles -------------------------------------------

def _folio(p):
    blue, mint = "#2259D9", "#41C8D0"
    p.rect(0, 0, 301, 709, blue)
    p.rect(301, 112, 17, 112, mint)
    # Equal-spacing file tabs identify a notebook, not a quantitative series.
    for i in range(4):
        p.rect(62, 83+i*37, 155, 13, mix_color(blue, "#FFFFFF", .90-i*.20))
    p.rect(62, 616, 15, 47, "#FFFFFF")
    p.rect(83, 616, 15, 47, mint)
    p.brow((390, 77, 960, 68), 21)
    p.head((381, 210, 980, 304), 86)
    p.rect(391, 558, 968, 2, p.rule)
    p.sub((391, 577, 960, 126), 31)
    return "蓝脊工作簿"


def _orange(p):
    orange = "#FD601F"
    p.rect(0, 0, 1440, 262, orange)
    if not p.image(854, 0, 586, 364):
        p.rect(854, 0, 586, 364, "#212021")
        for i in range(3):
            p.dot(983+151*i, 182, 84, ["#F36E28", "#F4AC4F", "#FFF0D3"][i])
    p.brow((72, 44, 722, 71), 20, color="#211106", paper=orange)
    p.rect(74, 157, 102, 22, "#231A13")
    p.rect(184, 157, 102, 22, "#FFEFD9")
    p.head((71, 294, 752, 381), 94)
    p.sub((858, 448, 478, 188), 30)
    return "橙底撞版"


def _ceremony(p):
    red, navy = "#B22A23", "#153761"
    p.rect(0, 0, 1440, 16, red)
    p.brow((148, 108, 1144, 70), 23, color=red, align="center")
    p.rect(137, 213, 1166, 4, red)
    p.rect(137, 224, 1166, 1, red)
    p.head((100, 241, 1240, 244), 81, color=navy, align="center", serif=True)
    p.sub((136, 509, 1168, 119), 32, align="center")
    p.rect(550, 686, 340, 3, navy)
    p.rect(685, 682, 70, 11, red)
    return "双线题签"


def _framework(p):
    p.brow((79, 61, 1020, 65), 20)
    p.rect(80, 141, 1280, 2, p.ink)
    p.head((74, 187, 930, 322), 91)
    p.sub((80, 576, 874, 120), 30)
    # A ruled matrix seen in perspective.
    for row in range(4):
        for col in range(4):
            fill = p.mark if row == 1 and col == 2 else mix_color(p.bg, p.ink, .13 + .1*(col+row))
            p.rect(1050 + col*80, 205 + row*99 + col*12, 70, 83, fill)
    return "矩阵侧标"


def _matcha(p):
    p.brow((98, 48, 1244, 59), 20, align="center")
    if not p.image(277, 129, 886, 303):
        p.rect(277, 129, 886, 303, "#E1E3CC")
        p.dot(720, 277, 108, "#E4BA64")
        for i in range(4):
            p.oval(330+183*i, 238, 215, 127, ("#426348", "#BCD192")[i%2], (-29, 18)[i%2])
    p.head((96, 457, 1248, 153), 85, align="center", serif=True)
    p.sub((185, 620, 1070, 99), 28, align="center")
    return "横幅明信片"


def _dialogue(p):
    green = "#0A895E"
    p.rect(71, 56, 1298, 2, p.rule)
    p.brow((131, 81, 1215, 71), 20, align="right")
    if not p.image(76, 205, 535, 443):
        p.oval(80, 196, 431, 335, "#99EAC6")
        p.dot(128, 535, 33, "#99EAC6")
        p.oval(218, 346, 384, 279, green)
        p.dot(590, 638, 27, green)
        for i in range(3):
            p.dot(344+i*66, 485, 14, "#E7FFF2")
    p.head((664, 193, 690, 281), 80)
    p.sub((667, 498, 683, 149), 29)
    for i in range(3):
        p.dot(683+i*38, 693, 9, green)
    return "会话开场"


def _obsidian(p):
    # A restrained, rule-engraved border surrounds the central title.
    gold = "#D6B479"
    p.rect(92, 77, 1256, 568, "#725E3C")
    p.rect(94, 79, 1252, 564, p.bg)
    for j in range(2):
        for i in range(8):
            x = (38 if j == 0 else 1200) + i*9
            color = mix_color(gold, p.bg, i/12)
            p.oval(x, 265, 128, 192, color, -22)
            p.oval(x+2, 267, 124, 188, p.bg, -22)
    p.brow((226, 134, 988, 73), 20, align="center")
    p.head((246, 235, 948, 245), 82, color=gold, serif=True, align="center")
    p.sub((210, 491, 1020, 113), 28, align="center")
    return "金线藏书票"


def _ink(p):
    # A vermilion sun over horizontal mist. Native ink silhouettes point
    # towards the right-aligned title and fold back into a small seal.
    p.dot(293, 259, 161, "#C44633")
    p.rect(75, 344, 535, 87, p.bg)
    for i, (x, y, w, h) in enumerate(((31, 351, 494, 18), (163, 377, 427, 23),
                                      (138, 408, 295, 12), (208, 443, 238, 15),
                                      (274, 481, 185, 8), (227, 518, 86, 6))):
        p.oval(x, y, w, h, mix_color("#516562", p.bg, .2 + i*.1))
    for i, (x, y, r) in enumerate(((447, 288, 39), (488, 165, 24), (565, 211, 17))):
        p.oval(x-r*1.76, y-r*.54, r*1.98, r*.24, p.ink, 31)
        p.oval(x-r*.08, y-r*.28, r*1.64, r*.24, p.ink, -21)
        p.oval(x-r*.3, y-r*.04, r*1.69, r*.15, p.ink, 4)
        p.dot(x+r*1.24, y+r*.05, r*.11, p.ink)
    p.oval(199, 598, 312, 3, p.rule)
    p.oval(293, 614, 145, 2, p.rule)
    p.rect(700, 99, 1, 534, p.rule)
    p.brow((753, 68, 603, 82), 18, align="right")
    p.head((745, 183, 617, 331), 84, align="right", serif=True)
    p.sub((760, 553, 593, 123), 27, align="right", serif=True)
    p.rect(1325, 695, 30, 30, "#AD3229")
    return "江上归雁"


# Colour-led editions ---------------------------------------------------------

def _film(p):
    black, amber = "#1C3033", "#FF873B"
    p.brow((81, 54, 1269, 60), 20)
    p.head((75, 122, 1292, 161), 94, serif=True)
    p.rect(74, 323, 777, 382, black)
    if not p.image(97, 361, 731, 306):
        p.rect(97, 361, 731, 306, "#B9D9DA")
        p.dot(361, 465, 68, amber)
        p.oval(150, 556, 626, 98, "#648787", -2)
    for i in range(13):
        for y in (335, 681):
            p.rect(104+i*58, y, 28, 11, "#EAE9D8")
    p.rect(893, 362, 52, 52, amber)
    p.sub((895, 447, 455, 223), 29)
    return "胶片样条"


def _ceramic(p):
    p.oval(766, 111, 592, 587, "#DEC2B9")
    # Wheel-thrown ceramic viewed from above, with a second glaze offset.
    for i, color in enumerate(("#572E2A", "#8B4336", "#C36E5E", "#EBA08D", "#EFC5B6")):
        p.dot(1034, 333, (290, 266, 251, 228, 202)[i], color)
    p.oval(905, 158, 322, 271, "#F8E3D1", -33)
    p.oval(832, 397, 277, 103, "#AC5844", 27)
    p.dot(1070, 272, 58, "#4C2622")
    p.brow((94, 96, 573, 111), 18)
    p.head((88, 204, 620, 327), 78, serif=True)
    p.sub((93, 568, 590, 134), 27, serif=True)
    return "陶色静物"


def _mint(p):
    wine, mint = "#6A1B33", "#A7E4CF"
    p.rect(43, 43, 1354, 659, wine)
    p.rect(65, 64, 1310, 616, mint)
    p.rect(67, 66, 1306, 612, wine)
    p.brow((129, 98, 1162, 77), 20, color=mint, paper=wine)
    p.head((121, 217, 1165, 255), 95, serif=True, color="#FFF6DA", paper=wine)
    p.rect(130, 510, 811, 2, mint)
    p.sub((128, 536, 912, 117), 28, color="#FFF6DA", paper=wine)
    for i in range(14):
        p.bar(1200, 550, 192, 23, i*180/14, mint)
    p.dot(1200, 550, 42, wine)
    return "薄荷压花"


def _forest(p):
    sand, violet = "#F3E7CA", "#B396FF"
    p.rect(75, 59, 651, 632, sand)
    if not p.image(100, 83, 601, 583):
        p.rect(100, 83, 601, 583, "#91AE85")
        for i in range(5):
            p.oval(203+i*29, 84+i*91, 340, 180, "#204B3B" if i % 2 else "#35634B", 27*(-1)**i)
        for i in range(4):
            p.dot(494+i*38, 174+i*40, 43, violet)
    p.brow((775, 86, 589, 79), 18, color=violet)
    p.head((772, 173, 597, 352), 80, color=sand, serif=True)
    p.sub((780, 553, 585, 143), 28, color=sand)
    p.dot(724, 525, 27, violet)
    return "森林标本"


def _wave(p):
    coral = "#FF8166"
    for i in range(12):
        shade = mix_color("#283F68", coral, i/11)
        p.oval(68+42*i, 88+7*i, 694, 180-8*i, shade, -7)
        p.oval(72+42*i, 91+7*i, 686, 174-8*i, p.bg, -7)
    p.brow((109, 312, 1190, 58), 21, align="right")
    p.head((105, 366, 1203, 219), 101, align="right")
    p.sub((313, 610, 990, 112), 29, align="right")
    return "珊瑚声波"


def _bauhaus(p):
    blue, red, yellow = "#1844B0", "#E53620", "#FFD238"
    p.dot(307, 219, 171, red)
    p.rect(126, 419, 349, 188, blue)
    p.rect(487, 42, 85, 565, yellow)
    p.rect(126, 620, 446, 67, p.ink)
    p.head((626, 54, 736, 362), 92)
    p.rect(636, 436, 730, 7, p.ink)
    p.sub((633, 471, 723, 140), 30)
    p.brow((632, 615, 720, 83), 18, color=blue)
    return "三原色构成"


def _acid(p):
    lime = "#C7F532"
    p.brow((74, 55, 1253, 71), 20)
    p.head((66, 134, 1275, 310), 122)
    p.sub((77, 493, 743, 186), 33)
    for i in range(6):
        p.bar(914+70*i, 581, 27, 217, 26, lime)
    return "酸橙快切"


def _poster(p):
    cream, blue = "#FFF1C6", "#10218F"
    p.rect(67, 48, 1300, 386, cream)
    p.head((101, 57, 1224, 352), 118, color=blue, paper=cream, align="center")
    if not p.image(871, 440, 496, 272):
        for i in range(3):
            p.dot(967+148*i, 577, 77, [blue, cream, blue][i])
    p.brow((73, 463, 747, 75), 20, color=blue)
    p.sub((72, 549, 743, 162), 32, color="#10163B")
    return "双色招贴"


def _emerald(p):
    ivory, tomato = "#FFF7DC", "#F84123"
    p.brow((78, 43, 1240, 62), 20, color=ivory)
    p.head((70, 127, 1282, 206), 98, color=ivory)
    p.rect(0, 370, 1440, 337, ivory)
    if not p.image(706, 393, 661, 293):
        p.dot(977, 539, 133, "#00683D")
        p.dot(1110, 539, 133, tomato)
        p.dot(1243, 539, 133, "#FDB746")
    p.dot(105, 453, 30, tomato)
    p.sub((78, 510, 562, 153), 31, color="#003C2C", paper=ivory)
    return "绿底朱印"


def _track(p):
    lime = "#C7FD41"
    # Horizontal lanes stop at a single fluorescent finish marker.
    p.brow((71, 91, 566, 104), 19)
    p.sub((749, 76, 611, 154), 29, color="#FFFFFF", align="right")
    p.head((72, 269, 1284, 265), 106, color="#FFFFFF")
    for i in range(4):
        p.rect(0, 574+i*35, 1440, 6, "#FFFFFF")
    p.bar(1042, 628, 91, 178, 25, lime)
    p.bar(1158, 628, 91, 178, 25, lime)
    p.bar(1274, 628, 91, 178, 25, lime)
    return "蓝底跑道"


_DESIGNS = {
    "W1": _titanium, "W2": _institution, "W3": _silicon, "W4": _couture,
    "W5": _swiss, "W6": _industry, "W7": _cut, "W8": _aurora,
    "C1": _folio, "C2": _orange, "C3": _ceremony, "C4": _framework,
    "C5": _matcha, "C6": _dialogue, "C7": _obsidian, "C8": _ink,
    "A1": _film, "A2": _ceramic, "A3": _mint, "A4": _forest, "A5": _wave,
    "A6": _bauhaus, "A7": _acid, "A8": _poster, "A9": _emerald, "A10": _track,
}


def draw_cover(c, s, code, photo=None):
    """Draw a named cover. Reserve the lower margin for the common footer."""
    if code not in _DESIGNS:
        raise LayoutError("Unknown cover edition: " + str(code))
    page = _Plate(c, s, photo)
    start = len(c.nodes)
    try:
        return _DESIGNS[code](page)
    except LayoutError:
        # A long audience line or subtitle may need the entire width. Preserve
        # every field and the chosen colourway instead of clipping in a gutter.
        del c.nodes[start:]
        page.brow((84, 38, 1272, 126), 20)
        page.rect(85, 175, 140, 9, page.mark)
        page.head((80, 195, 1280, 314), 83)
        page.sub((85, 524, 1269, 201), 29)
        return "宽幅长标题"
