"""PowerPoint art direction layered behind the shared editable geometry."""

from pathlib import Path

from .layout import COVER_LAYOUTS, contrast_ratio, mix_color, readable_color


def native_ink(theme):
    """Some swatches describe panel text, which disappears on the canvas."""
    for color in (theme.text_color, theme.secondary_accent):
        if contrast_ratio(color, theme.bg_color) >= 4.5:
            return color
    return readable_color(theme.text_color, theme.bg_color)


def chart_colors(theme):
    # Avoid using identical series fills when the secondary and ink coincide.
    bg = theme.bg_color
    colors = []
    for candidate in (theme.accent_color, theme.secondary_accent, native_ink(theme),
                      "#106BDA", "#DA6617", "#009980"):
        color = readable_color(candidate, bg, 3.0)
        if all(_distance(color, previous) >= 72 for previous in colors):
            colors.append(color)
        if len(colors) == 3:
            break
    return colors


def _distance(a, b):
    return sum(abs(int(a[i:i+2], 16) - int(b[i:i+2], 16)) for i in (1, 3, 5))


def native_nodes(pres, slide, nodes):
    """Use native shapes so themes, labels, and panels remain editable.

    Do not decorate user-defined layouts. All coordinates use the same
    1440 x 810 grid as compose(). Panels precede their text in the z-order.
    """
    if pres.mode == "free" or slide.layout == "custom" or slide.elements or "variation" in slide.art:
        return nodes

    theme = pres.theme
    bg = theme.bg_color
    ink = native_ink(theme)
    accent, secondary = theme.accent_color, theme.secondary_accent
    back = []

    def block(x, y, w, h, color, kind="rect"):
        back.append(dict(kind=kind, x=x, y=y, w=w, h=h, color=color))

    def photo(name, x, y, w, h):
        path = Path(__file__).resolve().parents[1] / "assets" / (name + ".jpg")
        if path.is_file():
            back.append(dict(kind="image", path=str(path), x=x, y=y, w=w, h=h, crop=True))

    layout = slide.layout
    if layout == "cover_stage":
        # Low-contrast concentric discs retain room for long titles.
        for i in range(4):
            d = 650 - i * 96
            block(1014 - d/2, 392 - d/2, d, d,
                  mix_color(bg, accent, .04 + .025 * i), "ellipse")
        block(100, 95, 105, 6, accent)
    elif layout == "cover_report":
        band = secondary if contrast_ratio(secondary, bg) > 3 else ink
        block(0, 0, 1440, 80, band)
        block(88, 250, 10, 194, accent)
    elif layout == "cover_split":
        block(820, 0, 620, 810, secondary if theme.id == "dopamine_coral_cobalt" else accent)
        block(880, 323, 102, 7, ink)
    elif layout == "cover_editorial":
        photo("architecture" if theme.id == "editorial_split" else "editorial", 88, 449, 552, 275)
        block(730, 505, 607, 3, accent)
    elif layout == "cover_brief":
        block(0, 0, 308, 708, mix_color(bg, accent, .14))
        block(0, 0, 308, 14, accent)
    elif layout == "cover_impact":
        block(0, 517, 434, 203, accent)
        block(434, 517, 158, 203, secondary)
    elif layout == "cover_framework":
        block(88, 56, 102, 54, accent)
        block(190, 56, 35, 54, secondary)
        block(1244, 572, 104, 104, accent, "ellipse")
    elif layout == "cover_quiet":
        photo("ink", 88, 80, 336, 434)
        block(1162, 562, 178, 3, accent)
    else:
        block(0, 0, 1440, 10, accent)
        block(88, 735, 1264, 2, mix_color(bg, ink, .2))
        if layout == "brief":
            block(0, 10, 279, 246, mix_color(bg, accent, .11))
        if layout in ("matrix", "contrast", "comparison", "feature_columns",
                      "editorial_columns", "quiet_columns", "timeline"):
            # Use measured title positions so split pages and staggered columns
            # have exactly the same panel alignment as their text.
            for heading in (n for n in nodes if n.get("role") == "card_heading"):
                x, y, w = (heading[k] for k in ("x", "y", "w"))
                block(x, y - 11, w, 4, accent)
        if layout in ("metric_ledger", "metric_rows", "ledger", "steps", "roadmap", "numbered_rows"):
            count = len(slide.metrics or slide.cards)
            if count:
                y = 292 + ((95 if slide.metrics else 90) if slide.body else 0)
                height = (714 - y) / count
                for i in range(0, count, 2):
                    block(70, y + i * height - 8, 1300, height, mix_color(bg, accent, .075))

    # Native text sits on the canvas or on the specific panel behind it.
    for node in nodes:
        if node["kind"] != "text":
            continue
        surface = bg
        if layout == "cover_split" and node["x"] >= 820:
            surface = back[0]["color"]
        elif layout == "cover_brief" and node["x"] < 308 and node["y"] < 708:
            surface = back[0]["color"]
        elif layout == "cover_stage" and node["y"] < 720:
            surface = back[3]["color"]
        elif layout not in COVER_LAYOUTS:
            for shape in back:
                if (shape["x"] <= node["x"] < shape["x"] + shape["w"]
                        and shape["y"] <= node["y"] < shape["y"] + shape["h"]):
                    surface = shape["color"]
        color = ink if node["color"] == theme.text_color else node["color"]
        if node.get("role") in ("page_number", "footer"):
            color = mix_color(surface, color, .70)
        node["color"] = readable_color(color, surface)
    return back + nodes
