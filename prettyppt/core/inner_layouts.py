"""Five Distinct Full-Canvas Inner-Page Layout Architectures for PrettyPPT.

Eliminates visual repetition across the 26 styles by giving each style family
its own structural geometry for every slide role (diagnosis, pillars, metrics,
comparison tables, timelines, and closing slides):

1. bento_grid          — Asymmetric Bento mosaic, flagship left + stacked right, tall KPI tower
2. editorial_magazine  — Serif pull-quote left + open dossier, horizontal ruled chapters, borderless KPI strip
3. swiss_modular       — Exposed Swiss grid, giant numerals, solid inverted header blocks, 2x2 poster + chart
4. executive_consulting— McKinsey/Goldman action exhibits, 4 KPIs + benchmark bars, boardroom roadmap
5. product_stream      — Connected STEP 1->2->3 workflow stream, 2x2 BI KPIs + tall curve, OKR progress rail
"""

import html
from hashlib import sha256
from typing import Dict, Any, List
from prettyppt.core.models import Presentation, Slide
from prettyppt.core.scenario_signals import get_scenario_meta


def _esc(val) -> str:
    return html.escape(str(val)) if val is not None else ""


def _field(obj, key: str, default=""):
    if isinstance(obj, dict):
        v = obj.get(key, default)
    else:
        v = getattr(obj, key, default)
    return default if v is None else v


def _card_dicts(cards) -> List[Dict[str, str]]:
    out = []
    for c in (cards or []):
        out.append({
            "title": _field(c, "title", ""),
            "desc": _field(c, "desc", ""),
            "tag": _field(c, "tag", ""),
            "metric": _field(c, "metric", ""),
        })
    return out


def _metric_dicts(metrics) -> List[Dict[str, str]]:
    out = []
    for m in (metrics or []):
        out.append({
            "label": _field(m, "label", ""),
            "value": _field(m, "value", ""),
            "delta": _field(m, "delta", ""),
            "subtext": _field(m, "subtext", ""),
        })
    return out


def _table_dict(table) -> Dict[str, Any]:
    if not table:
        return {}
    return {
        "headers": _field(table, "headers", []),
        "rows": _field(table, "rows", []),
    }


def _contrast_fg(hex_color: str) -> str:
    """Returns crisp dark ink on light/bright fills and white on dark fills via luminance."""
    c = (hex_color or "").strip().lstrip("#")
    if len(c) == 6:
        try:
            r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            return "#0A0C10" if lum > 152 else "#FFFFFF"
        except ValueError:
            pass
    return "#FFFFFF"


