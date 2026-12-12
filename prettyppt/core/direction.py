"""Art direction for real briefs. A direction controls the geometry of pages.
Keep the original slide fields editable and recompute the composition on render.
"""
from collections import Counter
from pathlib import Path
import re

from .layout import readable_color, contrast_ratio, units

# Paper, type, signal, second ink. Custom swatches come from an explicit -t.
DIRECTIONS = {
    "cinema": ("电影叙事", "在场景和留白间切换，给观众时间观察、猜测和回看。", "#0B1A19", "#F6EDDA", "#FFB669", "#94BFB4"),
    "editorial": ("杂志专题", "从主标题进入细节，交替使用跨栏、图注和大幅引文。", "#F7F1E6", "#211F1B", "#BD3723", "#274B93"),
    "dossier": ("调查档案", "把问题与凭据分开，按线索逐一核对原始材料和数字。", "#104C3D", "#FFF6DE", "#EAFE74", "#BFDACE"),
    "atlas": ("科学图鉴", "用标本、索引和细部说明，把对象和特征一一对应。", "#F1EEE3", "#163B36", "#A43A23", "#356B62"),
    "spatial": ("空间追踪", "从整体移动到局部，沿着同一条路径追踪位置和环节。", "#101F27", "#F4F5ED", "#D2FC3B", "#91C8DB"),
    "swiss": ("瑞士数据", "先看判断和差距，再沿着相同的基线比较条件与结果。", "#F1F4FA", "#101C39", "#173BB2", "#B83414"),
}
MEDIA = {"stage": "现场演讲", "video": "视频录制", "reading": "独立阅读", "meeting": "会议决策"}
PREFERENCES = {
    "brand_proposal": "editorial cinema spatial", "portfolio": "editorial cinema atlas",
    "keynote_speech": "cinema editorial swiss", "product_launch": "cinema atlas dossier",
    "training_deck": "atlas spatial cinema", "research_report": "dossier swiss editorial",
    "strategy_deck": "spatial swiss editorial", "business_review": "swiss dossier spatial",
    "annual_review": "swiss editorial dossier", "pitch_deck": "swiss cinema dossier"
}
IMAGE_GUIDES = {
    "scene": "取能交代人物、环境和时间的远景。主体放在视觉重心，四边留出裁切余量。",
    "evidence": "用可核对的原始记录或实测截图，保留条件与关键数值，先遮掉隐私。不要生成替代证据。",
    "compare": "用同机位、同尺度的前后图，锁定裁切范围，注明变化条件。",
    "diagram": "按真实结构画分解图或路径图，只标出本页要解释的部件和方向。",
    "product": "保留产品完整轮廓和比例，选一处能说明用途的材质或操作细节。",
    "detail": "从上一幅图取局部，放大本页需要观察的细节，保持方向一致。",
    "identity": "提取题材里的形状与色彩，用同一符号连接主画面和实际应用。",
    "none": "让标题与正文承担这页。去掉不能增加信息的装饰图。"
}
INTENTS = {"cover": "交代主题与听众", "context": "建立情境", "problem": "引出问题", "solution": "说明做法",
           "process": "沿着步骤理解过程", "comparison": "对齐条件，找出区别", "evidence": "核对依据",
           "closing": "收束到下一步行动", "decision": "明确需要做的选择", "question": "停下来让听众判断"}


def recommend(brief, scenario_id=None):
    """Rank alternatives without changing any source claims or their order."""
    from .planner import infer_scenario
    purpose = brief.get("purpose", "")
    title = brief.get("title", "")
    scenario = scenario_id or brief.get("scenario_id")
    if scenario in (None, "auto"):
        scenario = infer_scenario(purpose, title)[0]
    context = " ".join((title, purpose, brief.get("audience", ""))).lower()
    sections = brief["sections"]
    preferred = []
    for terms, key in ((r"测评|横评|调查|核查|实测|评测|audit", "dossier"),
                       (r"路线|空间设计|动线|物流|建筑|场地|转运", "spatial"),
                       (r"实验|科普|图鉴|生物|原理", "atlas"),
                       (r"视频|纪录|故事|演讲|发布会", "cinema"),
                       (r"财经|财务|经营|决策|保本", "swiss"),
                       (r"杂志|出版|专题|品牌|作品", "editorial")):
        if re.search(terms, context):
            preferred.append(key)
    if sum(bool(s.get("metrics") or s.get("chart") or s.get("table")) for s in sections) * 2 >= len(sections):
        preferred.append("swiss")
    if any(s.get("image_role") == "evidence" for s in sections):
        preferred.append("dossier")
    if any(s.get("image_url") for s in sections):
        preferred.extend(["cinema", "editorial"])
    return list(dict.fromkeys(preferred + PREFERENCES.get(scenario, "editorial swiss atlas").split()))[:3]


def medium_for(brief, override=None):
    choice = override or brief.get("medium")
    if choice is None:
        context = brief.get("purpose", "")
        for expr, key in (("视频|录制|口播", "video"), ("自读|阅读|转发", "reading"),
                          ("现场|演讲|课堂|发布会", "stage")):
            if re.search(expr, context):
                return key
        return "meeting"
    if choice not in MEDIA:
        raise ValueError("medium must be one of " + ", ".join(MEDIA))
    return choice


