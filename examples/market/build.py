"""Rebuild the five editable briefs. Only the Python standard library is required.

The studies were drawn on a 1600 × 900 artboard. Page scales it to PrettyPPT's
1440 × 810 canvas. Keep the bottom 67 artboard units clear for the demo footer.
"""
from contextlib import contextmanager
from math import cos, radians, sin
from pathlib import Path
import json


def scaled(n):
    return round(n * .9, 2)


class Page:
    def __init__(self, title, background, notes):
        self.elements = []
        self.data = dict(title=title, background=background, notes=notes, elements=self.elements)
        self.rotation = None

    @contextmanager
    def tilt(self, x, y, degrees):
        """Rotate several editable shapes about the same artboard point."""
        self.rotation = (x, y, degrees)
        try:
            yield
        finally:
            self.rotation = None

    def add(self, kind, x, y, w, h, **attributes):
        if self.rotation:
            cx, cy, degrees = self.rotation
            a = radians(degrees)
            dx, dy = x + w / 2 - cx, y + h / 2 - cy
            x = cx + dx * cos(a) - dy * sin(a) - w / 2
            y = cy + dx * sin(a) + dy * cos(a) - h / 2
            attributes['rotation'] = degrees
        self.elements.append(dict(kind=kind, x=scaled(x), y=scaled(y), w=scaled(w), h=scaled(h), **attributes))

    def text(self, text, x, y, w, size, color, bold=False, align='left', font='PingFang SC', leading=1.29):
        line_height = scaled(size * leading)
        extra = max(.09, 1.27 - leading)  # Descender room for large CJK display text.
        h = line_height * (text.count("\n") + 1) / .9 + extra * size + 1
        self.add('text', x, y, w, h, text=text, size=scaled(size), color=color,
                 bold=bold, align=align, font=font, line_height=line_height)

    def rect(self, x, y, w, h, color):
        self.add('rect', x, y, w, h, color=color)

    def image(self, name, alt, x, y, w, h):
        self.add('image', x, y, w, h, path='assets/' + name, alt=alt, crop=True)


def save(code, title, audience, style, pages):
    brief = dict(title='桥西菜场 · ' + title, audience=audience, cover=False, is_demo=True,
                 purpose='用同一晚的虚构记录，讨论夜场试营方案。', mode='free', style_id=style)
    dumps = lambda item: json.dumps(item, ensure_ascii=False)
    # One line per element keeps coordinates easy to inspect in a diff.
    out = json.dumps(brief, ensure_ascii=False, indent=2)[:-2] + ',\n  "sections": [\n'
    sections = []
    for page in pages:
        lines = ['      ' + dumps(k) + ': ' + dumps(v) for k, v in page.data.items() if k != 'elements']
        elements = ',\n'.join('        ' + dumps(v) for v in page.elements)
        lines.append('      "elements": [\n' + elements + '\n      ]')
        sections.append('    {\n' + ',\n'.join(lines) + '\n    }')
    out += ',\n'.join(sections) + '\n  ]\n}\n'
    Path(__file__).with_name(code + '.json').write_bytes(out.encode('utf-8'))