def _svg_chart_compact(
    accent: str,
    accent2: str,
    text_col: str,
    border_col: str,
    dark: bool,
    mode: str = "bar_line",
    axis_labels: List[str] = None,
    peak_badge: str = "+210% YoY",
) -> str:
    """Inline 100% offline SVG data chart with 3 distinct visual chart styles."""
    grid_col = "rgba(255,255,255,0.11)" if dark else "rgba(15,23,42,0.09)"
    bg_bar = "rgba(255,255,255,0.06)" if dark else "rgba(15,23,42,0.05)"
    uid = sha256(repr((accent, accent2, dark, mode, peak_badge)).encode()).hexdigest()[:12]
    pill_fg = _contrast_fg(accent)
    ax = [_esc(a) for a in (axis_labels or ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"])]
    while len(ax) < 6:
        ax.append(f"P{len(ax)+1}")
    pk = _esc(peak_badge)

    if mode == "editorial_line":
        return f"""
        <svg viewBox="0 0 640 205" style="width:100%;height:100%;display:block;" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="ed-{uid}" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="{accent}" stop-opacity="0.28"/>
              <stop offset="100%" stop-color="{accent}" stop-opacity="0.01"/>
            </linearGradient>
          </defs>
          <line x1="40" y1="30" x2="615" y2="30" stroke="{grid_col}" stroke-dasharray="3 4"/>
          <line x1="40" y1="80" x2="615" y2="80" stroke="{grid_col}" stroke-dasharray="3 4"/>
          <line x1="40" y1="130" x2="615" y2="130" stroke="{grid_col}" stroke-dasharray="3 4"/>
          <line x1="40" y1="172" x2="615" y2="172" stroke="{grid_col}" stroke-width="1.2"/>
          <path d="M55,152 C140,144 210,122 290,98 C380,72 470,52 590,26 L590,172 L55,172 Z" fill="url(#ed-{uid})"/>
          <path d="M55,152 C140,144 210,122 290,98 C380,72 470,52 590,26" fill="none" stroke="{accent}" stroke-width="3.2" stroke-linecap="round"/>
          <path d="M55,160 C150,156 240,146 330,136 C430,126 510,116 590,104" fill="none" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="5 4" opacity="0.7"/>
          <circle cx="55" cy="152" r="4" fill="{accent}"/>
          <circle cx="290" cy="98" r="4.5" fill="{accent}"/>
          <circle cx="590" cy="26" r="6" fill="{accent}"/>
          <rect x="520" y="4" width="90" height="19" rx="9" fill="{accent}"/>
          <text x="565" y="17" fill="{pill_fg}" font-size="10" font-weight="800" text-anchor="middle">{pk}</text>
          <text x="55" y="192" fill="{text_col}" opacity="0.65" font-size="11" text-anchor="middle">{ax[0]}</text>
          <text x="165" y="192" fill="{text_col}" opacity="0.65" font-size="11" text-anchor="middle">{ax[1]}</text>
          <text x="290" y="192" fill="{text_col}" opacity="0.65" font-size="11" text-anchor="middle">{ax[2]}</text>
          <text x="415" y="192" fill="{text_col}" opacity="0.65" font-size="11" text-anchor="middle">{ax[3]}</text>
          <text x="510" y="192" fill="{text_col}" opacity="0.65" font-size="11" text-anchor="middle">{ax[4]}</text>
          <text x="590" y="192" fill="{accent}" font-size="11" font-weight="800" text-anchor="middle">{ax[5]}</text>
        </svg>
        """

    if mode == "swiss_bars":
        return f"""
        <svg viewBox="0 0 600 220" style="width:100%;height:100%;display:block;" xmlns="http://www.w3.org/2000/svg">
          <line x1="36" y1="30" x2="580" y2="30" stroke="{grid_col}" stroke-width="1"/>
          <line x1="36" y1="84" x2="580" y2="84" stroke="{grid_col}" stroke-width="1"/>
          <line x1="36" y1="138" x2="580" y2="138" stroke="{grid_col}" stroke-width="1"/>
          <line x1="36" y1="186" x2="580" y2="186" stroke="{text_col}" stroke-width="2"/>
          <rect x="64" y="142" width="52" height="44" fill="{accent2}" opacity="0.35"/>
          <rect x="150" y="118" width="52" height="68" fill="{accent2}" opacity="0.52"/>
          <rect x="236" y="92" width="52" height="94" fill="{accent2}" opacity="0.68"/>
          <rect x="322" y="66" width="52" height="120" fill="{accent2}" opacity="0.85"/>
          <rect x="408" y="44" width="52" height="142" fill="{accent2}"/>
          <rect x="494" y="20" width="58" height="166" fill="{accent}"/>
          <text x="523" y="44" fill="{pill_fg}" font-size="11" font-weight="900" text-anchor="middle">{pk}</text>
          <text x="90" y="206" fill="{text_col}" font-size="11" font-weight="700" text-anchor="middle">{ax[0]}</text>
          <text x="176" y="206" fill="{text_col}" font-size="11" font-weight="700" text-anchor="middle">{ax[1]}</text>
          <text x="262" y="206" fill="{text_col}" font-size="11" font-weight="700" text-anchor="middle">{ax[2]}</text>
          <text x="348" y="206" fill="{text_col}" font-size="11" font-weight="700" text-anchor="middle">{ax[3]}</text>
          <text x="434" y="206" fill="{text_col}" font-size="11" font-weight="700" text-anchor="middle">{ax[4]}</text>
          <text x="523" y="206" fill="{accent}" font-size="11" font-weight="900" text-anchor="middle">{ax[5]}</text>
        </svg>
        """

    return f"""
    <svg viewBox="0 0 680 205" style="width:100%;height:100%;display:block;" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="area-{uid}" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="{accent}" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="{accent}" stop-opacity="0.02"/>
        </linearGradient>
        <linearGradient id="bar-{uid}" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="{accent}"/>
          <stop offset="100%" stop-color="{accent2}"/>
        </linearGradient>
      </defs>
      <line x1="48" y1="24" x2="656" y2="24" stroke="{grid_col}" stroke-dasharray="4 4" stroke-width="1"/>
      <line x1="48" y1="72" x2="656" y2="72" stroke="{grid_col}" stroke-dasharray="4 4" stroke-width="1"/>
      <line x1="48" y1="120" x2="656" y2="120" stroke="{grid_col}" stroke-dasharray="4 4" stroke-width="1"/>
      <line x1="48" y1="168" x2="656" y2="168" stroke="{grid_col}" stroke-width="1.5"/>
      <text x="38" y="28" fill="{text_col}" opacity="0.6" font-size="11" text-anchor="end" font-family="monospace">150%</text>
      <text x="38" y="76" fill="{text_col}" opacity="0.6" font-size="11" text-anchor="end" font-family="monospace">100%</text>
      <text x="38" y="124" fill="{text_col}" opacity="0.6" font-size="11" text-anchor="end" font-family="monospace">50%</text>
      <text x="38" y="172" fill="{text_col}" opacity="0.6" font-size="11" text-anchor="end" font-family="monospace">0%</text>
      <g>
        <rect x="74" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="74" y="132" width="38" height="36" rx="4" fill="url(#bar-{uid})" opacity="0.75"/>
        <text x="93" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">{ax[0]}</text>
        <rect x="174" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="174" y="112" width="38" height="56" rx="4" fill="url(#bar-{uid})" opacity="0.8"/>
        <text x="193" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">{ax[1]}</text>
        <rect x="274" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="274" y="90" width="38" height="78" rx="4" fill="url(#bar-{uid})" opacity="0.85"/>
        <text x="293" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">{ax[2]}</text>
        <rect x="374" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="374" y="68" width="38" height="100" rx="4" fill="url(#bar-{uid})" opacity="0.9"/>
        <text x="393" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">{ax[3]}</text>
        <rect x="474" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="474" y="46" width="38" height="122" rx="4" fill="url(#bar-{uid})" opacity="0.95"/>
        <text x="493" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">{ax[4]}</text>
        <rect x="574" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="574" y="24" width="38" height="144" rx="4" fill="url(#bar-{uid})"/>
        <text x="593" y="190" fill="{accent}" font-size="11" font-weight="800" text-anchor="middle">{ax[5]}</text>
      </g>
      <path d="M93,126 L193,104 L293,82 L393,58 L493,38 L593,18 L593,168 L93,168 Z" fill="url(#area-{uid})"/>
      <polyline points="93,126 193,104 293,82 393,58 493,38 593,18" fill="none" stroke="{accent2}" stroke-width="3" stroke-linecap="round"/>
      <circle cx="593" cy="18" r="6" fill="{accent}"/>
      <rect x="550" y="0" width="84" height="18" rx="9" fill="{accent}"/>
      <text x="592" y="13" fill="{pill_fg}" font-size="10" font-weight="800" text-anchor="middle">{pk}</text>
    </svg>
    """


def build_arch_stage(
    style_id: str,
    idx: int,
    total: int,
    pres: Presentation,
    s: Slide,
    tk: Dict[str, Any],
    chart_fn,
    image_fn,
) -> str:
    """Dispatches inner slide content to one of 5 genuinely distinct layout architectures."""
    arch = tk.get("inner_arch", "executive_consulting")
    sc_meta = get_scenario_meta(pres)
    title = _esc(s.title)
    body = _esc(s.body) if s.body else ""
    bullets = [_esc(b) for b in (s.bullets or [])]

    accent = tk["accent"]
    accent2 = tk["accent2"]
    accent_soft = tk["accent_soft"]
    accent_border = tk["accent_border"]
    card_bg = tk["card_bg"]
    card_border = tk["card_border"]
    card_radius = tk["card_radius"]
    card_shadow = tk["card_shadow"]
    text_col = tk["text"]
    muted = tk["muted"]
    head_font = tk["head_font"]
    dark = tk["dark"]
    track_bg = "rgba(255,255,255,0.10)" if dark else "rgba(15,23,42,0.07)"
    pill_fg = _contrast_fg(accent)

    # =========================================================================
    # 1. CLOSING SLIDE — Tailored per architecture
    # =========================================================================
    if s.slide_type == "closing" and not (s.cards or s.metrics or s.table or s.chart or s.image_url):
        b_pills = "".join(
            f'<div style="padding:11px 22px;border-radius:{card_radius};background:{card_bg};border:{card_border};font-size:15px;font-weight:700;color:{text_col};display:flex;align-items:center;gap:9px;"><span style="width:8px;height:8px;border-radius:50%;background:{accent};"></span>{b}</div>'
            for b in bullets
        )
        if arch == "swiss_modular":
            return f"""
            <div style="flex:1;display:grid;grid-template-columns:1.15fr 0.85fr;gap:24px;min-height:0;">
              <div style="background:{accent};color:{pill_fg};padding:44px;border:{card_border};display:flex;flex-direction:column;justify-content:space-between;">
                <div style="font-size:12px;font-weight:900;letter-spacing:.2em;opacity:0.85;">NEXT ACTION // 0{idx+1}</div>
                <div style="font-size:46px;font-weight:900;line-height:1.12;font-family:{head_font};">{title}</div>
                <div style="font-size:17px;line-height:1.65;opacity:0.92;">{body or '感谢审阅 · 期待下一阶段深度合作。'}</div>
              </div>
              <div style="background:{card_bg};border:{card_border};padding:36px;display:flex;flex-direction:column;justify-content:space-between;">
                <div style="font-size:12px;font-weight:800;letter-spacing:.16em;color:{muted};border-bottom:2px solid {text_col};padding-bottom:10px;">KEY COMMITMENTS</div>
                <div style="display:flex;flex-direction:column;gap:14px;">{b_pills}</div>
                <div style="font-size:12px;font-family:monospace;color:{muted};">{_esc(pres.title)} · COMPLETE</div>
              </div>
            </div>
            """
        if arch == "editorial_magazine":
            return f"""
            <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding:20px 36px;border-top:2px solid {accent};border-bottom:1px solid {tk['td_border']};gap:26px;">
              <div style="font-size:12px;letter-spacing:.28em;color:{accent};font-weight:700;text-transform:uppercase;">EPILOGUE · 结语与下一步</div>
              <div style="font-size:48px;font-weight:400;font-style:italic;color:{text_col};font-family:{head_font};line-height:1.18;max-width:85%;">{title}</div>
              {f'<div style="font-size:20px;color:{muted};line-height:1.75;max-width:78%;">{body}</div>' if body else ''}
              {f'<div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:8px;">{b_pills}</div>' if bullets else ''}
            </div>
            """
        return f"""
        <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:44px 60px;position:relative;overflow:hidden;">
          <div style="position:absolute;top:0;left:0;right:0;height:6px;background:{tk['card_top_bar']};"></div>
          <div style="font-size:12px;font-weight:800;letter-spacing:.24em;color:{accent};text-transform:uppercase;margin-bottom:14px;">NEXT STEPS &amp; COLLABORATION</div>
          <div style="font-size:40px;font-weight:800;color:{text_col};font-family:{head_font};line-height:1.25;max-width:82%;margin-bottom:16px;">{title}</div>
          {f'<div style="font-size:20px;color:{muted};line-height:1.7;max-width:74%;margin-bottom:26px;">{body}</div>' if body else ''}
          {f'<div style="display:flex;gap:14px;flex-wrap:wrap;justify-content:center;">{b_pills}</div>' if bullets else ''}
        </div>
        """

    # =========================================================================
    # 2. TIMELINE / PROCESS SLIDE — 5 distinct roadmap compositions
    # =========================================================================
    if (s.slide_type == "process" or s.layout == "timeline") and s.cards and not (s.metrics or s.table or s.chart or s.image_url):
        cards = _card_dicts(s.cards)
        n = len(cards)

        if arch == "product_stream":
            step_bar = "".join(
                f'<div style="flex:1;display:flex;align-items:center;gap:10px;"><span style="padding:4px 12px;border-radius:20px;background:{accent if i == 0 else accent_soft};color:{pill_fg if i == 0 else accent};font-size:11.5px;font-weight:800;">STAGE 0{i+1}</span><div style="flex:1;height:4px;border-radius:2px;background:{accent if i == 0 else track_bg};"></div></div>'
                for i in range(n)
            )
            cols = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div>
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
                      <span style="font-size:11.5px;font-weight:800;color:{accent};background:{accent_soft};padding:4px 10px;border-radius:14px;">{_esc(c.get('tag') or f'阶段 0{i+1}')}</span>
                      <span style="font-size:12px;font-weight:700;color:{muted};">{'● 进行中' if i == 0 else '○ 规划中'}</span>
                    </div>
                    <div style="font-size:21px;font-weight:800;color:{text_col};margin-bottom:10px;">{_esc(c.get('title',''))}</div>
                    <div style="font-size:14.5px;color:{muted};line-height:1.65;">{_esc(c.get('desc',''))}</div>
                  </div>
                  <div style="margin-top:16px;padding-top:12px;border-top:1px solid {tk['td_border']};display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:{accent};">
                    <span>里程碑目标</span><span>{_esc(c.get('metric') or f'{35 + i*20}%')}</span>
                  </div>
                </div>
                """
                for i, c in enumerate(cards)
            )
            return f"""
            <div style="display:flex;gap:12px;align-items:center;background:{card_bg};border:{card_border};border-radius:{card_radius};padding:12px 20px;flex-shrink:0;">{step_bar}</div>
            <div style="flex:1;display:grid;grid-template-columns:repeat({min(n,4)},1fr);gap:18px;min-height:0;">{cols}</div>
            """

        if arch == "editorial_magazine":
            rows_html = "".join(
                f"""
                <div style="flex:1;display:grid;grid-template-columns:72px 260px 1fr 160px;gap:24px;align-items:center;border-top:1px solid {tk['td_border']};padding:18px 8px;">
                  <div style="font-family:{head_font};font-size:44px;font-style:italic;color:{accent};line-height:1;">0{i+1}</div>
                  <div>
                    <div style="font-size:11px;letter-spacing:.18em;color:{muted};text-transform:uppercase;margin-bottom:4px;">{_esc(c.get('tag') or f'PHASE 0{i+1}')}</div>
                    <div style="font-size:21px;font-weight:700;color:{text_col};font-family:{head_font};">{_esc(c.get('title',''))}</div>
                  </div>
                  <div style="font-size:15.5px;color:{muted};line-height:1.7;">{_esc(c.get('desc',''))}</div>
                  <div style="font-size:18px;font-weight:700;color:{text_col};text-align:right;">{_esc(c.get('metric'))}</div>
                </div>
                """
                for i, c in enumerate(cards)
            )
            return f'<div style="flex:1;display:flex;flex-direction:column;border-bottom:1px solid {tk["td_border"]};min-height:0;">{rows_html}</div>'

        if arch == "swiss_modular":
            cols = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};box-shadow:{card_shadow};display:flex;flex-direction:column;justify-content:space-between;">
                  <div style="background:{accent if i == 0 else text_col};color:{pill_fg if i == 0 else (tk['bg'] if not dark else '#0A0A0A')};padding:16px 22px;display:flex;justify-content:space-between;align-items:baseline;">
                    <span style="font-size:34px;font-weight:900;line-height:1;">0{i+1}</span>
                    <span style="font-size:11px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;">{_esc(c.get('tag') or f'PHASE {i+1}')}</span>
                  </div>
                  <div style="padding:24px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div>
                      <div style="font-size:22px;font-weight:900;color:{text_col};margin-bottom:12px;">{_esc(c.get('title',''))}</div>
                      <div style="font-size:15px;color:{muted};line-height:1.68;">{_esc(c.get('desc',''))}</div>
                    </div>
                    <div style="border-top:2px solid {text_col};padding-top:10px;font-size:11.5px;font-weight:800;font-family:monospace;color:{accent};">GATE 0{i+1} // {_esc(c.get('metric') or 'LOCKED')}</div>
                  </div>
                </div>
                """
                for i, c in enumerate(cards)
            )
            return f'<div style="flex:1;display:grid;grid-template-columns:repeat({min(n,4)},1fr);gap:18px;min-height:0;">{cols}</div>'

        nodes = "".join(
            f"""
            <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:26px 24px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;">
              <div style="position:absolute;top:0;left:0;right:0;height:5px;background:{tk['card_top_bar']};"></div>
              <div>
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;">
                  <div style="width:42px;height:42px;border-radius:{'0px' if card_radius=='0px' else '50%'};background:{accent};color:{pill_fg};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:16px;">0{i+1}</div>
                  <span style="font-size:11.5px;font-weight:800;padding:4px 12px;border-radius:20px;background:{accent_soft};color:{accent};border:1px solid {accent_border};">{_esc(c.get('tag') or f'阶段 {i+1}')}</span>
                </div>
                <div style="font-size:22px;font-weight:800;color:{text_col};font-family:{head_font};margin-bottom:10px;">{_esc(c.get('title',''))}</div>
                <div style="font-size:15px;color:{muted};line-height:1.68;">{_esc(c.get('desc',''))}</div>
              </div>
              <div style="margin-top:18px;padding-top:12px;border-top:1px solid {tk['td_border']};display:flex;justify-content:space-between;font-size:12px;color:{muted};">
                <span>MILESTONE 0{i+1}</span><span style="color:{accent};font-weight:700;">● {_esc(c.get('metric') or 'DELIVERABLE')}</span>
              </div>
            </div>
            """
            for i, c in enumerate(cards)
        )
        return f"""
        {f'<div style="background:{card_bg};border:{card_border};border-radius:{card_radius};padding:11px 18px;font-size:15px;color:{text_col};line-height:1.55;flex-shrink:0;">{body}</div>' if body else ''}
        <div style="flex:1;display:grid;grid-template-columns:repeat({min(n,4)},1fr);gap:20px;min-height:0;">{nodes}</div>
        <div style="background:{tk['banner_bg']};color:{tk['banner_text']};border-radius:{card_radius};padding:12px 22px;display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:700;flex-shrink:0;">
          <span>EXECUTION ROADMAP // 阶段协同推进</span><span>{_esc(sc_meta['roadmap_foot'] if pres.is_demo else '分阶段稳健推进与闭环验收')}</span>
        </div>
        """

    # =========================================================================
    # 3. DIAGNOSIS / PAIN-POINT SLIDE (body + bullets only) — 5 distinct layouts!
    # =========================================================================
    if (bullets or body) and not (s.cards or s.metrics or s.table or s.chart or s.image_url):
        n_b = max(len(bullets), 1)
        impact_vals = sc_meta["impact_vals"] if pres.is_demo else ["01", "02", "03", "04"]
        impact_lbls = sc_meta["impact_lbls"] if pres.is_demo else ["核心要点一", "核心要点二", "核心要点三", "核心要点四"]

        if arch == "bento_grid":
            tiles = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:20px 22px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
                    <span style="padding:3px 10px;border-radius:12px;background:{accent_soft};color:{accent};font-size:11px;font-weight:800;">INSIGHT 0{i+1}</span>
                    <span style="font-size:24px;font-weight:900;color:{accent};font-family:{head_font};">{_esc(impact_vals[i % 4])}</span>
                  </div>
                  <div style="font-size:15.5px;font-weight:700;color:{text_col};line-height:1.55;">{b}</div>
                  <div style="margin-top:12px;height:5px;border-radius:3px;background:{track_bg};overflow:hidden;"><div style="width:{84 - i*14}%;height:100%;background:{accent};"></div></div>
                </div>
                """
                for i, b in enumerate(bullets)
            )
            return f"""
            <div style="display:grid;grid-template-columns:1.55fr 0.85fr;gap:18px;flex:0.82;min-height:0;">
              <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:28px 32px;display:flex;flex-direction:column;justify-content:center;position:relative;overflow:hidden;">
                <div style="position:absolute;top:0;left:0;bottom:0;width:6px;background:{accent};"></div>
                <div style="font-size:11.5px;font-weight:800;letter-spacing:.16em;color:{accent};margin-bottom:10px;">KEY INSIGHT // 核心研判与诊断</div>
                <div style="font-size:21px;font-weight:600;color:{text_col};line-height:1.6;">{body or title}</div>
              </div>
              <div style="background:{tk['banner_bg']};color:{tk['banner_text']};border-radius:{card_radius};padding:26px 28px;display:flex;flex-direction:column;justify-content:space-between;">
                <div style="font-size:11px;letter-spacing:.18em;opacity:0.78;font-weight:800;">{_esc(sc_meta['kpi_title'])}</div>
                <div style="font-size:52px;font-weight:900;line-height:1;letter-spacing:-.03em;color:{accent if dark else tk['banner_text']};">{_esc(impact_vals[0])}</div>
                <div style="font-size:13px;opacity:0.86;line-height:1.45;">{_esc(impact_lbls[0])}</div>
              </div>
            </div>
            <div style="display:grid;grid-template-columns:repeat({min(n_b,3)},1fr);gap:18px;flex:1;min-height:0;">{tiles}</div>
            """

        if arch == "editorial_magazine":
            # Left Serif Pull-Quote + Right Open Ruled Numbered Dossier (Zero heavy boxes!)
            dossier_rows = "".join(
                f"""
                <div style="flex:1;display:grid;grid-template-columns:56px 1fr 110px;gap:18px;align-items:center;border-top:1px solid {tk['td_border']};padding:14px 4px;">
                  <div style="font-family:{head_font};font-size:32px;font-style:italic;color:{accent};line-height:1;">0{i+1}</div>
                  <div style="font-size:16.5px;font-weight:600;color:{text_col};line-height:1.6;">{b}</div>
                  <div style="text-align:right;">
                    <div style="font-family:{head_font};font-size:26px;font-weight:700;color:{text_col};">{impact_vals[i % 4]}</div>
                    <div style="font-size:10.5px;color:{muted};">{impact_lbls[i % 4]}</div>
                  </div>
                </div>
                """
                for i, b in enumerate(bullets)
            )
            return f"""
            <div style="flex:1;display:grid;grid-template-columns:0.82fr 1.38fr;gap:42px;min-height:0;padding:8px 0;">
              <div style="border-right:1px solid {tk['td_border']};padding-right:34px;display:flex;flex-direction:column;justify-content:space-between;">
                <div>
                  <div style="font-family:{head_font};font-size:74px;color:{accent};line-height:0.6;margin-bottom:18px;">“</div>
                  <div style="font-family:{head_font};font-size:24px;font-style:italic;color:{text_col};line-height:1.65;">{body or title}</div>
                </div>
                <div style="border-top:2px solid {accent};padding-top:14px;">
                  <div style="font-size:11px;letter-spacing:.2em;color:{accent};font-weight:800;text-transform:uppercase;">EDITORIAL FIELD NOTE</div>
                  <div style="font-size:13px;color:{muted};margin-top:4px;">基于一线企业访谈与流程审计样本提炼</div>
                </div>
              </div>
              <div style="display:flex;flex-direction:column;border-bottom:1px solid {tk['td_border']};min-height:0;">
                <div style="font-size:11.5px;letter-spacing:.2em;color:{muted};font-weight:800;text-transform:uppercase;padding-bottom:12px;">KEY OBSERVATIONS // 核心症结清单</div>
                {dossier_rows}
              </div>
            </div>
            """

        if arch == "swiss_modular":
            # Top Oversized Statement Bar + Bottom 3 Stark Vertical Grid Blocks with Giant Numerals
            cols = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};box-shadow:{card_shadow};padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div>
                    <div style="display:flex;justify-content:space-between;align-items:flex-start;border-bottom:2px solid {text_col};padding-bottom:12px;margin-bottom:16px;">
                      <span style="font-size:48px;font-weight:900;line-height:0.9;color:{accent};">0{i+1}</span>
                      <span style="font-size:11px;font-weight:800;font-family:monospace;color:{muted};">ISSUE // {i+1}</span>
                    </div>
                    <div style="font-size:16px;font-weight:700;color:{text_col};line-height:1.62;">{b}</div>
                  </div>
                  <div style="margin-top:18px;padding-top:12px;border-top:1px solid {tk['td_border']};display:flex;justify-content:space-between;align-items:baseline;">
                    <span style="font-size:11.5px;color:{muted};font-weight:700;">{impact_lbls[i % 4]}</span>
                    <span style="font-size:26px;font-weight:900;color:{text_col};">{impact_vals[i % 4]}</span>
                  </div>
                </div>
                """
                for i, b in enumerate(bullets)
            )
            return f"""
            <div style="background:{tk['banner_bg']};color:{tk['banner_text']};border:{card_border};padding:20px 28px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-shrink:0;">
              <div style="font-size:18px;font-weight:700;line-height:1.5;flex:1;">{body or title}</div>
              <div style="font-size:36px;font-weight:900;color:{accent if dark else tk['banner_text']};flex-shrink:0;">0{n_b} ISSUES</div>
            </div>
            <div style="flex:1;display:grid;grid-template-columns:repeat({min(n_b,3)},1fr);gap:18px;min-height:0;">{cols}</div>
            """

        if arch == "product_stream":
            # Top Alert Pill Banner + 3-Column Symptom -> Cost Stream Cards
            cols = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div>
                    <div style="display:inline-flex;align-items:center;gap:8px;padding:4px 12px;border-radius:20px;background:{accent_soft};color:{accent};font-size:11.5px;font-weight:800;margin-bottom:14px;">● 痛点 {i+1}</div>
                    <div style="font-size:16.5px;font-weight:700;color:{text_col};line-height:1.6;">{b}</div>
                  </div>
                  <div style="margin-top:18px;padding:14px 16px;border-radius:10px;background:{tk['card_alt'] if not dark else 'rgba(255,255,255,0.05)'};border:1px solid {tk['td_border']};">
                    <div style="font-size:11px;color:{muted};font-weight:700;margin-bottom:4px;">量化影响 · {impact_lbls[i % 4]}</div>
                    <div style="font-size:28px;font-weight:900;color:{accent};line-height:1.1;">{impact_vals[i % 4]}</div>
                  </div>
                </div>
                """
                for i, b in enumerate(bullets)
            )
            return f"""
            <div style="background:{accent_soft};border:1px solid {accent_border};border-radius:{card_radius};padding:16px 24px;display:flex;align-items:center;gap:14px;flex-shrink:0;">
              <span style="padding:4px 12px;border-radius:20px;background:{accent};color:{pill_fg};font-size:11.5px;font-weight:800;flex-shrink:0;">诊断摘要</span>
              <span style="font-size:16px;font-weight:700;color:{text_col};line-height:1.5;">{body or title}</span>
            </div>
            <div style="flex:1;display:grid;grid-template-columns:repeat({min(n_b,3)},1fr);gap:18px;min-height:0;">{cols}</div>
            """

        # executive_consulting: Left Structured Findings + Right Comparative Impact Bars
        b_rows = "".join(
            f"""
            <div style="display:flex;gap:14px;align-items:flex-start;padding:14px 16px;background:{tk['card_alt'] if not dark else 'rgba(255,255,255,0.04)'};border:1px solid {tk['td_border']};border-left:4px solid {accent};border-radius:{card_radius};">
              <div style="min-width:28px;height:28px;border-radius:6px;background:{accent};color:{pill_fg};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px;flex-shrink:0;">0{i+1}</div>
              <div style="font-size:15.5px;line-height:1.58;color:{text_col};font-weight:600;">{b}</div>
            </div>
            """
            for i, b in enumerate(bullets)
        )
        diag_bars = "".join(
            f"""
            <div style="padding:14px 16px;background:{'rgba(255,255,255,0.04)' if dark else 'rgba(0,0,0,0.025)'};border-radius:8px;border:1px solid {tk['td_border']};">
              <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px;">
                <span style="font-size:13.5px;font-weight:700;color:{text_col};">{impact_lbls[i]}</span>
                <span style="font-size:20px;font-weight:800;color:{accent};">{impact_vals[i]}</span>
              </div>
              <div style="height:8px;background:{track_bg};border-radius:4px;overflow:hidden;">
                <div style="width:{[86, 72, 64][i]}%;height:100%;background:linear-gradient(90deg,{accent},{accent2});border-radius:4px;"></div>
              </div>
            </div>
            """
            for i in range(3)
        )
        return f"""
        <div style="flex:1;display:grid;grid-template-columns:1.25fr 0.95fr;gap:22px;min-height:0;">
          <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:26px 28px;display:flex;flex-direction:column;justify-content:space-between;">
            <div>
              <div style="font-size:11.5px;font-weight:800;letter-spacing:.15em;color:{accent};text-transform:uppercase;margin-bottom:10px;">EXECUTIVE FINDINGS // 核心论点拆解</div>
              {f'<div style="font-size:17px;color:{text_col};line-height:1.68;margin-bottom:18px;font-weight:500;">{body}</div>' if body else ''}
            </div>
            <div style="display:flex;flex-direction:column;gap:12px;">{b_rows}</div>
          </div>
          <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:26px 28px;display:flex;flex-direction:column;justify-content:space-between;">
            <div>
              <div style="font-size:11.5px;font-weight:800;letter-spacing:.15em;color:{accent};text-transform:uppercase;margin-bottom:8px;">QUANTIFIED FRICTION // 影响维度评估</div>
              <div style="font-size:13px;color:{muted};margin-bottom:16px;">核心瓶颈与现有基准效率对比分析</div>
            </div>
            <div style="display:flex;flex-direction:column;gap:14px;">{diag_bars}</div>
          </div>
        </div>
        """

    # =========================================================================
    # 4. COMPOSITE / PILLARS / METRICS / TABLE / CHART / IMAGE SLIDES
    # =========================================================================
    blocks: List[str] = []

    if body:
        blocks.append(
            f'<div style="background:{card_bg};border:{card_border};border-left:4px solid {accent};border-radius:{card_radius};padding:13px 20px;font-size:16px;color:{text_col};line-height:1.6;flex-shrink:0;">{body}</div>'
        )

    # --- 4A. PILLAR / SOLUTION CARDS (5 distinct layouts!) ---
    if s.cards:
        cards = _card_dicts(s.cards)
        n = len(cards)
        sub_specs = sc_meta["sub_specs"]
        demo_kpis = sc_meta["impact_vals"]
        def _card_kpi(c_dict, i_idx):
            if c_dict.get("metric"):
                return _esc(c_dict["metric"])
            return _esc(demo_kpis[i_idx % 4]) if pres.is_demo else f"0{i_idx+1}"

        if arch == "bento_grid" and n == 3 and not (s.metrics or s.table or s.chart):
            c0, c1, c2 = cards[0], cards[1], cards[2]
            right_cards = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:22px 26px;display:flex;justify-content:space-between;align-items:center;gap:22px;position:relative;overflow:hidden;">
                  <div style="position:absolute;left:0;top:0;bottom:0;width:5px;background:{accent2 if idx_r==0 else accent};"></div>
                  <div style="flex:1;padding-left:6px;">
                    <div style="font-size:11px;font-weight:800;letter-spacing:.14em;color:{accent};margin-bottom:6px;">{_esc(cr.get('tag') or f'MODULE 0{idx_r+2}')}</div>
                    <div style="font-size:22px;font-weight:800;color:{text_col};font-family:{head_font};margin-bottom:8px;">{_esc(cr.get('title',''))}</div>
                    <div style="font-size:14.5px;color:{muted};line-height:1.6;">{_esc(cr.get('desc',''))}</div>
                  </div>
                  <div style="min-width:136px;padding:16px;border-radius:12px;background:{accent_soft};border:1px solid {accent_border};text-align:center;">
                    <div style="font-size:26px;font-weight:900;color:{accent};line-height:1.1;">{_card_kpi(cr, idx_r+1)}</div>
                    <div style="font-size:11px;color:{muted};margin-top:4px;font-weight:700;">VERIFIED</div>
                  </div>
                </div>
                """
                for idx_r, cr in enumerate([c1, c2])
            )
            blocks.append(f"""
            <div style="flex:1;display:grid;grid-template-columns:0.86fr 1.14fr;gap:20px;min-height:0;">
              <div style="background:{tk['banner_bg']};color:{tk['banner_text']};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:32px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;">
                <div>
                  <span style="display:inline-block;padding:5px 12px;border-radius:16px;background:rgba(255,255,255,0.16);font-size:11px;font-weight:800;letter-spacing:.12em;margin-bottom:18px;">{_esc(c0.get('tag') or 'CORE PILLAR 01')}</span>
                  <div style="font-size:32px;font-weight:900;font-family:{head_font};line-height:1.2;margin-bottom:14px;">{_esc(c0.get('title',''))}</div>
                  <div style="font-size:16px;opacity:0.88;line-height:1.7;">{_esc(c0.get('desc',''))}</div>
                </div>
                <div style="padding-top:18px;border-top:1px solid rgba(255,255,255,0.18);display:flex;justify-content:space-between;align-items:baseline;">
                  <div>
                    <div style="font-size:38px;font-weight:900;color:{accent if dark else tk['banner_text']};line-height:1;">{_card_kpi(c0, 0)}</div>
                    <div style="font-size:12px;opacity:0.76;margin-top:4px;">{_esc(sc_meta['kpi_title_zh'])}</div>
                  </div>
                  <span style="font-size:12px;font-weight:800;opacity:0.9;">● ACTIVE</span>
                </div>
              </div>
              <div style="display:grid;grid-template-rows:1fr 1fr;gap:20px;min-height:0;">
                {right_cards}
              </div>
            </div>
            """)

        elif arch == "editorial_magazine" and not (s.metrics or s.table or s.chart):
            bands = "".join(
                f"""
                <div style="flex:1;display:grid;grid-template-columns:100px 260px 1fr 170px;gap:24px;align-items:center;border-top:1px solid {tk['td_border']};padding:18px 8px;">
                  <div style="font-family:{head_font};font-size:48px;font-style:italic;color:{accent};line-height:1;">0{i+1}</div>
                  <div>
                    <div style="font-size:10.5px;letter-spacing:.2em;color:{muted};text-transform:uppercase;font-weight:700;margin-bottom:6px;">{_esc(c.get('tag') or f'CHAPTER 0{i+1}')}</div>
                    <div style="font-size:23px;font-weight:700;color:{text_col};font-family:{head_font};line-height:1.22;">{_esc(c.get('title',''))}</div>
                  </div>
                  <div style="font-size:15.5px;color:{muted};line-height:1.72;">{_esc(c.get('desc',''))}</div>
                  <div style="border-left:2px solid {accent};padding-left:18px;">
                    <div style="font-family:{head_font};font-size:28px;font-weight:700;color:{text_col};line-height:1.1;">{_card_kpi(c, i)}</div>
                    <div style="font-size:11px;color:{muted};margin-top:4px;">{_esc(sub_specs[i % 4][0]) if pres.is_demo else '核心指标'}</div>
                  </div>
                </div>
                """
                for i, c in enumerate(cards)
            )
            blocks.append(f'<div style="flex:1;display:flex;flex-direction:column;border-bottom:1px solid {tk["td_border"]};min-height:0;">{bands}</div>')

        elif arch == "swiss_modular" and not (s.metrics or s.table or s.chart):
            cols = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};box-shadow:{card_shadow};display:flex;flex-direction:column;justify-content:space-between;">
                  <div style="background:{accent if i==0 else (accent2 if i==1 else text_col)};color:{pill_fg if i==0 else (_contrast_fg(accent2) if i==1 else (tk['bg'] if not dark else '#0A0A0A'))};padding:22px 24px;display:flex;justify-content:space-between;align-items:flex-end;">
                    <span style="font-size:52px;font-weight:900;line-height:0.85;">0{i+1}</span>
                    <span style="font-size:11px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;">{_esc(c.get('tag') or f'UNIT 0{i+1}')}</span>
                  </div>
                  <div style="padding:24px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div>
                      <div style="font-size:23px;font-weight:900;color:{text_col};font-family:{head_font};margin-bottom:12px;">{_esc(c.get('title',''))}</div>
                      <div style="font-size:15px;color:{muted};line-height:1.68;">{_esc(c.get('desc',''))}</div>
                    </div>
                    <div style="border-top:2px solid {text_col};padding-top:14px;display:flex;justify-content:space-between;align-items:baseline;">
                      <span style="font-size:28px;font-weight:900;color:{accent};">{_card_kpi(c, i)}</span>
                      <span style="font-size:11px;font-family:monospace;font-weight:800;color:{muted};">SPEC // OK</span>
                    </div>
                  </div>
                </div>
                """
                for i, c in enumerate(cards)
            )
            blocks.append(f'<div style="flex:1;display:grid;grid-template-columns:repeat({min(n,4)},1fr);gap:18px;min-height:0;">{cols}</div>')

        elif arch == "product_stream" and not (s.metrics or s.table or s.chart):
            stream_items = []
            for i, c in enumerate(cards):
                spec_a, spec_b = sub_specs[i % 4]
                stream_items.append(f"""
                <div style="flex:1;background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div>
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
                      <span style="padding:4px 12px;border-radius:20px;background:{accent};color:{pill_fg};font-size:11.5px;font-weight:800;">STEP 0{i+1}</span>
                      <span style="font-size:11.5px;font-weight:700;color:{accent};">{_esc(c.get('tag') or '核心模块')}</span>
                    </div>
                    <div style="font-size:22px;font-weight:800;color:{text_col};margin-bottom:10px;">{_esc(c.get('title',''))}</div>
                    <div style="font-size:14.5px;color:{muted};line-height:1.65;">{_esc(c.get('desc',''))}</div>
                  </div>
                  <div style="margin-top:16px;padding:12px 14px;border-radius:10px;background:{accent_soft};border:1px solid {accent_border};font-size:12.5px;color:{text_col};font-weight:600;display:flex;flex-direction:column;gap:6px;">
                    <strong style="font-size:20px;">{_esc(c.get('metric'))}</strong>
                    <div>✓ {_esc(spec_a)}</div>
                    <div>✓ {_esc(spec_b)}</div>
                  </div>
                </div>
                """)
                if i < n - 1:
                    stream_items.append(
                        f'<div style="display:flex;align-items:center;justify-content:center;width:32px;flex-shrink:0;"><span style="width:30px;height:30px;border-radius:50%;background:{card_bg};border:{card_border};color:{accent};display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:900;box-shadow:{card_shadow};">→</span></div>'
                    )
            blocks.append(f'<div style="flex:1;display:flex;gap:8px;min-height:0;">{"".join(stream_items)}</div>')

        else:
            cols_n = 2 if (n == 4 and s.layout == "matrix") else min(n, 4)
            card_html = []
            for i, c in enumerate(cards):
                spec_a, spec_b = sub_specs[i % 4]
                spec_block = (
                    f"""
                    <div style="margin-top:14px;padding:12px 14px;border-radius:8px;background:{'rgba(255,255,255,0.04)' if dark else 'rgba(0,0,0,0.025)'};border:1px solid {tk['td_border']};display:flex;flex-direction:column;gap:6px;">
                      <div style="font-size:12px;color:{text_col};display:flex;justify-content:space-between;"><span>✓ {_esc(spec_a)}</span><span style="color:{accent};font-weight:800;">READY</span></div>
                      <div style="font-size:12px;color:{muted};display:flex;justify-content:space-between;"><span>✓ {_esc(spec_b)}</span><span style="font-weight:700;">100%</span></div>
                    </div>
                    """
                    if pres.is_demo and not (s.metrics or s.table or s.chart)
                    else ""
                )
                card_html.append(f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;">
                  <div style="position:absolute;top:0;left:0;right:0;height:4px;background:{tk['card_top_bar']};"></div>
                  <div>
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
                      <span style="font-size:11px;font-weight:800;letter-spacing:.12em;padding:4px 10px;border-radius:6px;background:{accent_soft};color:{accent};text-transform:uppercase;">{_esc(c.get('tag') or f'EXHIBIT 0{i+1}')}</span>
                      <span style="font-size:13px;font-weight:800;color:{muted};font-family:monospace;">0{i+1}</span>
                    </div>
                    <div style="font-size:21px;font-weight:800;color:{text_col};font-family:{head_font};margin-bottom:10px;line-height:1.25;">{_esc(c.get('title',''))}</div>
                    <div style="font-size:14.5px;color:{muted};line-height:1.65;">{_esc(c.get('desc',''))}</div>
                  </div>
                  {spec_block}
                  <div style="margin-top:16px;padding-top:12px;border-top:1px solid {tk['td_border']};display:flex;justify-content:space-between;align-items:baseline;">
                    <span style="font-size:26px;font-weight:900;color:{accent};">{_card_kpi(c, i)}</span>
                    <span style="font-size:11px;font-weight:800;color:{accent2};">● VERIFIED</span>
                  </div>
                </div>
                """)
            blocks.append(f'<div style="flex:1;display:grid;grid-template-columns:repeat({cols_n},1fr);gap:18px;min-height:0;">{"".join(card_html)}</div>')

    # --- 4B. METRICS / DATA DASHBOARD (5 distinct data layouts!) ---
    if s.metrics:
        metrics = _metric_dicts(s.metrics)
        n = len(metrics)
        has_extra = bool(s.cards or s.table or s.chart or s.image_url)
        ax_labels = sc_meta["axis_labels"]
        ax_range = f"{ax_labels[0]} – {ax_labels[-1]}"
        peak_badge = (metrics[0].get("delta") or metrics[0].get("value") or "VERIFIED")[:12]

        if arch == "bento_grid" and n >= 2 and not has_extra:
            m0 = metrics[0]
            rest = metrics[1:]
            rest_tiles = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:16px 20px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div style="font-size:12px;font-weight:700;color:{muted};">{_esc(m.get('label',''))}</div>
                  <div style="font-size:32px;font-weight:900;color:{text_col};font-family:{head_font};line-height:1.1;margin:4px 0;">{_esc(m.get('value',''))}</div>
                  <div style="font-size:11.5px;color:{accent};font-weight:800;">{_esc(m.get('delta'))}</div>
                  <div style="font-size:12px;color:{muted};margin-top:6px;">{_esc(m.get('subtext'))}</div>
                </div>
                """
                for m in rest
            )
            blocks.append(f"""
            <div style="flex:1;display:grid;grid-template-columns:0.46fr 1.14fr;gap:20px;min-height:0;">
              <div style="background:{tk['banner_bg']};color:{tk['banner_text']};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:32px 28px;display:flex;flex-direction:column;justify-content:space-between;">
                <div style="font-size:11.5px;font-weight:800;letter-spacing:.18em;opacity:0.8;">{_esc(sc_meta['kpi_title'])}</div>
                <div>
                  <div style="font-size:62px;font-weight:900;line-height:1;letter-spacing:-.04em;color:{accent if dark else tk['banner_text']};">{_esc(m0.get('value',''))}</div>
                  <div style="font-size:17px;font-weight:700;margin-top:12px;">{_esc(m0.get('label',''))}</div>
                  {f'<div style="display:inline-block;margin-top:10px;padding:4px 12px;border-radius:14px;background:rgba(255,255,255,0.18);font-size:12px;font-weight:800;">▲ {_esc(m0.get("delta"))}</div>' if m0.get('delta') else ''}
                </div>
                <div style="font-size:13px;opacity:0.84;line-height:1.55;border-top:1px solid rgba(255,255,255,0.18);padding-top:14px;">{_esc(m0.get('subtext') or sc_meta['editorial_note'])}</div>
              </div>
              <div style="display:flex;flex-direction:column;gap:18px;min-height:0;">
                <div style="display:grid;grid-template-columns:repeat({len(rest)},1fr);gap:14px;flex-shrink:0;">{rest_tiles}</div>
                <div style="flex:1;background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:18px 22px;display:flex;flex-direction:column;min-height:0;">
                  <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:800;color:{accent};letter-spacing:.1em;margin-bottom:6px;">
                    <span>{_esc(sc_meta['chart_title'])} // {_esc(sc_meta['kpi_title_zh'])}</span><span style="color:{muted};">{_esc(ax_range)}</span>
                  </div>
                  <div style="flex:1;min-height:0;">{_svg_chart_compact(accent, accent2, text_col, tk['td_border'], dark, 'bar_line', ax_labels, peak_badge)}</div>
                </div>
              </div>
            </div>
            """)

        elif arch == "editorial_magazine" and not has_extra:
            kpi_strip = "".join(
                f"""
                <div style="padding:10px 22px;border-left:{'1px solid ' + tk['td_border'] if i > 0 else 'none'};">
                  <div style="font-size:11.5px;letter-spacing:.14em;color:{muted};text-transform:uppercase;margin-bottom:6px;">{_esc(m.get('label',''))}</div>
                  <div style="font-family:{head_font};font-size:44px;font-weight:700;color:{accent if i==0 else text_col};line-height:1.02;">{_esc(m.get('value',''))}</div>
                  <div style="font-size:12px;color:{accent if m.get('delta') else muted};font-weight:700;margin-top:6px;">{_esc(m.get('delta'))}</div>
                  <div style="font-size:12px;margin-top:5px;">{_esc(m.get('subtext'))}</div>
                </div>
                """
                for i, m in enumerate(metrics)
            )
            blocks.append(f"""
            <div style="display:grid;grid-template-columns:repeat({min(n,4)},1fr);border-top:2px solid {text_col};border-bottom:1px solid {tk['td_border']};padding:16px 0;flex-shrink:0;">
              {kpi_strip}
            </div>
            <div style="flex:1;display:grid;grid-template-columns:0.65fr 1.35fr;gap:34px;min-height:0;padding-top:8px;">
              <div style="display:flex;flex-direction:column;justify-content:space-between;border-right:1px solid {tk['td_border']};padding-right:28px;">
                <div>
                  <div style="font-size:11px;letter-spacing:.2em;color:{accent};font-weight:800;text-transform:uppercase;margin-bottom:10px;">ANALYTICS NOTE // 核心注解</div>
                  <div style="font-family:{head_font};font-size:21px;font-style:italic;color:{text_col};line-height:1.65;">{_esc(sc_meta['editorial_note'] if pres.is_demo else title)}</div>
                </div>
                <div style="display:flex;flex-direction:column;gap:8px;font-size:13px;color:{muted};border-top:1px solid {tk['td_border']};padding-top:12px;">
                  {_esc(sc_meta['chart_title'])} · {_esc(ax_range)}
                </div>
              </div>
              <div style="display:flex;flex-direction:column;min-height:0;">
                <div style="display:flex;justify-content:space-between;font-size:11.5px;letter-spacing:.16em;color:{muted};font-weight:700;margin-bottom:8px;">
                  <span>{_esc(sc_meta['chart_title'])}</span><span style="color:{accent};">VERIFIED SERIES</span>
                </div>
                <div style="flex:1;min-height:0;">{_svg_chart_compact(accent, accent2, text_col, tk['td_border'], dark, 'editorial_line', ax_labels, peak_badge)}</div>
              </div>
            </div>
            """)

        elif arch == "swiss_modular" and not has_extra:
            grid_tiles = "".join(
                f"""
                <div style="background:{accent if i==0 else card_bg};color:{pill_fg if i==0 else text_col};border:{card_border};box-shadow:{card_shadow};padding:20px 22px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div style="font-size:11.5px;font-weight:800;letter-spacing:.12em;opacity:{'0.9' if i==0 else '0.7'};text-transform:uppercase;">{_esc(m.get('label',''))}</div>
                  <div style="font-size:42px;font-weight:900;line-height:1;letter-spacing:-.03em;margin:6px 0;">{_esc(m.get('value',''))}</div>
                  <div style="font-size:12px;font-weight:800;opacity:0.88;">{_esc(m.get('delta'))}</div>
                  <div style="font-size:12px;margin-top:5px;">{_esc(m.get('subtext'))}</div>
                </div>
                """
                for i, m in enumerate(metrics)
            )
            blocks.append(f"""
            <div style="flex:1;display:grid;grid-template-columns:0.95fr 1.05fr;gap:20px;min-height:0;">
              <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:14px;min-height:0;">{grid_tiles}</div>
              <div style="background:{card_bg};border:{card_border};box-shadow:{card_shadow};padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;min-height:0;">
                <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid {text_col};padding-bottom:10px;margin-bottom:10px;">
                  <span style="font-size:13px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;">{_esc(sc_meta['chart_title'])}</span>
                  <span style="font-size:11px;font-family:monospace;font-weight:800;color:{accent};">{_esc(ax_range)}</span>
                </div>
                <div style="flex:1;min-height:0;">{_svg_chart_compact(accent, accent2, text_col, tk['td_border'], dark, 'swiss_bars', ax_labels, peak_badge)}</div>
              </div>
            </div>
            """)

        elif arch == "product_stream" and not has_extra:
            bi_tiles = "".join(
                f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:18px 20px;display:flex;flex-direction:column;justify-content:space-between;">
                  <div style="display:flex;justify-content:space-between;align-items:center;">
                    <span style="font-size:12.5px;font-weight:700;color:{muted};">{_esc(m.get('label',''))}</span>
                    {f'<span style="font-size:11px;font-weight:800;padding:2px 8px;border-radius:12px;background:{accent_soft};color:{accent};">{_esc(m.get("delta"))}</span>' if m.get('delta') else ''}
                  </div>
                  <div style="font-size:38px;font-weight:900;color:{accent if i==0 else text_col};line-height:1.06;">{_esc(m.get('value',''))}</div>
                  <div style="font-size:12px;color:{muted};">{_esc(m.get('subtext') or '核心指标实时追踪')}</div>
                </div>
                """
                for i, m in enumerate(metrics)
            )
            t_items = sc_meta["telemetry"] if pres.is_demo else [(m.get("label", "")[:6], m.get("value", "")) for m in metrics[:3]]
            t_foot = "".join(
                f'<div><span style="color:{muted};">{_esc(tl)} </span><span style="color:{accent};">{_esc(tv)}</span></div>'
                for tl, tv in t_items
            )
            blocks.append(f"""
            <div style="flex:1;display:grid;grid-template-columns:0.86fr 1.14fr;gap:20px;min-height:0;">
              <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:14px;min-height:0;">{bi_tiles}</div>
              <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:22px 26px;display:flex;flex-direction:column;justify-content:space-between;min-height:0;">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
                  <span style="font-size:13px;font-weight:800;color:{text_col};">{_esc(sc_meta['kpi_title_zh'])}趋势面板</span>
                  <span style="padding:3px 10px;border-radius:12px;background:{accent_soft};color:{accent};font-size:11px;font-weight:800;">LIVE TELEMETRY</span>
                </div>
                <div style="flex:1;min-height:0;">{_svg_chart_compact(accent, accent2, text_col, tk['td_border'], dark, 'bar_line', ax_labels, peak_badge)}</div>
                <div style="display:grid;grid-template-columns:repeat({max(len(t_items),1)},1fr);gap:10px;padding-top:12px;border-top:1px solid {tk['td_border']};font-size:12px;font-weight:700;">
                  {t_foot}
                </div>
              </div>
            </div>
            """)

        else:
            m_cards = []
            for i, m in enumerate(metrics):
                m_cards.append(f"""
                <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:18px 20px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;">
                  <div style="position:absolute;top:0;left:0;right:0;height:4px;background:{tk['card_top_bar']};"></div>
                  <div style="font-size:12.5px;font-weight:700;color:{muted};">{_esc(m.get('label',''))}</div>
                  <div style="font-size:{'40px' if n <= 4 else '34px'};font-weight:900;color:{text_col};font-family:{head_font};line-height:1.06;margin:6px 0;">{_esc(m.get('value',''))}</div>
                  <div>
                    {f'<div style="display:inline-block;font-size:11.5px;font-weight:800;color:{accent};background:{accent_soft};padding:2px 9px;border-radius:6px;margin-bottom:5px;">▲ {_esc(m.get("delta"))}</div>' if m.get('delta') else ''}
                    {f'<div style="font-size:12px;color:{muted};">{_esc(m.get("subtext"))}</div>' if m.get('subtext') else ''}
                  </div>
                </div>
                """)
            blocks.append(f'<div style="display:grid;grid-template-columns:repeat({min(n,4)},1fr);gap:16px;flex-shrink:0;">{"".join(m_cards)}</div>')
            if not has_extra:
                bm = sc_meta["benchmarks"] if pres.is_demo else [(m.get("label", "指标"), m.get("value", ""), 86 - idx_b * 8) for idx_b, m in enumerate(metrics[:3])]
                bm_bars = "".join(
                    f"""
                    <div>
                      <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:700;color:{text_col};margin-bottom:5px;"><span>{_esc(bl)}</span><span style="color:{accent if bi != 1 else accent2};">{_esc(bv)}</span></div>
                      <div style="height:7px;background:{track_bg};border-radius:4px;"><div style="width:{bw}%;height:100%;background:{accent if bi == 0 else (accent2 if bi == 1 else f'linear-gradient(90deg,{accent},{accent2})')};border-radius:4px;"></div></div>
                    </div>
                    """
                    for bi, (bl, bv, bw) in enumerate(bm)
                )
                blocks.append(f"""
                <div style="flex:1;display:grid;grid-template-columns:1.35fr 0.85fr;gap:18px;min-height:0;">
                  <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:18px 22px;display:flex;flex-direction:column;min-height:0;">
                    <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:800;color:{accent};letter-spacing:.1em;margin-bottom:6px;">
                      <span>{_esc(sc_meta['chart_title'])} // {_esc(sc_meta['kpi_title_zh'])}</span><span style="color:{muted};">{_esc(ax_range)}</span>
                    </div>
                    <div style="flex:1;min-height:0;">{_svg_chart_compact(accent, accent2, text_col, tk['td_border'], dark, 'bar_line', ax_labels, peak_badge)}</div>
                  </div>
                  <div style="background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};padding:18px 22px;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="font-size:12px;font-weight:800;color:{accent};letter-spacing:.1em;">BENCHMARK // 核心指标对标</div>
                    {bm_bars}
                  </div>
                </div>
                """)

    # --- 4C. TABLE ---
    if s.table:
        tbl = _table_dict(s.table)
        headers = [_esc(h) for h in tbl.get("headers", [])]
        rows = [[_esc(c) for c in r] for r in tbl.get("rows", [])]
        n_cols = len(headers)
        is_editorial_tbl = arch == "editorial_magazine"
        th_cells = []
        for ci, h in enumerate(headers):
            is_hi = ci == n_cols - 1 and n_cols > 2
            badge = ' <span style="font-size:10px;padding:2px 7px;border-radius:10px;background:rgba(255,255,255,0.22);margin-left:6px;">★ 领先</span>' if is_hi else ""
            if is_editorial_tbl:
                th_bg = "transparent"
                th_col = accent if is_hi else text_col
                th_border = f"2px solid {text_col}"
            else:
                th_bg = accent if is_hi else tk["th_bg"]
                th_col = pill_fg if is_hi else tk["th_text"]
                th_border = f"2px solid {tk['td_border']}"
            th_cells.append(
                f'<th style="padding:15px 18px;font-size:13.5px;font-weight:800;text-align:left;background:{th_bg};color:{th_col};border-bottom:{th_border};letter-spacing:.05em;">{h}{badge}</th>'
            )
        body_rows = []
        for ri, r in enumerate(rows):
            td_cells = []
            for ci, c in enumerate(r):
                is_hi = ci == n_cols - 1 and n_cols > 2
                bg_c = tk["hi_bg"] if is_hi else ("transparent" if is_editorial_tbl else (card_bg if ri % 2 == 0 else ("rgba(255,255,255,0.03)" if dark else "rgba(0,0,0,0.02)")))
                col_c = tk["hi_text"] if is_hi else text_col
                fw = "font-weight:800;" if (ci == 0 or is_hi) else "font-weight:500;"
                prefix = "✓ " if is_hi else ("◆ " if ci == 0 and not is_editorial_tbl else "")
                td_cells.append(
                    f'<td style="padding:16px 18px;font-size:15px;color:{col_c};background:{bg_c};{fw}border-bottom:1px solid {tk["td_border"]};">{prefix}{c}</td>'
                )
            body_rows.append(f"<tr>{''.join(td_cells)}</tr>")

        table_flex = "flex:1;" if not (s.cards or s.metrics or s.chart or s.image_url) else ""
        wrap_style = (
            f"{table_flex}border-top:2px solid {text_col};border-bottom:2px solid {text_col};"
            if is_editorial_tbl
            else f"{table_flex}background:{card_bg};border:{card_border};border-radius:{card_radius};box-shadow:{card_shadow};overflow:hidden;"
        )
        blocks.append(f"""
        <div style="{wrap_style}display:flex;flex-direction:column;justify-content:space-between;">
          <table style="width:100%;height:100%;border-collapse:collapse;">
            <thead><tr>{"".join(th_cells)}</tr></thead>
            <tbody>{"".join(body_rows)}</tbody>
          </table>
        </div>
        """)

    # --- 4D. NATIVE CHART & USER IMAGE ---
    if s.chart:
        blocks.append(f'<div style="flex:1;min-height:240px;background:{card_bg};border:{card_border};border-radius:{card_radius};padding:14px 18px;">{chart_fn(s.chart, 1180, 260, pres.theme)}</div>')
    if s.image_url:
        blocks.append(
            f'<div style="flex:1;min-height:220px;background:{card_bg};border:{card_border};border-radius:{card_radius};padding:12px;display:flex;align-items:center;justify-content:center;"><img alt="用户提供的图片" style="display:block;max-width:100%;max-height:310px;object-fit:contain;border-radius:6px;" src="{image_fn(s.image_url)}"></div>'
        )

    # --- 4E. MIXED BULLETS ---
    if bullets:
        b_items = "".join(
            f'<div style="background:{card_bg};border:{card_border};border-radius:{card_radius};padding:11px 16px;display:flex;align-items:center;gap:10px;"><span style="width:8px;height:8px;border-radius:50%;background:{accent};flex-shrink:0;"></span><span style="font-size:14.5px;font-weight:600;color:{text_col};">{b}</span></div>'
            for b in bullets
        )
        blocks.append(f'<div style="display:grid;grid-template-columns:repeat({min(len(bullets),3)},1fr);gap:12px;flex-shrink:0;">{b_items}</div>')

    # --- 4F. BOTTOM EXECUTIVE SYNTHESIS STRIP (only on executive_consulting & table slides so editorial/bento/swiss stay distinct!) ---
    if arch == "executive_consulting" and not (s.chart or s.image_url) and len(blocks) <= 2:
        blocks.append(f"""
        <div style="background:{tk['banner_bg']};color:{tk['banner_text']};border-radius:{card_radius};padding:12px 22px;display:flex;justify-content:space-between;align-items:center;flex-shrink:0;">
          <div style="display:flex;align-items:center;gap:12px;">
            <span style="font-size:11.5px;font-weight:800;letter-spacing:.1em;padding:3px 10px;background:rgba(255,255,255,0.16);border-radius:4px;">KEY TAKEAWAY</span>
            <span style="font-size:14px;font-weight:600;">{title}</span>
          </div>
          <span style="font-size:12px;font-family:monospace;opacity:0.85;">PAGE {idx+1:02d} / {total:02d}</span>
        </div>
        """)

    return "\n".join(blocks)