def configure(deck, brief, direction, medium, use_style):
    if direction not in DIRECTIONS:
        raise ValueError("Unknown direction: " + str(direction))
    name, summary, paper, ink, signal, second = DIRECTIONS[direction]
    t = deck.theme
    if not use_style:
        t.bg_color, t.text_color, t.accent_color, t.secondary_accent = paper, ink, signal, second
        t.name_zh = name
        t.mode = "dark" if contrast_ratio(paper, "#FFFFFF") > 4.5 else "light"
    if brief.get("palette_from"):
        from PIL import Image
        with Image.open(Path(brief["palette_from"]).expanduser()) as im:
            im.thumbnail((128, 128))
            palette = im.convert("RGB").quantize(colors=12).convert("RGB").getcolors()
        # Weight saturation so a white wall doesn't take precedence over a subject.
        count, color = max(palette, key=lambda item: item[0] ** .45 * (max(item[1]) - min(item[1]) + 1))
        t.accent_color = "#%02X%02X%02X" % color
    for field in ("text_color", "accent_color", "secondary_accent"):
        setattr(t, field, readable_color(getattr(t, field), t.bg_color))
    if not brief.get("palette_from") and contrast_ratio(t.text_color, t.accent_color) < 1.15:
        t.accent_color = readable_color(signal, t.bg_color)
    deck.decisions["direction"] = dict(id=direction, name=name, description=summary, medium=medium,
                                        medium_name=MEDIA[medium], palette="image" if brief.get("palette_from")
                                        else "style" if use_style else "direction")
    deck.decisions["design_principle"] = summary


def kind_of(s):
    if s.slide_type == "cover":
        return "cover"
    for attr in ("image_url", "metrics", "cards", "table", "chart", "bullets"):
        if getattr(s, attr):
            return attr
    return "text"


def picture_plan(s, key):
    role = s.art.get("image_role")
    if (s.table or s.chart or s.metrics) and not role:
        return s.art.get("image_brief") or "对齐单位与口径，让数据本身成为主图。无需另加氛围照。"
    if not role:
        role = {"evidence": "evidence", "process": "diagram", "comparison": "compare",
                "problem": "detail", "cover": "scene", "context": "scene"}.get(s.slide_type)
    role = role or ("product" if s.image_url else "none")
    guide = IMAGE_GUIDES[role]
    if s.art.get("image_brief"):
        guide = s.art["image_brief"] + " " + guide
    if s.image_url:
        fit = "居中满裁" if s.art.get("image_role") == "scene" and key == "cinema" and not s.art.get("fallback") else "保留全图"
        return fit + "。 " + guide
    if role != "none":
        return "可补素材。 " + guide
    return guide


def review(deck):
    """Review the actual geometry. Keep findings separate from slide content."""
    from .layout import compose
    info = deck.decisions.get("edition") or deck.decisions["direction"]
    pages, signatures, notices = [], [], []
    images = Counter(s.image_url for s in deck.slides if s.image_url)
    for i, s in enumerate(deck.slides):
        nodes = compose(deck, s, i)
        warnings = []
        shape = tuple((n["kind"], round(n["x"]/80), round(n["y"]/80), round(n["w"]/80))
                      for n in nodes if n.get("role") not in ("footer", "page_number"))
        if len(signatures) >= 2 and shape == signatures[-1] == signatures[-2] and not s.art.get("series"):
            warnings.append("连续三页构图相似。若无意做同尺度对比，可改用局部或停顿。")
        signatures.append(shape)
        if s.image_url and images[s.image_url] > 1 and not s.art.get("series"):
            warnings.append("这张图在多页出现。确认每次使用都有新的观察重点。")
        if s.art.get("image_role") == "evidence":
            if not s.image_url:
                warnings.append("原始证据图待补。当前仅展示已有资料。")
            if not s.sources:
                warnings.append("证据图没有来源说明，使用前请核对。")
        if (s.table or s.chart or s.metrics) and not s.sources and not deck.is_demo:
            warnings.append("建议补充数据口径与出处。")
        if s.art.get("fallback"):
            warnings.append("原构图放不下，已改为宽幅版式。")
        amount = sum(units(n["text"]) for n in nodes if n["kind"] == "text" and n.get("role") not in ("footer", "page_number"))
        if amount > (110 if info["medium"] in ("stage", "video") else 250):
            warnings.append("这页文字较密。可将背景材料移到备注，保留关键限定。")
        guide = picture_plan(s, info["id"])
        if "edition" in deck.decisions:
            from .editions import picture_note
            guide = picture_note(deck, s, nodes, guide)
        pages.append(dict(layout=s.art["composition"], image=guide,
                          intent=s.art.get("intent") or INTENTS.get(s.slide_type, s.title), warnings=warnings))
    if len(pages) >= 5 and len(set(signatures)) < 3 and not all(s.art.get("series") for s in deck.slides):
        notices.append("整稿的阅读节奏相近，可以考虑变化景别，或增加一页结论。")
    info.update(pages=pages, warnings=notices)
    return info