def facilities():
    ink, paper, lime = '#111E25', '#F4F5ED', '#D0FA3D'
    pages = []

    def plan(title, label, note, bg=paper, fg=ink):
        p = Page(title, bg, note)
        pages.append(p)
        for i in range(5):
            with p.tilt(68 + i * 10, 51, 20):
                p.rect(65 + i * 10, 40, 6.5, 22, fg)
        p.text('菜场收摊后再开三小时', 138, 34, 460, 21, fg, True)
        p.text('场地组  /  ' + label, 560, 34, 480, 20, fg, align='center')
        p.text('动线观测   /   ' + str(len(pages)).zfill(2), 1160, 34, 376, 20, fg, align='right')
        p.rect(64, 86, 1472, 1.5, fg)
        return p

    def pin(page, label, x, y, size):
        page.text(label, x - 23, y - .65 * size, 46, size, ink, True, 'center', 'Arial')

    p = plan('停售以后，还过了多久？', '首晚记录', '首晚只记录了三个时刻。各环节的耗时仍需现场测量。建筑和路线均为示意。')
    p.image('market.png', '菜场轴测示意，标出起点与装车点', 526, 114, 1074, 704)
    pin(p, 'A', 825.6, 592.3, 21)
    pin(p, 'B', 1397.2, 706.3, 21)
    p.text('停售以后，\n还过了多久？', 64, 124, 470, 67, ink, True)
    p.rect(64, 328, 366, 186, lime)
    p.text('38', 53, 310, 303, 200, ink, True, 'center', 'Helvetica Neue', 1.08)
    p.text('分钟', 320, 439, 110, 37, ink, True)
    for i, (time, label) in enumerate([('18:00', '夜场开始'), ('21:00', '停止售卖'), ('21:38', '清运车离场')]):
        y = 561 + i * 75
        p.rect(64, y, 456, 1.5, '#81928B')
        p.text(time, 66, y + 7, 240, 41, ink, True, font='Helvetica Neue')
        p.text(label, 260, y + 17, 255, 25, ink, align='right')
    p.data['footer'] = '首晚只记录了三个时刻，收摊各环节耗时未知。场地与动线均为示意。'

    p = plan('第一笔，从摊前记起', '摊位出发点', '给垃圾桶贴编号。记录人站在摊前，桶被推离时看表。', lime)
    p.image('kiosk.png', '摊位示意，推车旁的编号桶为观测对象', 60, 90, 910, 733)
    pin(p, 'A', 667, 620.8, 28)
    p.text('第一笔，\n从摊前记起', 1002, 133, 548, 66, ink, True)
    p.text('下一晚，选定一个摊位。', 1002, 359, 534, 32, ink, True)
    p.text('给一桶待清运的垃圾贴上编号，\n跟着这桶垃圾走到装车点。', 1002, 430, 534, 29, ink, leading=1.7)
    p.rect(1002, 573, 534, 2, ink)
    p.text('A  /  垃圾桶离开摊位', 1002, 600, 534, 25, ink, True)
    p.text('— — : — —', 1000, 656, 535, 82, ink, font='Helvetica Neue')
    p.data['footer'] = '记录人站在摊前，桶被推离时看表。摊位结构示意。'

    p = plan('沿同一条动线，记下到达时刻', '场内转运', '以同一只桶的启运和到达时刻作差，只计桶在场内的转运时间。', ink, paper)
    p.image('route.png', '俯视示意，观测对象从指定摊位沿单一路径到达装车点', 60, 212, 1060, 580)
    pin(p, 'A', 375, 707, 23)
    pin(p, 'B', 968, 490, 23)
    p.text('沿同一条动线，记下到达时刻', 64, 118, 1440, 57, paper, True)
    p.text('B  /  装车点', 1152, 281, 384, 32, lime, True)
    p.text('同一只桶到达时，\n再记一次时间。', 1152, 358, 384, 30, paper, leading=1.7)
    p.text('— — : — —', 1152, 478, 405, 65, lime, font='Helvetica Neue')
    p.rect(1152, 609, 384, 1, '#5F716E')
    p.text('两次记录相减，就能算出\n这桶垃圾在场内走了多久。', 1152, 642, 384, 25, paper, leading=1.64)
    p.data['footer'] = '起点与终点使用同一桶号，记录人提前对表。平面与路线示意。'

    p = plan('最后一笔，在出口记', '离场边界', '在同一条出口线观察整辆车通过的时刻。单桶转运和整场清运的时长需要区分。')
    p.image('exit.png', '出口立面示意，清运车正要越过出口线', 60, 203, 1490, 394)
    pin(p, 'C', 975, 261, 24)
    p.text('最后一笔，在出口记', 64, 116, 900, 61, ink, True)
    p.text('首晚清运车离场', 1010, 132, 526, 25, ink, align='right')
    p.text('21:38', 919, 171, 617, 178, ink, True, 'right', 'Helvetica Neue', 1.21)
    p.text('C  /  车尾越过出口线时记时', 65, 618, 695, 32, ink, True)
    p.text('下次同时记下停售时间和离场时间，\n就能和首晚的 38 分钟比较。', 65, 681, 696, 27, ink, leading=1.59)
    p.rect(780, 622, 1, 155, '#81928B')
    p.text('A → B  只代表这桶垃圾的转运耗时', 832, 618, 700, 31, ink, True)
    p.text('从这桶垃圾到达装车点到整车离场，\n还发生了什么，需要现场另记。', 832, 681, 698, 27, ink, leading=1.59)
    p.data['footer'] = '离场时间以车尾越过同一条出口线为准。出口与车辆示意。'
    for i, p in enumerate(pages):
        p.rect(64, 830, 1472, 1.5, paper if i == 2 else ink)
    save('E', '收摊以后，时间花在哪儿？', '场地方', 'C1', pages)



def residents():
    ink, gold, paper = '#071513', '#FFC37C', '#F9F1DF'
    note = '两张场景图由 AI 生成，仅用于示范氛围与机位。实际议事请换成可核对时间和地点的现场记录。'

    def frame(title, time, desc, image, alt):
        p = Page(title.replace('\n', ''), ink, note)
        p.image(image, alt, 0, 0, 1600, 829)
        p.text('桥西菜场　 /　 试营第一晚', 88, 68, 750, 25, paper)
        p.text(time, 84, 300, 440, 72, gold, font='Georgia')
        p.text(title, 80, 412, 590, 74, paper, True, font='Songti SC', leading=1.34)
        p.text(desc, 88, 758, 945, 25, paper)
        p.data['footer'] = 'AI 情境图'
        return p

    a = frame('收摊的时候，\n她又开了灯。', '18:00', '六个摊位，试着多开三小时。',
              'opening.jpg', 'AI 情境图，傍晚摊主开灯准备继续营业')
    b = Page('九点，算结束了吗？', ink, '停在这里，请听众先说出自己理解的“结束”。')
    b.text('停 止 售 卖', 0, 96, 1600, 27, gold, align='center')
    b.text('21', 224, 146, 520, 345, paper, align='right', font='Georgia')
    b.text(':', 705, 188, 190, 270, gold, align='center', font='Georgia')
    b.text('00', 867, 146, 520, 345, paper, font='Georgia')
    b.rect(0, 591, 1600, 1, '#516F65')
    b.add('ellipse', 793, 584, 14, 14, color=gold)
    b.text('九点，算结束了吗？', 0, 648, 1600, 57, paper, align='center', font='Songti SC')
    c = frame('清运车\n开出了菜场。', '21:38', '离停止售卖，已经过去了 38 分钟。',
              'departure.jpg', 'AI 情境图，空置走道尽头隐约可见红色车灯')
    dark, accent = '#223933', '#9C411E'
    d = Page('下次的告示上，能不能写两个时间？', '#EFE9D9', '供邻里讨论的草案。首晚清运车离场时间不代表此后的承诺时间。')
    d.image('aisle.jpg', 'AI 情境图，清场后的走道', 0, 0, 466, 829)
    d.text('桥西菜场 · 邻里议事', 556, 72, 760, 26, dark)
    d.rect(1372, 64, 116, 54, accent)
    d.text('拟  稿', 1372, 72, 116, 26, '#FFF6DC', True, 'center')
    d.text('下次的告示上，\n能不能写两个时间？', 550, 172, 955, 69, dark, True, font='Songti SC', leading=1.32)
    for y, width, color in [(430, 2, dark), (520, 1, '#91A094'), (609, 2, dark)]:
        d.rect(554, y, 941, width, color)
    d.text('停止售卖', 558, 451, 410, 35, dark)
    d.text('21:00', 1092, 447, 255, 41, dark, align='right', font='Georgia')
    d.text('拟维持', 1368, 463, 121, 24, dark, align='right')
    d.text('清运车最晚离场', 558, 539, 490, 35, accent)
    d.text('待商议', 1112, 539, 377, 35, accent, align='right')
    d.text('首晚的记录只能告诉我们车何时离开。\n大家希望几点以前完成清运？',
           558, 657, 902, 27, dark, leading=1.55)
    d.data['footer'] = 'AI 情境图'
    save('A', '九点结束，指的是什么？', '居民', 'C8', [a, b, c, d])


def vendors():
    green, cream, yellow, red = '#104D3D', '#FFF5D7', '#EFF867', '#C84224'
    ink, paper = '#153F35', '#FFF8E4'

    def header(page, title):
        page.text(title, 75, 49, 900, 25, cream)
        page.text('20:30 — 21:00', 970, 49, 555, 25, cream, True, 'right', 'Arial')
        page.rect(75, 103, 1450, 1, '#94AA89')

    def barcode(page, x, y, width, height):
        bars = [2, 5, 1, 3, 1, 1, 4, 2, 5, 2, 3, 1, 2, 3, 2, 1, 5]
        gaps = [2, 2, 3, 2]
        step = width / (sum(bars) + 4 * sum(gaps))
        for i, bar in enumerate(bars):
            page.rect(x, y, step * bar, height, ink)
            x += (bar + gaps[i % 4]) * step

    def ticket(page, x, y, angle, stamp=False, k=1, shadow='#0A382E'):
        with page.tilt(x + 82 * k, y + 106 * k, angle):
            page.rect(x + 4 * k, y + 9 * k, 164 * k, 213 * k, shadow)
            page.rect(x, y, 164 * k, 213 * k, paper)
            page.text('桥西　　夜场', x, y + 14*k, 164*k, 17*k, ink, True, 'center')
            page.rect(x + 13*k, y + 47*k, 138*k, 1.4*k, '#98AC95')
            page.text('1 单', x, y + 55*k, 164*k, 44*k, ink, True, 'center')
            page.rect(x + 13*k, y + 120*k, 138*k, 1.5*k, ink)
            page.text('20:30–21:00', x, y + 128*k, 164*k, 16*k, ink, True, 'center', 'Arial')
            barcode(page, x + 20*k, y + 161*k, 124*k, 29*k)
            if stamp:
                page.rect(x + 122*k, y + 40*k, 36*k, 36*k, red)
                page.text('甲', x + 122*k, y + 42*k, 36*k, 23*k, paper, True, 'center')

    a = Page('六个摊主，都值得等吗？', green, '每张示意小票代表最后半小时的一笔成交。订单量本身不能说明利润。')
    header(a, '桥西菜场　/　摊主碰头会')
    a.text('最后半小时，', 73, 169, 594, 51, cream, True)
    a.text('12', 48, 194, 506, 329, yellow, True, font='Helvetica Neue', leading=1.1)
    a.text('单', 466, 392, 214, 109, yellow, True)
    a.text('六个摊主，\n都值得等吗？', 70, 603, 640, 58, cream, True)
    for i, angle in enumerate([4, -6, 2, 9, -9, 3, -5, -4, 2, -6, 9, -8]):
        ticket(a, 735 + i % 4 * 195, 146 + i // 4 * 222, angle, k=.97)

    b = Page('先把小票，按摊位分开。', green, '九单来自甲摊。其余三单的具体分配未知，不给它们编造摊位号。')
    header(b, '先把小票，按摊位分开。')
    b.text('甲摊', 75, 143, 130, 38, cream)
    b.text('9 单', 203, 143, 193, 38, yellow, True)
    b.text('其余五摊合计', 1140, 143, 282, 38, cream)
    b.text('3 单', 1410, 143, 140, 38, yellow, True)
    b.rect(1100, 140, 2, 503, '#668F7F')
    for i, angle in enumerate([-6, 3, -2, 6, -9, 8, 2, -5, 4]):
        ticket(b, 83 + i % 5 * 197 + i // 5 * 82, 229 + i // 5 * 194, angle, True, .93)
    for x, y, angle in [(1160, 229, -6), (1352, 229, 8), (1256, 423, 1)]:
        ticket(b, x, y, angle, k=.93)
    b.rect(77, 670, 1446, 2, '#B2CBB8')
    b.text('每四张小票，就有三张出自同一个摊位。', 77, 708, 1460, 45, cream, True)

    c = Page('至少有两个摊，等了半小时，一单也没等到。', '#ECE6CF', '五个摊位分享三单，至多三家有成交。因此至少两家一单未开。')
    c.text('其余五个摊位　 /　 合计三单', 102, 90, 742, 30, green)
    c.text('至少有两个摊，\n等了半小时，', 91, 218, 809, 86, green, True, leading=1.26)
    c.text('一单也没等到。', 91, 435, 815, 86, red, True, leading=1.26)
    for x, y, angle in [(928, 115, -10), (1206, 166, 13), (1020, 356, -1)]:
        ticket(c, x, y, angle, k=1.44, shadow='#D1C6A7')
    c.rect(100, 691, 1398, 2, '#234932')
    c.text('三单最多落在三个不同的摊位上。具体是哪几家，现有记录看不出来。', 100, 720, 1410, 27, green)

    d = Page('最后半小时，谁愿意留？', green, '下一轮以自愿延时为提议，记录单量和工时，给下一次讨论提供依据。')
    d.rect(0, 0, 840, 831, '#E8F35F')
    d.text('下一个试营夜　 /　 现场商议', 73, 90, 710, 30, green)
    d.text('最后半小时，\n谁愿意留？', 73, 234, 720, 100, green, True, leading=1.18)
    d.text('建议把选择交给每个摊主。\n留下的摊，单独记单、记工时。', 73, 599, 716, 33, green, leading=1.6)
    with d.tilt(1210, 420, 3):
        d.rect(926, 92, 591, 699, '#092D24')
        d.rect(914, 74, 591, 699, '#FAF3D9')
        d.text('夜场意向单', 960, 119, 498, 50, ink, True)
        d.text('桥西菜场　/　每摊一张', 960, 207, 498, 25, ink)
        d.rect(960, 258, 495, 2, ink)
        for i, line in enumerate(['摊位号　____________', '□　20:30 收摊', '□　愿意营业到 21:00', '□　还想再聊聊']):
            d.text(line, 960, 301 + i * 88, 503, 34, ink)
        for i in range(4):
            barcode(d, 960 + i*124, 664, 119, 48)
    save('B', '最后半小时，谁愿意留？', '摊主', 'C1', [a, b, c, d])



def business():
    paper, ink, blue = '#F0F3F6', '#111933', '#1539BB'
    white, sky = '#FFFFFF', '#B1D7FF'

    def header(page, title, right, fg=ink):
        page.text(title, 80, 50, 880, 25, fg, True)
        page.text(right, 969, 50, 551, 25, fg, True, 'right')
        page.rect(80, 109, 1440, 2, fg)

    a = Page('再开半小时，还差几单才保本？', '#112FA8', '本页按每单贡献 8 元、新增固定开支 120 元测算。两者均为假设。')
    header(a, '桥西菜场　 /　 夜间延时决策', '测算范围　20:30 – 21:00', white)
    a.text('再开半小时，\n还差几单才保本？', 75, 196, 927, 94, white, True, leading=1.25)
    a.text('3', 962, 153, 370, 355, sky, True, 'center', 'Helvetica Neue', 1.13)
    a.text('单', 1320, 367, 187, 95, sky, True)
    a.text('首晚 6 个摊位共成交 12 单。\n按本次假设，至少需要 15 单。', 85, 544, 1040, 36, '#D1E5FF', leading=1.55)
    a.rect(80, 713, 1440, 1, '#9CBBEF')
    a.text('仅测算最后半小时的新增收支', 80, 750, 627, 25, white)
    a.text('假设每单贡献 8 元，新增固定开支 120 元', 761, 750, 759, 25, white, align='right')

    b = Page('12 单贡献的 96 元，能覆盖多少开支？', paper, '按统一尺度画出 96 元和 24 元，各占固定开支的 80% 和 20%。')
    header(b, '收支拆解　 /　 六摊合计', '测算　02')
    b.text('12 单贡献的 96 元，能覆盖多少开支？', 78, 147, 1444, 65, ink, True)
    b.rect(80, 284, 1440, 2, ink)
    b.text('新增固定开支　120 元', 838, 303, 682, 27, ink, align='right')
    b.rect(80, 368, 1152, 202, blue)
    b.rect(1232, 368, 288, 202, '#F4DFD7')
    b.text('96', 110, 405, 192, 96, white, True, font='Helvetica Neue')
    b.text('元　已覆盖 80%', 250, 460, 674, 32, white, True)
    b.text('缺 24 元', 1232, 431, 288, 57, '#76280D', True, 'center')
    b.text('12 单 × 每单 8 元', 81, 595, 688, 27, ink, True)
    b.text('24 元 ÷ 每单 8 元 ＝ 3 单', 775, 595, 745, 27, ink, True, 'right')
    b.rect(80, 713, 1440, 1, '#A2ACBE')
    b.text('每单贡献指销售额扣除食材、包装等随单发生的成本后，可用于支付固定开支的金额。', 80, 750, 1440, 26, ink)

    c = Page('每单多贡献 2 元，结果就变了。', paper, '固定开支保持 120 元，固定单量为 12 单，只改变每单贡献。三种数值均用于情景测算。')
    header(c, '假设检验　 /　 同样卖出 12 单', '测算　03')
    c.text('每单多贡献 2 元，结果就变了。', 78, 144, 1440, 65, ink, True)
    c.rect(80, 440, 1440, 100, '#DBE6FF')
    rows = [
        ['每单贡献', '12 单总贡献', '保本所需单量', '扣除 120 元后'],
        ['6 元', '72 元', '20 单', '−48 元'],
        ['8 元　原假设', '96 元', '15 单', '−24 元'],
        ['10 元', '120 元', '12 单', '正好保本'],
    ]
    for i, row in enumerate(rows):
        y = 240 + i * 100
        c.rect(80, y + 99, 1440, 1, ink if not i else '#9AA9C4')
        for j, label in enumerate(row):
            bold = i == 2 or (i == 3 and j == 3)
            color = '#505E76' if not i else blue if bold else ink
            c.text(label, 92 + 360 * j, y + (42 if not i else 21), 336, 25 if not i else 39, color, bold,
                   'right' if j else 'left')
    c.text('先核实每单贡献。', 81, 739, 295, 27, ink, True)
    c.text('目前只有单量记录，还不能判断首晚实际盈亏。', 333, 739, 1160, 27, ink)

    d = Page('建议改为自愿延时，再算一次。', paper, '下一轮分开记录销售和支出，复盘后再讨论是否延时。')
    d.rect(0, 0, 708, 830, '#102462')
    d.rect(72, 72, 564, 2, white)
    d.text('下一晚　 /　 待决议', 72, 96, 564, 27, white)
    for i, line in enumerate(['建议改为', '自愿延时，', '再算一次。']):
        d.text(line, 72, 246 + i * 100, 569, 76, sky if i == 1 else white, True)
    d.text('少开几个摊，场地开支未必会降。\n下一晚要把账分开记。', 72, 625, 575, 27, '#D6E5FF', leading=1.7)
    d.text('交给现场的两项记录', 794, 92, 700, 27, ink)
    items = [('摊主记每单贡献', '记录销售额、食材与包装等成本。'), ('场方记延时开支', '分开记录人工、照明、清运的新增费用。')]
    for i, (title, desc) in enumerate(items):
        y = 178 + i * 214
        d.rect(794, y, 726, 3, ink)
        d.text('0' + str(i + 1), 794, y + 30, 79, 44, blue, True, font='Helvetica Neue')
        d.text(title, 872, y + 28, 643, 44, ink, True)
        d.text(desc, 872, y + 112, 643, 28, '#414F67')
    d.rect(794, 644, 726, 1, '#98A7BD')
    d.text('复盘时再决定，是否保留最后半小时。', 794, 679, 726, 30, ink, True)
    save('C', '再开半小时，还差几单才保本？', '经营者', 'W5', [a, b, c, d])


def campaign():
    blue, red, paper = '#0F2991', '#F7260C', '#FFEDB5'

    def canopy(page, x, y, w, h, n, ink):
        step = w / (n * 2)
        for i in range(n):
            page.rect(x + i*step*2, y, step, h, ink)

    a = Page('下班后，菜场见。', '#FFEDB2', '红色番茄和蓝色摊篷构成识别色，食物内部藏着小菜场。番茄版画为 AI 概念插图。')
    a.image('poster.jpg', '一颗红色木刻番茄，果肉中藏着小菜场', 607, 0, 993, 795)
    a.text('桥西菜场　／　夜场企划', 67, 60, 591, 32, blue, True)
    a.text('下班后，\n菜场见。', 50, 176, 681, 151, blue, True, leading=1.05)
    a.text('番茄晚市　18:00 — 21:00', 71, 615, 595, 36, blue, True)
    canopy(a, 0, 794, 1600, 36, 10, blue)
    a.data['footer'] = 'AI 概念插图'

    b = Page('跟着番茄走。', blue, '将同一个图形缩小到导视牌和摊位号牌，保证远近两个尺度都能辨认。')
    b.text('从街口到摊位　 /　 导视提案', 70, 56, 1010, 28, paper)
    b.text('跟着番茄走。', 66, 106, 853, 71, paper, True)
    b.text('街口看箭头\n进场认摊号', 1151, 59, 371, 27, paper, align='right', leading=1.6)
    with b.tilt(514, 464, -7):
        b.rect(114, 325, 826, 319, '#071756')
        b.rect(101, 305, 826, 319, paper)
        b.image('tomato.jpg', '番茄主图', 121, 374, 276, 184)
        b.text('晚市', 419, 392, 241, 96, blue, True)
        b.text('→', 624, 325, 295, 192, blue, True, 'center', 'Arial')
    with b.tilt(1276, 467, 7):
        b.rect(1128, 256, 315, 460, '#071756')
        b.rect(1118, 237, 315, 460, paper)
        canopy(b, 1118, 237, 315, 23, 5, red)
        b.text('桥西 · 番茄晚市', 1118, 278, 315, 26, blue, True, 'center')
        b.text('06', 1118, 312, 315, 172, blue, True, 'center', 'Helvetica Neue', 1.08)
        b.image('tomato.jpg', '番茄主图', 1153, 504, 244, 163)
    b.data['footer'] = 'AI 概念插图'

    c = Page('拎走一袋菜，也拎走今晚的菜单。', '#EF3016', '以一张可带走的食谱卡延续现场主题。')
    with c.tilt(385, 417, -7):
        c.rect(109, 110, 578, 655, '#941C0D')
        c.rect(96, 91, 578, 655, paper)
        c.text('番茄晚市', 139, 128, 212, 27, blue, True)
        c.text('今晚食谱　01', 369, 128, 262, 27, blue, True, 'right')
        c.image('tomato.jpg', '木刻番茄', 139, 177, 477, 318)
        c.text('番茄鸡蛋面', 139, 510, 487, 51, blue, True)
        c.rect(139, 594, 487, 3, blue)
        c.text('番茄炒出汁，添水煮面。\n淋入蛋液，煮熟，撒上葱花。', 139, 617, 490, 26, blue, leading=1.43)
    c.text('摊位随赠　 /　 一张食谱', 828, 124, 685, 29, paper)
    c.text('拎走一袋菜，\n也拎走\n今晚的菜单。', 819, 255, 748, 98, paper, True, leading=1.19)
    c.text('一张小卡，把晚市带进厨房。', 830, 722, 674, 31, paper)
    c.data['footer'] = 'AI 概念插图'

    d = Page('今晚，来拎一袋夏天。', '#FFEFBD', '最后一次让番茄重新长到画外，让观众只记住一句话。')
    canopy(d, 0, 0, 1600, 57, 10, blue)
    d.text('今晚，来拎一袋夏天。', 52, 98, 1540, 139, blue, True, leading=1.1)
    d.image('summer.jpg', '红色番茄版画局部', 299, 265, 996, 564)
    d.text('桥西菜场\n番茄晚市', 70, 688, 219, 39, blue, True, leading=1.53)
    d.text('18:00\n21:00', 1260, 686, 260, 48, blue, True, 'right', 'Helvetica Neue', 1.2)
    d.data['footer'] = 'AI 概念插图'
    save('D', '下班后，菜场见。', '活动策划', 'A6', [a, b, c, d])


if __name__ == '__main__':
    residents()
    vendors()
    business()
    campaign()
    facilities()
