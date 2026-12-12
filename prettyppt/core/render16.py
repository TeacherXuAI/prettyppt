"""Bespoke 26-Style Multi-Page HTML Rendering Engine for PrettyPPT (v2 High-Craft Edition).

The built-in showcases (W1-W8, C1-C8, A1-A10) render:
1. A poster/Keynote-grade 1440x810 cover with authentic visual centerpieces
   (Bento telemetry docks, macOS SaaS mockups, 3-pillar MECE previews, diagonal
   architectural photography splits, visionOS spatial glass windows, Feishu OKR
   dashboards, and Song-dynasty ink-wash landscapes with vertical cinnabar seals).
2. Full-canvas (1440x810), zero-dead-space continuation pages where each slide
   role (context, solution, evidence, comparison, business, process, closing)
   has a distinct, rich multi-zone visual architecture tailored to the style's
   structural shell and aesthetic tokens. Other briefs use content_html.
"""

import base64
import html
from functools import lru_cache
from pathlib import Path
from typing import Dict

from prettyppt.core.models import Presentation, Slide
from prettyppt.core.content_html import is_showcase, render_content
from prettyppt.core.inner_layouts import build_arch_stage
from prettyppt.core.scenario_signals import extract_cover_signals
from prettyppt.core.render_aesthetics import (
    AESTHETIC_TOKENS,
    render_aesthetic_cover,
    render_aesthetic_inner,
)

ASSETS_DIR = Path(__file__).resolve().parents[1] / "assets"


@lru_cache(maxsize=8)
def _asset_uri(filename: str) -> str:
    path = ASSETS_DIR / filename
    if not path.is_file():
        return ""
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{data}"


def _esc(val) -> str:
    return html.escape(str(val)) if val is not None else ""


def _role_badge(s: Slide, idx: int, lang: str = "en") -> str:
    if s.eyebrow:
        return _esc(s.eyebrow)
    role_map_en = {
        "context": f"0{idx + 1} · PROBLEM & INDUSTRY DIAGNOSIS",
        "solution": f"0{idx + 1} · CORE ARCHITECTURE & SOLUTION",
        "evidence": f"0{idx + 1} · TRACTION & NORTH-STAR METRICS",
        "comparison": f"0{idx + 1} · COMPETITIVE MATRIX & MOAT",
        "business": f"0{idx + 1} · BUSINESS MODEL & UNIT ECONOMICS",
        "process": f"0{idx + 1} · PRODUCT ROADMAP & MILESTONES",
        "closing": f"0{idx + 1} · CAPITAL ALLOCATION & NEXT STEPS",
    }
    role_map_zh = {
        "context": f"0{idx + 1} · 行业背景与核心痛点诊断",
        "solution": f"0{idx + 1} · 核心架构与解决方案",
        "evidence": f"0{idx + 1} · 关键增长数据与指标验证",
        "comparison": f"0{idx + 1} · 竞争格局与代际壁垒矩阵",
        "business": f"0{idx + 1} · 商业模式与单元经济模型",
        "process": f"0{idx + 1} · 阶段演进路线与里程碑",
        "closing": f"0{idx + 1} · 资源规划与下一步行动",
    }
    mapping = role_map_zh if lang == "zh" else role_map_en
    return mapping.get(s.slide_type, f"0{idx + 1} · EXECUTIVE BRIEFING")


def _style_asset_css(style_id: str, idx: int = 0) -> str:
    if idx != 0:
        return ""
    if style_id == "editorial_luxury":
        return f"<style>.ppt-asset-w4{{background-image:url('{_asset_uri('editorial.jpg')}');background-size:cover;background-position:center;}}</style>"
    if style_id == "editorial_split":
        return f"<style>.ppt-asset-w7{{background-image:url('{_asset_uri('architecture.jpg')}');background-size:cover;background-position:center;}}</style>"
    if style_id == "visionos_glass":
        return f"<style>.ppt-asset-w8{{background-image:url('{_asset_uri('glass.jpg')}');background-size:cover;background-position:center;}}</style>"
    if style_id == "oriental_classical":
        return f"<style>.ppt-asset-c8{{background-image:url('{_asset_uri('ink.jpg')}');background-size:cover;background-position:center;}}</style>"
    return ""


def _svg_growth_dashboard(accent: str, accent2: str, text_col: str, grid_col: str, dark: bool = False) -> str:
    """Renders a high-craft inline SVG multi-series growth & cohort chart for evidence dashboards."""
    bg_bar = "rgba(255,255,255,0.05)" if dark else "rgba(0,0,0,0.035)"
    uid = accent.lstrip("#")[:6]
    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 215" style="width:100%;height:100%;display:block;overflow:visible;">
      <defs>
        <linearGradient id="area-{uid}" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="{accent}" stop-opacity="0.36"/>
          <stop offset="100%" stop-color="{accent}" stop-opacity="0.0"/>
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
        <text x="93" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">Q1</text>

        <rect x="174" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="174" y="112" width="38" height="56" rx="4" fill="url(#bar-{uid})" opacity="0.8"/>
        <text x="193" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">Q2</text>

        <rect x="274" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="274" y="90" width="38" height="78" rx="4" fill="url(#bar-{uid})" opacity="0.85"/>
        <text x="293" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">Q3</text>

        <rect x="374" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="374" y="68" width="38" height="100" rx="4" fill="url(#bar-{uid})" opacity="0.9"/>
        <text x="393" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">Q4</text>

        <rect x="474" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="474" y="46" width="38" height="122" rx="4" fill="url(#bar-{uid})" opacity="0.95"/>
        <text x="493" y="190" fill="{text_col}" opacity="0.75" font-size="11" font-weight="600" text-anchor="middle">Q5</text>

        <rect x="574" y="34" width="38" height="134" rx="4" fill="{bg_bar}"/>
        <rect x="574" y="24" width="38" height="144" rx="4" fill="url(#bar-{uid})"/>
        <text x="593" y="190" fill="{accent}" font-size="11" font-weight="800" text-anchor="middle">Q6 (Current)</text>
      </g>
      <path d="M93,126 L193,104 L293,82 L393,58 L493,38 L593,18 L593,168 L93,168 Z" fill="url(#area-{uid})"/>
      <polyline points="93,126 193,104 293,82 393,58 493,38 593,18" fill="none" stroke="{accent2}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="93" cy="126" r="4.5" fill="{accent2}"/>
      <circle cx="193" cy="104" r="4.5" fill="{accent2}"/>
      <circle cx="293" cy="82" r="4.5" fill="{accent2}"/>
      <circle cx="393" cy="58" r="4.5" fill="{accent2}"/>
      <circle cx="493" cy="38" r="4.5" fill="{accent2}"/>
      <circle cx="593" cy="18" r="6.5" fill="{accent}"/>
      <rect x="556" y="0" width="74" height="18" rx="9" fill="{accent}"/>
      <text x="593" y="13" fill="{('#0A0912' if accent.upper() in ('#CCFF00', '#F2E205', '#F4B400', '#38BDF8', '#2DD4BF') else '#FFFFFF')}" font-size="10" font-weight="800" text-anchor="middle">+210% YoY</text>
    </svg>
    """


STYLE_TOKENS: Dict[str, dict] = {
    "apple_titanium": dict(
        code="W1",
        lang="en",
        shell="bento_dark",
        inner_arch="bento_grid",
        bg="radial-gradient(ellipse at 50% 12%, #242736 0%, #11131A 58%, #08090D 100%)",
        font="-apple-system,BlinkMacSystemFont,'SF Pro Display','PingFang SC',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'SF Pro Display','PingFang SC',sans-serif",
        text="#F5F5F7",
        muted="#9496A1",
        accent="#2997FF",
        accent2="#64D2FF",
        accent_soft="rgba(41,151,255,0.15)",
        accent_border="rgba(41,151,255,0.38)",
        card_bg="linear-gradient(165deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0.025) 100%)",
        card_alt="linear-gradient(165deg, rgba(41,151,255,0.14) 0%, rgba(255,255,255,0.03) 100%)",
        card_border="1px solid rgba(255,255,255,0.12)",
        card_radius="18px",
        card_shadow="0 16px 40px rgba(0,0,0,0.45)",
        card_top_bar="linear-gradient(90deg,transparent,rgba(255,255,255,0.45),transparent)",
        th_bg="rgba(255,255,255,0.06)",
        th_text="#A1A1AA",
        td_border="rgba(255,255,255,0.08)",
        hi_bg="rgba(41,151,255,0.13)",
        hi_text="#64D2FF",
        banner_bg="linear-gradient(90deg, rgba(41,151,255,0.18), rgba(100,210,255,0.06))",
        banner_text="#F5F5F7",
        dark=True,
    ),
    "goldman_institutional": dict(
        code="W2",
        lang="en",
        shell="institutional_top",
        inner_arch="executive_consulting",
        bg="#F8FAFC",
        font="-apple-system,BlinkMacSystemFont,'Inter','PingFang SC',sans-serif",
        head_font="'Georgia','Songti SC',serif",
        text="#00204A",
        muted="#5A6B82",
        accent="#00204A",
        accent2="#C5A049",
        accent_soft="rgba(197,160,73,0.15)",
        accent_border="rgba(197,160,73,0.45)",
        card_bg="#FFFFFF",
        card_alt="#F1F5F9",
        card_border="1px solid #D8E0EA",
        card_radius="4px",
        card_shadow="0 4px 16px rgba(0,32,74,0.05)",
        card_top_bar="#00204A",
        th_bg="#00204A",
        th_text="#FFFFFF",
        td_border="#E2E8F0",
        hi_bg="#F5F0E1",
        hi_text="#00204A",
        banner_bg="#00204A",
        banner_text="#FFFFFF",
        dark=False,
    ),
    "silicon_valley": dict(
        code="W3",
        lang="en",
        shell="bento_light",
        inner_arch="bento_grid",
        bg="#FAFBFD",
        font="-apple-system,BlinkMacSystemFont,'Inter','PingFang SC',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'Inter','PingFang SC',sans-serif",
        text="#0A2540",
        muted="#5E6E82",
        accent="#635BFF",
        accent2="#00D4FF",
        accent_soft="rgba(99,91,255,0.1)",
        accent_border="rgba(99,91,255,0.28)",
        card_bg="#FFFFFF",
        card_alt="#0A2540",
        card_border="1px solid #E2E8F0",
        card_radius="16px",
        card_shadow="0 12px 32px rgba(10,37,64,0.06)",
        card_top_bar="linear-gradient(90deg,#635BFF,#00D4FF)",
        th_bg="#F4F5FF",
        th_text="#635BFF",
        td_border="#EDF2F7",
        hi_bg="#F3F2FF",
        hi_text="#635BFF",
        banner_bg="linear-gradient(90deg,#0A2540,#1E1B4B)",
        banner_text="#FFFFFF",
        dark=False,
    ),
    "editorial_luxury": dict(
        code="W4",
        lang="en",
        shell="sidebar_editorial",
        inner_arch="editorial_magazine",
        bg="#F7F3EB",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="'Georgia','Didot','Songti SC',serif",
        text="#1C1612",
        muted="#726558",
        accent="#9C7A44",
        accent2="#1C1612",
        accent_soft="rgba(156,122,68,0.12)",
        accent_border="rgba(156,122,68,0.35)",
        card_bg="#FCFBF8",
        card_alt="#EFE9DC",
        card_border="1px solid #DED5C4",
        card_radius="2px",
        card_shadow="0 6px 20px rgba(28,22,18,0.04)",
        card_top_bar="#1C1612",
        th_bg="#EFE9DC",
        th_text="#1C1612",
        td_border="#DED5C4",
        hi_bg="#F2EBDC",
        hi_text="#8A6832",
        banner_bg="#1C1612",
        banner_text="#F7F3EB",
        dark=False,
    ),
    # W5 REMAKE: Swiss International Red & White (Bold Red Poster Grid)
    "data_journalism": dict(
        code="W5",
        lang="en",
        shell="swiss_red",
        inner_arch="swiss_modular",
        bg="#FFFFFF",
        font="'Helvetica Neue','Arial','PingFang SC',sans-serif",
        head_font="'Helvetica Neue','Arial Black','PingFang SC',sans-serif",
        text="#111111",
        muted="#555555",
        accent="#E11D2E",
        accent2="#111111",
        accent_soft="#FCECEF",
        accent_border="#E11D2E",
        card_bg="#F7F7F7",
        card_alt="#E11D2E",
        card_border="2px solid #111111",
        card_radius="0px",
        card_shadow="none",
        card_top_bar="#E11D2E",
        th_bg="#111111",
        th_text="#FFFFFF",
        td_border="#CCCCCC",
        hi_bg="#FDECEF",
        hi_text="#E11D2E",
        banner_bg="#E11D2E",
        banner_text="#FFFFFF",
        dark=False,
    ),
    # W6 REMAKE: Industrial Brushed Metal & Braun Signal Orange
    "brutalist_impact": dict(
        code="W6",
        lang="en",
        shell="industrial_metal",
        inner_arch="swiss_modular",
        bg="linear-gradient(180deg,#E2E5EA 0%,#D4D8DF 100%)",
        font="'SF Mono','Helvetica Neue','PingFang SC',sans-serif",
        head_font="'Helvetica Neue','PingFang SC',sans-serif",
        text="#1C1F24",
        muted="#555E6B",
        accent="#FF4F00",
        accent2="#343A42",
        accent_soft="rgba(255,79,0,0.12)",
        accent_border="rgba(255,79,0,0.45)",
        card_bg="#EDF0F3",
        card_alt="#DFE3E8",
        card_border="1.5px solid #AEB6C2",
        card_radius="4px",
        card_shadow="inset 0 1px 0 rgba(255,255,255,0.85), 0 4px 12px rgba(28,31,36,0.08)",
        card_top_bar="linear-gradient(90deg,#343A42 75%,#FF4F00 75%)",
        th_bg="#2B3038",
        th_text="#EDF0F3",
        td_border="#B9C1CC",
        hi_bg="rgba(255,79,0,0.12)",
        hi_text="#D94200",
        banner_bg="#24282E",
        banner_text="#EDF0F3",
        dark=False,
    ),
    "editorial_split": dict(
        code="W7",
        lang="en",
        shell="sidebar_split",
        inner_arch="swiss_modular",
        bg="#0D0E11",
        font="-apple-system,BlinkMacSystemFont,'Inter','PingFang SC',sans-serif",
        head_font="'Arial Black','Inter','PingFang SC',sans-serif",
        text="#F4F4F6",
        muted="#9CA3AF",
        accent="#D9FF00",
        accent2="#FF3B1D",
        accent_soft="rgba(217,255,0,0.14)",
        accent_border="rgba(217,255,0,0.4)",
        card_bg="#171920",
        card_alt="#1F222C",
        card_border="1px solid #2D313E",
        card_radius="4px",
        card_shadow="0 12px 28px rgba(0,0,0,0.45)",
        card_top_bar="#D9FF00",
        th_bg="#D9FF00",
        th_text="#0D0E11",
        td_border="#2D313E",
        hi_bg="rgba(217,255,0,0.14)",
        hi_text="#D9FF00",
        banner_bg="#D9FF00",
        banner_text="#0D0E11",
        dark=True,
    ),
    # W8 REMAKE: Bioluminescent Deep Ocean Teal & Frosted Aqua Glass
    "visionos_glass": dict(
        code="W8",
        lang="en",
        shell="spatial_glass",
        inner_arch="bento_grid",
        bg="radial-gradient(ellipse at 20% 15%, #0B4650 0%, #05252E 52%, #03151B 100%)",
        font="-apple-system,BlinkMacSystemFont,'SF Pro Display','PingFang SC',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'SF Pro Display','PingFang SC',sans-serif",
        text="#ECFEFF",
        muted="#8CE0D9",
        accent="#00E5C3",
        accent2="#38BDF8",
        accent_soft="rgba(0,229,195,0.16)",
        accent_border="rgba(0,229,195,0.42)",
        card_bg="linear-gradient(145deg, rgba(0,229,195,0.12) 0%, rgba(255,255,255,0.04) 100%)",
        card_alt="linear-gradient(145deg, rgba(0,229,195,0.20) 0%, rgba(56,189,248,0.08) 100%)",
        card_border="1px solid rgba(140,224,217,0.26)",
        card_radius="20px",
        card_shadow="0 16px 36px rgba(0,0,0,0.38)",
        card_top_bar="linear-gradient(90deg,transparent,rgba(0,229,195,0.75),transparent)",
        th_bg="rgba(0,229,195,0.16)",
        th_text="#00E5C3",
        td_border="rgba(140,224,217,0.14)",
        hi_bg="rgba(0,229,195,0.15)",
        hi_text="#00E5C3",
        banner_bg="linear-gradient(90deg, rgba(0,229,195,0.24), rgba(56,189,248,0.18))",
        banner_text="#ECFEFF",
        dark=True,
    ),
    "feishu_workplace": dict(
        code="C1",
        lang="zh",
        shell="bento_light",
        inner_arch="product_stream",
        bg="#F4F6FA",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        text="#1F2329",
        muted="#646A73",
        accent="#3370FF",
        accent2="#00B42A",
        accent_soft="#E8F3FF",
        accent_border="#BACEFD",
        card_bg="#FFFFFF",
        card_alt="#F0F5FF",
        card_border="1px solid #DEE0E3",
        card_radius="12px",
        card_shadow="0 6px 20px rgba(31,35,41,0.05)",
        card_top_bar="linear-gradient(90deg,#3370FF,#14C9C9)",
        th_bg="#F2F3F5",
        th_text="#1F2329",
        td_border="#EBEEF5",
        hi_bg="#E8F3FF",
        hi_text="#3370FF",
        banner_bg="linear-gradient(90deg,#1F2329,#2B3240)",
        banner_text="#FFFFFF",
        dark=False,
    ),
    "alibaba_commercial": dict(
        code="C2",
        lang="zh",
        shell="banner_commercial",
        inner_arch="product_stream",
        bg="#FAF8F5",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        text="#18181B",
        muted="#68635E",
        accent="#FF5000",
        accent2="#FF8800",
        accent_soft="#FFF0E6",
        accent_border="#FFCCA8",
        card_bg="#FFFFFF",
        card_alt="#FFF5EE",
        card_border="1px solid #F3DCD0",
        card_radius="12px",
        card_shadow="0 8px 24px rgba(255,80,0,0.06)",
        card_top_bar="linear-gradient(90deg,#FF5000,#FF8800)",
        th_bg="#FF5000",
        th_text="#FFFFFF",
        td_border="#F5E3D8",
        hi_bg="#FFF0E6",
        hi_text="#FF5000",
        banner_bg="linear-gradient(90deg,#FF5000,#FF7700)",
        banner_text="#FFFFFF",
        dark=False,
    ),
    "government_formal": dict(
        code="C3",
        lang="zh",
        shell="formal_redgold",
        inner_arch="executive_consulting",
        bg="#FCFBF7",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="'Songti SC','STSong','PingFang SC',serif",
        text="#1C1917",
        muted="#68625D",
        accent="#B81B1B",
        accent2="#C59B27",
        accent_soft="#FDF2F2",
        accent_border="#F2C4C4",
        card_bg="#FFFFFF",
        card_alt="#FFF9F5",
        card_border="1px solid #E6DEC8",
        card_radius="4px",
        card_shadow="0 4px 16px rgba(184,27,27,0.04)",
        card_top_bar="#B81B1B",
        th_bg="#B81B1B",
        th_text="#FFFFFF",
        td_border="#E6DEC8",
        hi_bg="#FDF2F2",
        hi_text="#B81B1B",
        banner_bg="linear-gradient(90deg,#9E1414,#B81B1B)",
        banner_text="#FFFFFF",
        dark=False,
    ),
    # C4 REMAKE: Warm Architectural Stone & Charcoal MECE Consulting
    "mckinsey_mece": dict(
        code="C4",
        lang="zh",
        shell="consulting_stone",
        inner_arch="executive_consulting",
        bg="#EFECE6",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        text="#202328",
        muted="#5F6368",
        accent="#9B2C2C",
        accent2="#4A6670",
        accent_soft="rgba(155,44,44,0.10)",
        accent_border="rgba(155,44,44,0.32)",
        card_bg="#FFFFFF",
        card_alt="#F6F4EF",
        card_border="1px solid #D8D3C9",
        card_radius="3px",
        card_shadow="0 4px 14px rgba(32,35,40,0.04)",
        card_top_bar="linear-gradient(90deg,#202328 74%,#9B2C2C 74%)",
        th_bg="#202328",
        th_text="#EFECE6",
        td_border="#D8D3C9",
        hi_bg="#FAF0F0",
        hi_text="#9B2C2C",
        banner_bg="#202328",
        banner_text="#EFECE6",
        dark=False,
    ),
    # C5 REMAKE: Cream Matcha & Hinoki Minimalist
    "clean_tech_lab": dict(
        code="C5",
        lang="zh",
        shell="cream_matcha",
        inner_arch="editorial_magazine",
        bg="#F7F5EE",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB',sans-serif",
        head_font="'Songti SC','Georgia','PingFang SC',serif",
        text="#243328",
        muted="#5E7062",
        accent="#4E7358",
        accent2="#C98E32",
        accent_soft="#E7F0E7",
        accent_border="#BFD4C1",
        card_bg="#FFFFFF",
        card_alt="#EDF3EC",
        card_border="1px solid #D8E4D8",
        card_radius="14px",
        card_shadow="0 8px 22px rgba(36,51,40,0.05)",
        card_top_bar="linear-gradient(90deg,#4E7358 78%,#C98E32 78%)",
        th_bg="#4E7358",
        th_text="#F7F5EE",
        td_border="#D8E4D8",
        hi_bg="#EDF4ED",
        hi_text="#395A42",
        banner_bg="#2E4636",
        banner_text="#F7F5EE",
        dark=False,
    ),
    "social_green": dict(
        code="C6",
        lang="zh",
        shell="bento_light",
        inner_arch="product_stream",
        bg="linear-gradient(160deg,#F0FBF5 0%,#FFFFFF 65%)",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        text="#111827",
        muted="#52635A",
        accent="#07C160",
        accent2="#059669",
        accent_soft="#E6F9EE",
        accent_border="#A7F3D0",
        card_bg="#FFFFFF",
        card_alt="#F0FDF4",
        card_border="1px solid #D1FAE5",
        card_radius="20px",
        card_shadow="0 10px 28px rgba(7,193,96,0.06)",
        card_top_bar="linear-gradient(90deg,#07C160,#34D399)",
        th_bg="#E6F9EE",
        th_text="#065F46",
        td_border="#D1FAE5",
        hi_bg="#ECFDF5",
        hi_text="#07C160",
        banner_bg="linear-gradient(90deg,#064E3B,#047857)",
        banner_text="#FFFFFF",
        dark=False,
    ),
    # C7 REMAKE: Obsidian Black & Champagne Gold Private Banking Luxury
    "financial_banking": dict(
        code="C7",
        lang="zh",
        shell="obsidian_gold",
        inner_arch="executive_consulting",
        bg="radial-gradient(ellipse at 75% 15%, #231E15 0%, #11100D 55%, #0A0907 100%)",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="'Georgia','Songti SC',serif",
        text="#F5EFE3",
        muted="#A89F8D",
        accent="#D4AF6A",
        accent2="#9E7E43",
        accent_soft="rgba(212,175,106,0.16)",
        accent_border="rgba(212,175,106,0.44)",
        card_bg="#181611",
        card_alt="#211D16",
        card_border="1px solid rgba(212,175,106,0.26)",
        card_radius="4px",
        card_shadow="0 14px 32px rgba(0,0,0,0.48)",
        card_top_bar="linear-gradient(90deg,#D4AF6A,#8F733E)",
        th_bg="#241F16",
        th_text="#E5C88B",
        td_border="rgba(212,175,106,0.18)",
        hi_bg="rgba(212,175,106,0.15)",
        hi_text="#E5C88B",
        banner_bg="linear-gradient(90deg,#231D13,#15120C)",
        banner_text="#E5C88B",
        dark=True,
    ),
    "oriental_classical": dict(
        code="C8",
        lang="zh",
        shell="oriental_scroll",
        inner_arch="editorial_magazine",
        bg="#F5F0E4",
        font="'Songti SC','STSong','SimSun',serif",
        head_font="'Songti SC','STSong','SimSun',serif",
        text="#221E1B",
        muted="#75685A",
        accent="#A62B2B",
        accent2="#B89B72",
        accent_soft="rgba(166,43,43,0.1)",
        accent_border="rgba(166,43,43,0.35)",
        card_bg="rgba(255,253,249,0.86)",
        card_alt="rgba(242,235,221,0.9)",
        card_border="1px solid #D8CEBE",
        card_radius="2px",
        card_shadow="0 6px 18px rgba(34,30,27,0.04)",
        card_top_bar="#A62B2B",
        th_bg="#EAE2D3",
        th_text="#221E1B",
        td_border="#DDD3C2",
        hi_bg="rgba(166,43,43,0.08)",
        hi_text="#A62B2B",
        banner_bg="#221E1B",
        banner_text="#F5F0E4",
        dark=False,
    ),
}


def _render_cover(style_id: str, total: int, pres: Presentation, s: Slide) -> str:
    tk = STYLE_TOKENS.get(style_id, STYLE_TOKENS["apple_titanium"])
    title = _esc(s.title)
    subtitle = _esc(s.subtitle) if s.subtitle else ""
    eyebrow = _esc(s.eyebrow) if s.eyebrow else ""
    footer_text = "演示示例 · 内容与数据为虚构占位" if pres.is_demo else _esc(s.footer or "")
    asset_css = _style_asset_css(style_id)
    sig = extract_cover_signals(pres)
    k0, k1, k2, k3 = sig["k0"], sig["k1"], sig["k2"], sig["k3"]
    v0, l0, d0 = _esc(k0["value"]), _esc(k0["label"]), _esc(k0["delta"] or k0["subtext"] or sig["kpi_title_zh"])
    v1, l1, d1 = _esc(k1["value"]), _esc(k1["label"]), _esc(k1["delta"] or k1["subtext"] or "已核验")
    v2, l2, d2 = _esc(k2["value"]), _esc(k2["label"]), _esc(k2["delta"] or k2["subtext"] or "核心指标")
    v3, l3, d3 = _esc(k3["value"]), _esc(k3["label"]), _esc(k3["delta"] or k3["subtext"] or "持续追踪")
    ch0, ch1, ch2 = _esc(sig["chapters"][0]), _esc(sig["chapters"][1]), _esc(sig["chapters"][2])
    kpi_title = _esc(sig["kpi_title"])
    kpi_title_zh = _esc(sig["kpi_title_zh"])
    en_tag = _esc(sig["en_tag"])
    name_zh = _esc(sig["name_zh"])
    summary_line = _esc(sig["summary_line"])

    # W1: Apple Titanium Dark Keynote
    if style_id == "apple_titanium":
        eb = eyebrow or (en_tag if pres.is_demo else _esc(pres.scenario_id.upper()))
        return f"""
        <div style="width:100%;height:100%;{f'background:{tk["bg"]};color:{tk["text"]};font-family:{tk["font"]};'}padding:48px 76px 32px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;width:860px;height:420px;top:-120px;left:290px;background:radial-gradient(ellipse,rgba(41,151,255,0.22) 0%,rgba(100,210,255,0.06) 45%,transparent 72%);filter:blur(36px);pointer-events:none;"></div>
          <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;">
            <div style="display:inline-flex;align-items:center;gap:10px;padding:7px 18px;border-radius:24px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.14);">
              <span style="width:8px;height:8px;border-radius:50%;background:#2997FF;box-shadow:0 0 10px #2997FF;"></span>
              <span style="font-size:12px;font-weight:700;letter-spacing:.2em;color:#E5E5EA;text-transform:uppercase;">{eb}</span>
            </div>
            <span style="font-size:13px;color:#86868B;letter-spacing:.12em;font-weight:600;">TITANIUM EDITION · {total:02d} SLIDES</span>
          </div>

          <div style="text-align:center;max-width:1080px;margin:0 auto;position:relative;z-index:2;">
            <div style="font-size:15px;font-weight:700;letter-spacing:.28em;color:#2997FF;text-transform:uppercase;margin-bottom:16px;">{kpi_title}</div>
            <h1 style="font-size:70px;font-weight:800;letter-spacing:-.035em;line-height:1.1;margin:0 0 22px;background:linear-gradient(180deg,#FFFFFF 35%,#9496A1 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{title}</h1>
            {f'<div style="font-size:22px;color:#A1A1AA;font-weight:400;max-width:860px;margin:0 auto;line-height:1.55;">{subtitle}</div>' if subtitle else ''}
          </div>

          <div style="display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;gap:18px;position:relative;z-index:2;">
            <div style="background:linear-gradient(160deg,rgba(41,151,255,0.2),rgba(255,255,255,0.03));border:1px solid rgba(41,151,255,0.38);border-radius:18px;padding:20px 24px;display:flex;flex-direction:column;justify-content:space-between;">
              <div style="font-size:11px;font-weight:700;color:#64D2FF;letter-spacing:.16em;text-transform:uppercase;">{name_zh} · OVERVIEW</div>
              <div style="font-size:16px;font-weight:600;color:#F5F5F7;margin-top:8px;line-height:1.45;">{_esc(pres.audience or en_tag)}</div>
            </div>
            <div style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.11);border-radius:18px;padding:20px 24px;">
              <div style="font-size:12px;color:#86868B;margin-bottom:6px;">{l0}</div>
              <div style="font-size:32px;font-weight:800;color:#FFFFFF;letter-spacing:-.02em;">{v0}</div>
              <div style="font-size:12px;color:#2997FF;font-weight:600;margin-top:4px;">▲ {d0}</div>
            </div>
            <div style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.11);border-radius:18px;padding:20px 24px;">
              <div style="font-size:12px;color:#86868B;margin-bottom:6px;">{l1}</div>
              <div style="font-size:32px;font-weight:800;color:#64D2FF;letter-spacing:-.02em;">{v1}</div>
              <div style="font-size:12px;color:#A1A1AA;margin-top:4px;">{d1}</div>
            </div>
            <div style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.11);border-radius:18px;padding:20px 24px;">
              <div style="font-size:12px;color:#86868B;margin-bottom:6px;">{l2}</div>
              <div style="font-size:32px;font-weight:800;color:#FFFFFF;letter-spacing:-.02em;">{v2}</div>
              <div style="font-size:12px;color:#2997FF;font-weight:600;margin-top:4px;">{d2}</div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;color:#6E6E73;border-top:1px solid rgba(255,255,255,0.08);padding-top:12px;position:relative;z-index:2;">
            <span>{footer_text}</span><span>01 / {total:02d}</span>
          </div>
        </div>
        """

    # W2: Goldman Institutional Navy
    if style_id == "goldman_institutional":
        return f"""
        <div style="width:100%;height:100%;background:#FFFFFF;color:#00204A;font-family:{tk['font']};display:flex;position:relative;box-sizing:border-box;">
          <div style="width:39%;background:linear-gradient(180deg,#00204A 0%,#00122E 100%);padding:54px 52px 36px;display:flex;flex-direction:column;justify-content:space-between;color:#FFFFFF;position:relative;overflow:hidden;">
            <div>
              <div style="font-size:12px;color:#C5A049;letter-spacing:.24em;text-transform:uppercase;font-weight:700;">{eyebrow or en_tag}</div>
              <div style="width:48px;height:2px;background:#C5A049;margin:16px 0 24px;"></div>
              <div style="font-size:21px;font-family:'Georgia',serif;color:#E2E8F0;line-height:1.5;font-weight:400;">{_esc(pres.purpose or 'Institutional Memorandum & Quantitative Research')}</div>
            </div>
            <div style="border-top:1px solid rgba(197,160,73,0.35);padding-top:22px;position:relative;z-index:1;">
              <div style="font-size:74px;font-weight:300;color:#C5A049;line-height:1;font-family:'Georgia',serif;margin-bottom:10px;">{_esc(pres.date or ('2026' if pres.is_demo else f'{total:02d}P'))}</div>
              <div style="font-size:12px;color:rgba(255,255,255,0.7);letter-spacing:.18em;text-transform:uppercase;">{name_zh} · EXECUTIVE BOOK</div>
            </div>
          </div>
          <div style="flex:1;padding:54px 68px 36px;display:flex;flex-direction:column;justify-content:space-between;background:#F8FAFC;">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #00204A;padding-bottom:14px;">
              <span style="font-size:12px;font-weight:700;color:#00204A;letter-spacing:.15em;text-transform:uppercase;">{en_tag}</span>
              <span style="font-size:12px;font-weight:700;color:#C5A049;letter-spacing:.12em;">ISSUE 01 / {total:02d}</span>
            </div>
            <div>
              <div style="width:52px;height:3px;background:#C5A049;margin-bottom:22px;"></div>
              <h1 style="font-size:56px;font-weight:700;color:#00204A;line-height:1.15;margin:0 0 22px;font-family:'Georgia','Songti SC',serif;">{title}</h1>
              {f'<div style="font-size:20px;color:#334155;line-height:1.65;margin-bottom:32px;border-left:3px solid #C5A049;padding-left:18px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;background:#FFFFFF;border:1px solid #CBD5E1;border-top:3px solid #00204A;padding:20px 24px;">
                <div><div style="font-size:11px;color:#64748B;font-weight:700;letter-spacing:.08em;">{l0}</div><div style="font-size:26px;font-weight:700;color:#00204A;font-family:'Georgia',serif;margin-top:6px;">{v0}</div></div>
                <div style="border-left:1px solid #E2E8F0;padding-left:16px;"><div style="font-size:11px;color:#64748B;font-weight:700;letter-spacing:.08em;">{l1}</div><div style="font-size:26px;font-weight:700;color:#C5A049;font-family:'Georgia',serif;margin-top:6px;">{v1}</div></div>
                <div style="border-left:1px solid #E2E8F0;padding-left:16px;"><div style="font-size:11px;color:#64748B;font-weight:700;letter-spacing:.08em;">{l2}</div><div style="font-size:26px;font-weight:700;color:#00204A;font-family:'Georgia',serif;margin-top:6px;">{v2}</div></div>
              </div>
            </div>
            <div style="display:flex;justify-content:space-between;font-size:12px;color:#64748B;border-top:1px solid #CBD5E1;padding-top:12px;">
              <span>{footer_text}</span><span>PAGE 01 OF {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # W3: Silicon Valley Modern SaaS
    if style_id == "silicon_valley":
        return f"""
        <div style="width:100%;height:100%;background:#FAFBFD;color:#0A2540;font-family:{tk['font']};display:flex;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 85% 15%,rgba(99,91,255,0.12),transparent 55%),radial-gradient(ellipse at 15% 85%,rgba(0,212,255,0.1),transparent 50%);pointer-events:none;"></div>
          <div style="flex:1.15;padding:54px 36px 36px 72px;display:flex;flex-direction:column;justify-content:space-between;position:relative;z-index:2;">
            <div style="display:inline-flex;align-items:center;gap:10px;padding:6px 16px;border-radius:20px;background:#F0EFFF;border:1px solid #D6D3FF;width:fit-content;">
              <span style="width:9px;height:9px;border-radius:50%;background:linear-gradient(135deg,#635BFF,#00D4FF);"></span>
              <span style="font-size:12px;font-weight:800;color:#635BFF;letter-spacing:.1em;text-transform:uppercase;">{eyebrow or en_tag}</span>
            </div>
            <div>
              <h1 style="font-size:62px;font-weight:800;color:#0A2540;line-height:1.1;letter-spacing:-.035em;margin:0 0 20px;">{title}</h1>
              {f'<div style="font-size:20px;color:#425466;line-height:1.6;margin-bottom:28px;max-width:94%;">{subtitle}</div>' if subtitle else ''}
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;">
                <div style="background:#FFFFFF;border:1px solid #E2E8F0;border-top:3px solid #635BFF;border-radius:12px;padding:16px 18px;box-shadow:0 8px 20px rgba(10,37,64,0.04);">
                  <div style="font-size:26px;font-weight:800;color:#0A2540;">{v0}</div>
                  <div style="font-size:12px;color:#64748B;font-weight:600;margin-top:4px;">{l0}</div>
                </div>
                <div style="background:#FFFFFF;border:1px solid #E2E8F0;border-top:3px solid #00D4FF;border-radius:12px;padding:16px 18px;box-shadow:0 8px 20px rgba(10,37,64,0.04);">
                  <div style="font-size:26px;font-weight:800;color:#635BFF;">{v1}</div>
                  <div style="font-size:12px;color:#64748B;font-weight:600;margin-top:4px;">{l1}</div>
                </div>
                <div style="background:#FFFFFF;border:1px solid #E2E8F0;border-top:3px solid #10B981;border-radius:12px;padding:16px 18px;box-shadow:0 8px 20px rgba(10,37,64,0.04);">
                  <div style="font-size:26px;font-weight:800;color:#0A2540;">{v2}</div>
                  <div style="font-size:12px;color:#64748B;font-weight:600;margin-top:4px;">{l2}</div>
                </div>
              </div>
            </div>
            <div style="font-size:12px;color:#64748B;">{footer_text}</div>
          </div>

          <div style="width:45%;padding:54px 72px 36px 16px;display:flex;flex-direction:column;justify-content:center;position:relative;z-index:2;">
            <div style="background:#0A2540;border-radius:20px;padding:26px;box-shadow:0 28px 60px rgba(10,37,64,0.26);border:1px solid rgba(255,255,255,0.12);color:#FFFFFF;">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;padding-bottom:14px;border-bottom:1px solid rgba(255,255,255,0.1);">
                <div style="display:flex;gap:8px;">
                  <span style="width:11px;height:11px;border-radius:50%;background:#FF5F57;"></span>
                  <span style="width:11px;height:11px;border-radius:50%;background:#FFBD2E;"></span>
                  <span style="width:11px;height:11px;border-radius:50%;background:#28CA41;"></span>
                </div>
                <span style="font-size:11px;font-family:monospace;color:#00D4FF;background:rgba(0,212,255,0.12);padding:3px 10px;border-radius:12px;">{_esc(pres.scenario_id)} // live</span>
              </div>
              <div style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:14px 16px;margin-bottom:14px;font-family:monospace;font-size:12px;">
                <div style="color:#A5B4FC;margin-bottom:6px;">$ prettyppt --scenario {_esc(pres.scenario_id)}</div>
                <div style="color:#34D399;">✓ {summary_line}</div>
              </div>
              <div style="height:175px;">
                {_svg_growth_dashboard("#635BFF", "#00D4FF", "#E2E8F0", "rgba(255,255,255,0.12)", dark=True)}
              </div>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px;padding-top:14px;border-top:1px solid rgba(255,255,255,0.1);">
                <div style="background:rgba(99,91,255,0.22);padding:12px;border-radius:10px;"><div style="font-size:20px;font-weight:800;color:#FFFFFF;">{v2}</div><div style="font-size:11px;color:#CBD5E1;">{l2}</div></div>
                <div style="background:rgba(0,212,255,0.15);padding:12px;border-radius:10px;"><div style="font-size:20px;font-weight:800;color:#00D4FF;">{v3}</div><div style="font-size:11px;color:#CBD5E1;">{l3}</div></div>
              </div>
            </div>
          </div>
        </div>
        """

    # W4: Editorial Luxury (with editorial.jpg)
    if style_id == "editorial_luxury":
        return f"""{asset_css}
        <div style="width:100%;height:100%;background:#F7F3EB;color:#1C1612;font-family:{tk['head_font']};display:flex;position:relative;overflow:hidden;box-sizing:border-box;">
          <div class="ppt-asset-w4" style="width:44%;height:100%;position:relative;overflow:hidden;">
            <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(28,22,18,0.15) 0%,transparent 60%,#F7F3EB 100%);"></div>
            <div style="position:absolute;bottom:36px;left:42px;background:rgba(247,243,235,0.92);padding:12px 20px;border-left:3px solid #9C7A44;font-family:{tk['font']};">
              <div style="font-size:10px;letter-spacing:.22em;color:#9C7A44;font-weight:700;">{en_tag}</div>
              <div style="font-size:13px;color:#1C1612;margin-top:2px;font-weight:600;">{name_zh} — {total:02d} Plates</div>
            </div>
          </div>
          <div style="flex:1;padding:56px 76px 36px 48px;display:flex;flex-direction:column;justify-content:space-between;">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #D8CEBE;padding-bottom:14px;font-family:{tk['font']};">
              <span style="font-size:11px;color:#9C7A44;letter-spacing:.28em;text-transform:uppercase;font-weight:700;">{eyebrow or en_tag}</span>
              <span style="font-size:12px;color:#726558;font-style:italic;font-family:'Georgia',serif;">Vol. I</span>
            </div>
            <div>
              <div style="font-size:14px;color:#9C7A44;font-style:italic;margin-bottom:14px;">“{_esc(pres.purpose or 'Curatorial perspective and refined craft.')}”</div>
              <h1 style="font-size:60px;font-weight:400;color:#1C1612;line-height:1.14;letter-spacing:.01em;margin:0 0 24px;">{title}</h1>
              <div style="display:flex;align-items:center;gap:14px;margin-bottom:24px;">
                <span style="height:1.5px;background:#9C7A44;width:64px;"></span>
                <span style="width:7px;height:7px;background:#9C7A44;transform:rotate(45deg);"></span>
                <span style="height:1px;background:#D8CEBE;flex:1;"></span>
              </div>
              {f'<div style="font-size:20px;color:#574C41;line-height:1.75;margin-bottom:32px;font-family:{tk["font"]};">{subtitle}</div>' if subtitle else ''}
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;border-top:1.5px solid #1C1612;padding-top:20px;font-family:{tk['font']};">
                <div><div style="font-size:11px;color:#9C7A44;letter-spacing:.15em;">CHAPTER I</div><div style="font-size:15px;font-weight:700;color:#1C1612;margin-top:4px;line-height:1.35;">{ch0}</div></div>
                <div><div style="font-size:11px;color:#9C7A44;letter-spacing:.15em;">CHAPTER II</div><div style="font-size:15px;font-weight:700;color:#1C1612;margin-top:4px;line-height:1.35;">{ch1}</div></div>
                <div><div style="font-size:11px;color:#9C7A44;letter-spacing:.15em;">CHAPTER III</div><div style="font-size:15px;font-weight:700;color:#1C1612;margin-top:4px;line-height:1.35;">{ch2}</div></div>
              </div>
            </div>
            <div style="display:flex;justify-content:space-between;font-size:12px;color:#8C7A66;border-top:1px solid #D8CEBE;padding-top:12px;font-family:{tk['font']};">
              <span>{footer_text}</span><span>PLATE 01 / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # W5 REMAKE: Swiss International Red & White (Josef Müller-Brockmann Grid Poster)
    if style_id == "data_journalism":
        return f"""
        <div style="width:100%;height:100%;background:#FFFFFF;color:#111111;font-family:{tk['font']};display:grid;grid-template-columns:1.18fr 0.82fr;box-sizing:border-box;overflow:hidden;">
          <div style="padding:52px 62px 36px;display:flex;flex-direction:column;justify-content:space-between;border-right:3px solid #111111;">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #111111;padding-bottom:14px;">
              <span style="font-size:12px;font-weight:900;letter-spacing:.18em;text-transform:uppercase;">SWISS GRID // W5</span>
              <span style="font-size:12px;font-weight:700;color:#555555;letter-spacing:.1em;">{eyebrow or en_tag}</span>
            </div>

            <div>
              <div style="font-size:14px;font-weight:900;color:#E11D2E;letter-spacing:.22em;text-transform:uppercase;margin-bottom:14px;">{name_zh} · TYPOGRAPHIC EDITION</div>
              <h1 style="font-size:62px;font-weight:900;color:#111111;line-height:1.06;letter-spacing:-.04em;margin:0 0 24px;font-family:{tk['head_font']};">{title}</h1>
              {f'<div style="font-size:20px;color:#333333;line-height:1.58;font-weight:500;max-width:92%;">{subtitle}</div>' if subtitle else ''}
            </div>

            <div style="display:grid;grid-template-columns:repeat(3,1fr);border-top:3px solid #111111;padding-top:16px;gap:18px;">
              <div><div style="font-size:11px;font-weight:900;color:#E11D2E;">01 / PART I</div><div style="font-size:13.5px;font-weight:700;margin-top:4px;line-height:1.35;">{ch0}</div></div>
              <div style="border-left:1.5px solid #111111;padding-left:14px;"><div style="font-size:11px;font-weight:900;color:#E11D2E;">02 / PART II</div><div style="font-size:13.5px;font-weight:700;margin-top:4px;line-height:1.35;">{ch1}</div></div>
              <div style="border-left:1.5px solid #111111;padding-left:14px;"><div style="font-size:11px;font-weight:900;color:#E11D2E;">03 / PART III</div><div style="font-size:13.5px;font-weight:700;margin-top:4px;line-height:1.35;">{ch2}</div></div>
            </div>
          </div>

          <div style="background:#E11D2E;color:#FFFFFF;padding:52px 52px 36px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(255,255,255,0.45);padding-bottom:14px;">
              <span style="font-size:12px;font-weight:900;letter-spacing:.18em;">{kpi_title}</span>
              <span style="font-size:12px;font-weight:800;">01 / {total:02d}</span>
            </div>

            <div>
              <div style="font-size:94px;font-weight:900;line-height:0.92;letter-spacing:-.05em;margin-bottom:20px;">{v0}</div>
              <div style="font-size:16px;font-weight:700;border-top:2px solid #FFFFFF;padding-top:14px;line-height:1.5;">
                {l0} · {summary_line}
              </div>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px;">
                <div style="background:#111111;color:#FFFFFF;padding:18px;">
                  <div style="font-size:28px;font-weight:900;">{v1}</div>
                  <div style="font-size:11px;opacity:0.82;margin-top:4px;">{l1}</div>
                </div>
                <div style="background:#FFFFFF;color:#111111;padding:18px;">
                  <div style="font-size:28px;font-weight:900;">{v2}</div>
                  <div style="font-size:11px;color:#555555;margin-top:4px;">{l2}</div>
                </div>
              </div>
            </div>

            <div style="font-size:12px;font-weight:700;opacity:0.88;">{footer_text}</div>
          </div>
        </div>
        """

    # W6 REMAKE: Industrial Brushed Metal & Braun Signal Orange (Teenage Engineering Hardware Aesthetic)
    if style_id == "brutalist_impact":
        brushed = "background:repeating-linear-gradient(90deg,rgba(255,255,255,0.06) 0px,rgba(255,255,255,0.06) 1px,transparent 1px,transparent 3px),linear-gradient(160deg,#E5E8EC 0%,#CFD4DC 100%);"
        return f"""
        <div style="width:100%;height:100%;{brushed}color:#1C1F24;font-family:{tk['font']};padding:34px 48px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;position:relative;">
          <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid #9FA8B5;padding-bottom:14px;">
            <div style="display:flex;align-items:center;gap:14px;">
              <span style="width:12px;height:12px;border-radius:50%;background:#FF4F00;box-shadow:0 0 10px rgba(255,79,0,0.65);"></span>
              <span style="font-size:12px;font-weight:800;letter-spacing:.2em;color:#1C1F24;">MODEL W6 // {name_zh}</span>
            </div>
            <div style="display:flex;gap:18px;font-size:11.5px;font-weight:700;color:#4A525D;font-family:monospace;">
              <span>SPEC: {eyebrow or en_tag}</span>
              <span style="color:#FF4F00;">UNIT 01/{total:02d}</span>
            </div>
          </div>

          <div style="display:grid;grid-template-columns:1.25fr 0.75fr;gap:28px;flex:1;margin:24px 0;min-height:0;">
            <div style="background:#EDF0F3;border:1.5px solid #AEB6C2;border-radius:6px;padding:44px 48px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:inset 0 1px 0 #FFFFFF, 0 8px 24px rgba(28,31,36,0.08);">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="padding:4px 12px;background:#24282E;color:#EDF0F3;font-size:11px;font-weight:800;letter-spacing:.16em;">{en_tag}</span>
                <div style="display:flex;gap:6px;">
                  <span style="width:22px;height:6px;background:#24282E;border-radius:3px;"></span>
                  <span style="width:22px;height:6px;background:#FF4F00;border-radius:3px;"></span>
                  <span style="width:22px;height:6px;background:#AEB6C2;border-radius:3px;"></span>
                </div>
              </div>
              <div>
                <h1 style="font-size:60px;font-weight:800;color:#1C1F24;line-height:1.08;letter-spacing:-.03em;margin:0 0 20px;font-family:{tk['head_font']};">{title}</h1>
                {f'<div style="font-size:19px;color:#4A525D;line-height:1.62;border-left:4px solid #FF4F00;padding-left:16px;">{subtitle}</div>' if subtitle else ''}
              </div>
              <div style="display:flex;justify-content:space-between;font-size:11.5px;color:#555E6B;font-family:monospace;border-top:1px solid #C6CDD6;padding-top:12px;">
                <span>PRECISION ENGINEERED DECK</span><span>REV 2.6 · {total:02d} MODULES</span>
              </div>
            </div>

            <div style="background:#24282E;color:#EDF0F3;border:1.5px solid #15181C;border-radius:6px;padding:34px 32px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 12px 30px rgba(0,0,0,0.22);">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="font-size:11px;font-family:monospace;letter-spacing:.18em;color:#9CA3AF;">DIAL // {kpi_title}</span>
                <span style="padding:3px 10px;background:#FF4F00;color:#FFFFFF;font-size:10.5px;font-weight:800;border-radius:2px;">SIGNAL ON</span>
              </div>

              <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:12px 0;">
                <div style="width:186px;height:186px;border-radius:50%;border:3px solid #4A525D;background:radial-gradient(circle,#343A42 0%,#1E2126 70%);display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;box-shadow:inset 0 4px 14px rgba(0,0,0,0.5);text-align:center;padding:12px;">
                  <div style="position:absolute;top:12px;width:4px;height:18px;background:#FF4F00;border-radius:2px;"></div>
                  <div style="font-size:38px;font-weight:900;color:#FFFFFF;line-height:1;">{v0}</div>
                  <div style="font-size:10.5px;font-family:monospace;color:#FF4F00;margin-top:8px;">{l0}</div>
                </div>
              </div>

              <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;border-top:1px solid #3A404A;padding-top:16px;font-family:monospace;">
                <div><div style="font-size:10.5px;color:#9CA3AF;">{l1}</div><div style="font-size:20px;font-weight:800;color:#FF4F00;margin-top:2px;">{v1}</div></div>
                <div><div style="font-size:10.5px;color:#9CA3AF;">{l2}</div><div style="font-size:20px;font-weight:800;color:#FFFFFF;margin-top:2px;">{v2}</div></div>
              </div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:11.5px;font-family:monospace;color:#4A525D;border-top:1.5px solid #9FA8B5;padding-top:10px;">
            <span>{footer_text}</span><span>BRAUN // INDUSTRIAL SYSTEM · 01 / {total:02d}</span>
          </div>
        </div>
        """

    # W7: Editorial Split (with architecture.jpg)
    if style_id == "editorial_split":
        return f"""{asset_css}
        <div style="width:100%;height:100%;background:#0D0E11;color:#FFFFFF;font-family:{tk['font']};display:flex;position:relative;overflow:hidden;box-sizing:border-box;">
          <div class="ppt-asset-w7" style="position:absolute;right:0;top:0;width:54%;height:100%;filter:contrast(1.18) brightness(0.75);"></div>
          <div style="position:absolute;right:40px;top:40px;background:rgba(13,14,17,0.88);border:1px solid rgba(255,255,255,0.2);border-left:4px solid #D9FF00;padding:18px 24px;z-index:3;backdrop-filter:blur(12px);">
            <div style="font-size:11px;font-weight:800;color:#D9FF00;letter-spacing:.18em;">{kpi_title}</div>
            <div style="font-size:28px;font-weight:900;color:#FFFFFF;margin-top:4px;">{v0}</div>
            <div style="font-size:12px;color:#9CA3AF;margin-top:2px;">{l0}</div>
          </div>
          <div style="position:absolute;right:40px;bottom:36px;display:flex;gap:14px;z-index:3;">
            <div style="background:rgba(13,14,17,0.9);border:1px solid rgba(255,255,255,0.18);padding:14px 20px;">
              <div style="font-size:24px;font-weight:900;color:#D9FF00;">{v1}</div>
              <div style="font-size:11px;color:#D1D5DB;">{l1}</div>
            </div>
            <div style="background:#FF3B1D;color:#FFFFFF;padding:14px 20px;">
              <div style="font-size:24px;font-weight:900;">{v2}</div>
              <div style="font-size:11px;color:#FFE4E1;">{l2}</div>
            </div>
          </div>

          <div style="width:58%;height:100%;background:#D9FF00;color:#0D0E11;clip-path:polygon(0 0,100% 0,83% 100%,0 100%);padding:52px 130px 36px 64px;display:flex;flex-direction:column;justify-content:space-between;position:relative;z-index:2;box-sizing:border-box;">
            <div style="display:flex;align-items:center;gap:12px;">
              <span style="background:#0D0E11;color:#D9FF00;font-size:12px;font-weight:900;padding:5px 12px;letter-spacing:.15em;">W7 // {name_zh}</span>
              <span style="font-size:12px;font-weight:900;letter-spacing:.18em;text-transform:uppercase;">{eyebrow or en_tag}</span>
            </div>
            <div>
              <div style="font-size:92px;font-weight:900;color:rgba(13,14,17,0.08);line-height:0.85;margin-bottom:-10px;letter-spacing:-.04em;">01</div>
              <h1 style="font-size:56px;font-weight:900;color:#0D0E11;line-height:1.08;letter-spacing:-.03em;margin:0 0 20px;">{title}</h1>
              {f'<div style="font-size:19px;font-weight:700;color:#1F2937;line-height:1.55;margin-bottom:26px;border-left:5px solid #0D0E11;padding-left:16px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:inline-flex;align-items:center;gap:10px;background:#0D0E11;color:#FFFFFF;padding:10px 22px;font-size:13px;font-weight:800;letter-spacing:.1em;">
                <span style="width:8px;height:8px;background:#FF3B1D;"></span>
                <span>{en_tag}</span>
              </div>
            </div>
            <div style="font-size:12px;font-weight:800;color:#1F2937;">{footer_text}</div>
          </div>
        </div>
        """

    # W8 REMAKE: Bioluminescent Deep Ocean Teal & Frosted Aqua Spatial Glass
    if style_id == "visionos_glass":
        return f"""{asset_css}
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 18% 12%, #0D5560 0%, #052831 50%, #02141A 100%);color:#ECFEFF;font-family:{tk['font']};padding:36px 52px;display:flex;gap:22px;align-items:center;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;width:540px;height:540px;border-radius:50%;background:radial-gradient(circle,rgba(0,229,195,0.28),transparent 68%);top:-150px;left:-90px;filter:blur(36px);pointer-events:none;"></div>
          <div style="position:absolute;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(56,189,248,0.22),transparent 68%);bottom:-150px;right:-80px;filter:blur(42px);pointer-events:none;"></div>

          <div style="width:62px;height:78%;background:rgba(0,229,195,0.08);backdrop-filter:blur(28px);border:1px solid rgba(0,229,195,0.28);border-radius:32px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:24px 0;position:relative;z-index:2;box-shadow:0 20px 50px rgba(0,0,0,0.45);flex-shrink:0;">
            <div style="width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,#00E5C3,#38BDF8);color:#02141A;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:13px;">01</div>
            <div style="display:flex;flex-direction:column;gap:18px;align-items:center;">
              <span style="width:10px;height:10px;border-radius:50%;background:#00E5C3;box-shadow:0 0 12px #00E5C3;"></span>
              <span style="width:8px;height:8px;border-radius:50%;background:rgba(236,254,255,0.32);"></span>
              <span style="width:8px;height:8px;border-radius:50%;background:rgba(236,254,255,0.32);"></span>
              <span style="width:8px;height:8px;border-radius:50%;background:rgba(236,254,255,0.32);"></span>
            </div>
            <div style="font-size:10px;color:#8CE0D9;writing-mode:vertical-rl;letter-spacing:.22em;">ABYSSAL</div>
          </div>

          <div style="flex:1;height:100%;background:linear-gradient(145deg,rgba(0,229,195,0.11) 0%,rgba(255,255,255,0.03) 100%);backdrop-filter:blur(32px);border:1px solid rgba(140,224,217,0.28);border-radius:32px;padding:44px 56px 28px;display:flex;flex-direction:column;justify-content:space-between;position:relative;z-index:2;box-shadow:0 30px 80px rgba(0,0,0,0.52);">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <div style="display:inline-flex;align-items:center;gap:10px;padding:6px 16px;border-radius:20px;background:rgba(0,229,195,0.16);border:1px solid rgba(0,229,195,0.44);">
                <span style="width:8px;height:8px;border-radius:50%;background:#00E5C3;box-shadow:0 0 8px #00E5C3;"></span>
                <span style="font-size:12px;font-weight:700;letter-spacing:.18em;color:#CCFBF1;text-transform:uppercase;">{eyebrow or en_tag}</span>
              </div>
              <span style="padding:6px 16px;border-radius:20px;background:rgba(255,255,255,0.07);border:1px solid rgba(140,224,217,0.24);font-size:12px;color:#A5F3FC;">01 / {total:02d}</span>
            </div>

            <div style="display:grid;grid-template-columns:1.35fr 0.95fr;gap:36px;align-items:center;">
              <div>
                <h1 style="font-size:58px;font-weight:800;letter-spacing:-.03em;line-height:1.12;margin:0 0 20px;background:linear-gradient(135deg,#FFFFFF 30%,#00E5C3 78%,#38BDF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{title}</h1>
                {f'<div style="font-size:19px;color:#CCFBF1;opacity:0.88;line-height:1.6;margin-bottom:24px;">{subtitle}</div>' if subtitle else ''}
                <div style="display:flex;gap:12px;">
                  <span style="padding:8px 18px;border-radius:20px;background:#00E5C3;color:#02141A;font-size:13px;font-weight:800;">{name_zh}</span>
                  <span style="padding:8px 18px;border-radius:20px;background:rgba(0,229,195,0.15);border:1px solid rgba(0,229,195,0.38);font-size:13px;font-weight:600;color:#99F6E4;">{total:02d} SLIDES</span>
                </div>
              </div>

              <div style="background:rgba(2,20,26,0.52);border:1px solid rgba(0,229,195,0.26);border-radius:24px;padding:24px;display:flex;flex-direction:column;gap:14px;">
                <div style="font-size:11px;font-weight:700;letter-spacing:.16em;color:#00E5C3;text-transform:uppercase;">{kpi_title}</div>
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
                  <div style="background:rgba(0,229,195,0.08);border:1px solid rgba(0,229,195,0.22);border-radius:16px;padding:16px;">
                    <div style="font-size:26px;font-weight:800;color:#00E5C3;">{v0}</div>
                    <div style="font-size:11px;color:#CCFBF1;margin-top:4px;">{l0}</div>
                  </div>
                  <div style="background:rgba(56,189,248,0.08);border:1px solid rgba(56,189,248,0.22);border-radius:16px;padding:16px;">
                    <div style="font-size:26px;font-weight:800;color:#38BDF8;">{v1}</div>
                    <div style="font-size:11px;color:#CCFBF1;margin-top:4px;">{l1}</div>
                  </div>
                </div>
                <div style="background:rgba(255,255,255,0.05);border-radius:14px;padding:12px 16px;display:flex;justify-content:space-between;align-items:center;">
                  <span style="font-size:12px;color:#CCFBF1;">{l2}</span>
                  <span style="font-size:14px;font-weight:800;color:#00E5C3;">{v2} ●</span>
                </div>
              </div>
            </div>

            <div style="display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#8CE0D9;border-top:1px solid rgba(140,224,217,0.18);padding-top:14px;">
              <span>{footer_text}</span>
              <div style="width:120px;height:5px;border-radius:3px;background:rgba(0,229,195,0.45);"></div>
              <span>AQUA GLASS // W8</span>
            </div>
          </div>
        </div>
        """

    # C1: Feishu / ByteDance Flagship Workplace
    if style_id == "feishu_workplace":
        return f"""
        <div style="width:100%;height:100%;background:#F4F6FA;color:#1F2329;font-family:{tk['font']};padding:48px 72px 32px;display:flex;flex-direction:column;justify-content:space-between;position:relative;box-sizing:border-box;">
          <div style="position:absolute;top:0;left:0;right:0;height:6px;background:linear-gradient(90deg,#3370FF 0%,#14C9C9 100%);"></div>
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div style="display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:6px;background:#E8F3FF;color:#3370FF;font-size:13px;font-weight:700;">
              <span>✦</span><span>{eyebrow or f'{en_tag} · {name_zh}'}</span>
            </div>
            <span style="padding:5px 12px;border-radius:6px;background:#E8FFEA;color:#00B42A;font-size:12px;font-weight:700;">● 状态：核心数据已对齐</span>
          </div>

          <div style="display:grid;grid-template-columns:1.2fr 0.95fr;gap:36px;align-items:center;">
            <div>
              <h1 style="font-size:56px;font-weight:800;color:#1F2329;line-height:1.15;margin:0 0 18px;">{title}</h1>
              {f'<div style="font-size:19px;color:#646A73;line-height:1.6;margin-bottom:28px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;">
                <div style="background:#FFFFFF;border:1px solid #DEE0E3;border-radius:10px;padding:16px 18px;box-shadow:0 4px 12px rgba(31,35,41,0.04);">
                  <div style="font-size:12px;color:#646A73;">{l0}</div>
                  <div style="font-size:28px;font-weight:800;color:#3370FF;margin-top:4px;">{v0}</div>
                </div>
                <div style="background:#FFFFFF;border:1px solid #DEE0E3;border-radius:10px;padding:16px 18px;box-shadow:0 4px 12px rgba(31,35,41,0.04);">
                  <div style="font-size:12px;color:#646A73;">{l1}</div>
                  <div style="font-size:28px;font-weight:800;color:#1F2329;margin-top:4px;">{v1}</div>
                </div>
                <div style="background:#FFFFFF;border:1px solid #DEE0E3;border-radius:10px;padding:16px 18px;box-shadow:0 4px 12px rgba(31,35,41,0.04);">
                  <div style="font-size:12px;color:#646A73;">{l2}</div>
                  <div style="font-size:28px;font-weight:800;color:#00B42A;margin-top:4px;">{v2}</div>
                </div>
              </div>
            </div>

            <div style="background:#FFFFFF;border:1px solid #DEE0E3;border-radius:14px;padding:26px;box-shadow:0 12px 32px rgba(31,35,41,0.07);">
              <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid #F2F3F5;margin-bottom:18px;">
                <span style="font-size:15px;font-weight:700;color:#1F2329;">📋 {name_zh} · 核心议程与关键结果</span>
                <span style="font-size:12px;color:#3370FF;font-weight:700;">共 {total} 页简报</span>
              </div>
              <div style="background:#F7F9FC;border-radius:10px;padding:14px 16px;margin-bottom:12px;">
                <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:700;color:#1F2329;margin-bottom:8px;">
                  <span>01 · {ch0}</span><span style="color:#00B42A;">已对齐</span>
                </div>
                <div style="height:7px;background:#E5E6EB;border-radius:4px;overflow:hidden;"><div style="width:100%;height:100%;background:#3370FF;"></div></div>
              </div>
              <div style="background:#F7F9FC;border-radius:10px;padding:14px 16px;margin-bottom:12px;">
                <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:700;color:#1F2329;margin-bottom:8px;">
                  <span>02 · {ch1}</span><span style="color:#3370FF;">核心拆解</span>
                </div>
                <div style="height:7px;background:#E5E6EB;border-radius:4px;overflow:hidden;"><div style="width:94%;height:100%;background:#14C9C9;"></div></div>
              </div>
              <div style="background:#F7F9FC;border-radius:10px;padding:14px 16px;">
                <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:700;color:#1F2329;margin-bottom:8px;">
                  <span>03 · {ch2}</span><span style="color:#00B42A;">已就绪</span>
                </div>
                <div style="height:7px;background:#E5E6EB;border-radius:4px;overflow:hidden;"><div style="width:88%;height:100%;background:#00B42A;"></div></div>
              </div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;color:#8F959E;border-top:1px solid #DEE0E3;padding-top:12px;">
            <span>{footer_text}</span><span>01 / {total:02d}</span>
          </div>
        </div>
        """

    # C2: Alibaba Commercial Orange War-Room
    if style_id == "alibaba_commercial":
        return f"""
        <div style="width:100%;height:100%;background:#FAF8F5;color:#18181B;font-family:{tk['font']};display:flex;flex-direction:column;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="height:56%;background:linear-gradient(135deg,#FF5000 0%,#FF7A00 65%,#FF9900 100%);padding:48px 76px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;color:#FFFFFF;">
            <div style="position:absolute;right:-60px;top:-90px;width:440px;height:440px;border-radius:50%;background:rgba(255,255,255,0.1);"></div>
            <div style="position:absolute;right:120px;bottom:-140px;width:340px;height:340px;border-radius:50%;background:rgba(255,255,255,0.08);"></div>
            <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;">
              <span style="padding:6px 16px;border-radius:20px;background:rgba(255,255,255,0.22);font-size:13px;font-weight:800;letter-spacing:.1em;">🔥 {eyebrow or f'{en_tag} · {name_zh}'}</span>
              <span style="font-size:13px;font-weight:700;background:rgba(0,0,0,0.2);padding:5px 14px;border-radius:20px;">{kpi_title_zh} · 共 {total:02d} 页</span>
            </div>
            <div style="position:relative;z-index:2;max-width:960px;">
              <h1 style="font-size:62px;font-weight:900;color:#FFFFFF;line-height:1.12;margin:0 0 16px;">{title}</h1>
              {f'<div style="font-size:21px;color:rgba(255,255,255,0.94);font-weight:500;">{subtitle}</div>' if subtitle else ''}
            </div>
          </div>

          <div style="flex:1;padding:30px 76px 28px;display:flex;flex-direction:column;justify-content:space-between;background:#FAF8F5;">
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;">
              <div style="background:#FFFFFF;border:1px solid #F3DCD0;border-left:6px solid #FF5000;border-radius:12px;padding:22px 24px;box-shadow:0 8px 24px rgba(255,80,0,0.06);">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <span style="font-size:13px;font-weight:700;color:#68635E;">{l0}</span>
                  <span style="padding:2px 8px;border-radius:4px;background:#FFF0E6;color:#FF5000;font-size:11px;font-weight:800;">核心结果</span>
                </div>
                <div style="font-size:38px;font-weight:900;color:#FF5000;margin:8px 0 4px;">{v0}</div>
                <div style="font-size:13px;color:#68635E;">{d0}</div>
              </div>
              <div style="background:#FFFFFF;border:1px solid #F3DCD0;border-left:6px solid #FF7A00;border-radius:12px;padding:22px 24px;box-shadow:0 8px 24px rgba(255,80,0,0.06);">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <span style="font-size:13px;font-weight:700;color:#68635E;">{l1}</span>
                  <span style="padding:2px 8px;border-radius:4px;background:#FFF0E6;color:#FF5000;font-size:11px;font-weight:800;">突破达成</span>
                </div>
                <div style="font-size:38px;font-weight:900;color:#18181B;margin:8px 0 4px;">{v1}</div>
                <div style="font-size:13px;color:#68635E;">{d1}</div>
              </div>
              <div style="background:#FFFFFF;border:1px solid #F3DCD0;border-left:6px solid #F59E0B;border-radius:12px;padding:22px 24px;box-shadow:0 8px 24px rgba(255,80,0,0.06);">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <span style="font-size:13px;font-weight:700;color:#68635E;">{l2}</span>
                  <span style="padding:2px 8px;border-radius:4px;background:#FEF3C7;color:#D97706;font-size:11px;font-weight:800;">持续验证</span>
                </div>
                <div style="font-size:38px;font-weight:900;color:#18181B;margin:8px 0 4px;">{v2}</div>
                <div style="font-size:13px;color:#68635E;">{d2}</div>
              </div>
            </div>

            <div style="display:flex;justify-content:space-between;font-size:12px;color:#78716C;border-top:1px solid #E7E0D8;padding-top:12px;">
              <span>{footer_text}</span><span>01 / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # C3: Government / SOE Red-Gold Formal
    if style_id == "government_formal":
        return f"""
        <div style="width:100%;height:100%;background:#FCFBF7;color:#1C1917;font-family:{tk['head_font']};padding:48px 80px 32px;display:flex;flex-direction:column;justify-content:space-between;position:relative;box-sizing:border-box;">
          <div style="position:absolute;top:0;left:0;right:0;height:10px;background:linear-gradient(90deg,#9E1414,#B81B1B 50%,#C59B27 100%);"></div>
          <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #B81B1B;padding-bottom:14px;font-family:{tk['font']};">
            <div style="display:flex;align-items:center;gap:12px;">
              <span style="width:30px;height:30px;border-radius:50%;background:#B81B1B;color:#FFD700;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:700;box-shadow:0 2px 8px rgba(184,27,27,0.3);">★</span>
              <span style="font-size:15px;font-weight:800;color:#B81B1B;letter-spacing:.14em;">{eyebrow or f'重点专项{name_zh}材料'}</span>
            </div>
            <span style="font-size:13px;color:#68625D;font-weight:600;">汇编共 {total:02d} 页</span>
          </div>

          <div style="text-align:center;padding:12px 4%;">
            <div style="display:inline-block;padding:5px 18px;background:#FDF2F2;border:1px solid #F2C4C4;color:#B81B1B;font-size:13px;font-weight:700;letter-spacing:.2em;margin-bottom:22px;font-family:{tk['font']};">高标准统筹 · 高质量推进</div>
            <h1 style="font-size:58px;font-weight:700;color:#1C1917;line-height:1.22;margin:0 0 22px;">{title}</h1>
            <div style="display:flex;align-items:center;justify-content:center;gap:14px;margin-bottom:22px;">
              <span style="width:120px;height:2px;background:#B81B1B;"></span>
              <span style="color:#C59B27;font-size:16px;">◆</span>
              <span style="width:120px;height:2px;background:#B81B1B;"></span>
            </div>
            {f'<div style="font-size:20px;color:#57534E;line-height:1.65;max-width:860px;margin:0 auto;font-family:{tk["font"]};">{subtitle}</div>' if subtitle else ''}
          </div>

          <div style="font-family:{tk['font']};">
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-bottom:22px;">
              <div style="background:#FFFFFF;border:1px solid #E6DEC8;border-top:4px solid #B81B1B;padding:18px 22px;box-shadow:0 4px 12px rgba(0,0,0,0.03);">
                <div style="font-size:14.5px;font-weight:800;color:#B81B1B;margin-bottom:6px;">一、{ch0}</div>
                <div style="font-size:13px;color:#57534E;line-height:1.55;">{l0}：{v0}（{d0}）</div>
              </div>
              <div style="background:#FFFFFF;border:1px solid #E6DEC8;border-top:4px solid #C59B27;padding:18px 22px;box-shadow:0 4px 12px rgba(0,0,0,0.03);">
                <div style="font-size:14.5px;font-weight:800;color:#1C1917;margin-bottom:6px;">二、{ch1}</div>
                <div style="font-size:13px;color:#57534E;line-height:1.55;">{l1}：{v1}（{d1}）</div>
              </div>
              <div style="background:#FFFFFF;border:1px solid #E6DEC8;border-top:4px solid #B81B1B;padding:18px 22px;box-shadow:0 4px 12px rgba(0,0,0,0.03);">
                <div style="font-size:14.5px;font-weight:800;color:#B81B1B;margin-bottom:6px;">三、{ch2}</div>
                <div style="font-size:13px;color:#57534E;line-height:1.55;">{l2}：{v2}（{d2}）</div>
              </div>
            </div>
            <div style="display:flex;justify-content:space-between;font-size:12px;color:#78716C;border-top:1px solid #D6D1C7;padding-top:10px;">
              <span>{footer_text}</span><span>第 01 页 / 共 {total:02d} 页</span>
            </div>
          </div>
        </div>
        """

    # C4 REMAKE: Warm Architectural Stone & Charcoal MECE Consulting
    if style_id == "mckinsey_mece":
        return f"""
        <div style="width:100%;height:100%;background:#EFECE6;color:#202328;font-family:{tk['font']};padding:40px 74px 28px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;">
          <div>
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2.5px solid #202328;padding-bottom:10px;margin-bottom:18px;">
              <span style="font-size:12px;font-weight:800;color:#202328;letter-spacing:.16em;text-transform:uppercase;">{eyebrow or en_tag}</span>
              <span style="font-size:12px;color:#5F6368;font-weight:700;">MECE EXECUTIVE BRIEFING · {total:02d} EXHIBITS</span>
            </div>
            <div style="background:#202328;color:#EFECE6;padding:24px 30px;margin-bottom:22px;border-left:6px solid #9B2C2C;">
              <div style="font-size:11px;font-weight:800;color:#E89B9B;letter-spacing:.16em;text-transform:uppercase;margin-bottom:6px;">ACTION TITLE // {name_zh}核心结论先行</div>
              <h1 style="font-size:44px;font-weight:800;color:#FFFFFF;line-height:1.18;margin:0 0 10px;">{title}</h1>
              {f'<div style="font-size:17.5px;color:#D4D0C8;line-height:1.55;">{subtitle}</div>' if subtitle else ''}
            </div>
          </div>

          <div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;min-height:0;margin-bottom:18px;">
            <div style="background:#FFFFFF;border:1px solid #D8D3C9;border-top:5px solid #202328;padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
              <div>
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
                  <span style="font-size:12px;font-weight:800;color:#202328;letter-spacing:.08em;">PILLAR 01 / {l0}</span>
                  <span style="font-size:11px;font-weight:700;padding:2px 8px;background:#EFECE6;color:#202328;">{d0}</span>
                </div>
                <div style="font-size:36px;font-weight:800;color:#202328;margin-bottom:12px;">{v0}</div>
                <div style="font-size:14px;color:#4B5056;line-height:1.65;">▪ {ch0}<br>▪ {_esc(k0['subtext'] or '立足核心事实完成现状拆解')}</div>
              </div>
              <div style="border-top:1px solid #E5E0D6;padding-top:10px;font-size:12px;color:#5F6368;font-weight:600;">对应章节：Exhibit 02 – 03</div>
            </div>

            <div style="background:#FFFFFF;border:1px solid #D8D3C9;border-top:5px solid #9B2C2C;padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
              <div>
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
                  <span style="font-size:12px;font-weight:800;color:#9B2C2C;letter-spacing:.08em;">PILLAR 02 / {l1}</span>
                  <span style="font-size:11px;font-weight:700;padding:2px 8px;background:#FAF0F0;color:#9B2C2C;">{d1}</span>
                </div>
                <div style="font-size:36px;font-weight:800;color:#9B2C2C;margin-bottom:12px;">{v1}</div>
                <div style="font-size:14px;color:#4B5056;line-height:1.65;">▪ {ch1}<br>▪ {_esc(k1['subtext'] or '跨维度横向实证与方案对比')}</div>
              </div>
              <div style="border-top:1px solid #E5E0D6;padding-top:10px;font-size:12px;color:#5F6368;font-weight:600;">对应章节：Exhibit 04 – 05</div>
            </div>

            <div style="background:#FFFFFF;border:1px solid #D8D3C9;border-top:5px solid #4A6670;padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
              <div>
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
                  <span style="font-size:12px;font-weight:800;color:#4A6670;letter-spacing:.08em;">PILLAR 03 / {l2}</span>
                  <span style="font-size:11px;font-weight:700;padding:2px 8px;background:#EBF1F3;color:#4A6670;">{d2}</span>
                </div>
                <div style="font-size:36px;font-weight:800;color:#4A6670;margin-bottom:12px;">{v2}</div>
                <div style="font-size:14px;color:#4B5056;line-height:1.65;">▪ {ch2}<br>▪ {_esc(k2['subtext'] or '锁定阶段路线图与执行治理闭环')}</div>
              </div>
              <div style="border-top:1px solid #E5E0D6;padding-top:10px;font-size:12px;color:#5F6368;font-weight:600;">对应章节：Exhibit 06 – 08</div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;color:#5F6368;border-top:1.5px solid #202328;padding-top:10px;">
            <span>{footer_text}</span><span style="color:#9B2C2C;font-weight:800;">EXHIBIT 01 / {total:02d}</span>
          </div>
        </div>
        """

    # C5 REMAKE: Cream Matcha & Hinoki Minimalist (Kinfolk Organic Japanese Aesthetic)
    if style_id == "clean_tech_lab":
        return f"""
        <div style="width:100%;height:100%;background:#F7F5EE;color:#243328;font-family:{tk['font']};padding:34px 44px;box-sizing:border-box;display:flex;gap:32px;position:relative;overflow:hidden;">
          <div style="flex:1.15;display:flex;flex-direction:column;justify-content:space-between;padding:24px 16px 12px 26px;">
            <div style="display:flex;align-items:center;gap:12px;">
              <span style="width:12px;height:12px;border-radius:50%;background:#4E7358;"></span>
              <span style="font-size:12px;font-weight:700;letter-spacing:.22em;color:#5E7062;text-transform:uppercase;">{eyebrow or en_tag}</span>
            </div>

            <div>
              <div style="display:inline-block;padding:5px 14px;border-radius:20px;background:#E7F0E7;color:#395A42;font-size:12px;font-weight:700;letter-spacing:.08em;margin-bottom:20px;">{name_zh} · 抹茶清新版</div>
              <h1 style="font-size:60px;font-weight:500;color:#243328;font-family:{tk['head_font']};line-height:1.15;margin:0 0 22px;">{title}</h1>
              {f'<div style="font-size:19px;color:#5E7062;line-height:1.78;max-width:92%;margin-bottom:28px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:flex;gap:14px;align-items:center;">
                <span style="padding:8px 20px;border-radius:24px;background:#4E7358;color:#F7F5EE;font-size:13px;font-weight:700;">共 {total} 页完整呈现</span>
                <span style="font-size:13px;color:#C98E32;font-weight:700;">◆ {kpi_title_zh}</span>
              </div>
            </div>

            <div style="display:flex;justify-content:space-between;font-size:12px;color:#5E7062;border-top:1px solid #D8E4D8;padding-top:12px;">
              <span>{footer_text}</span><span style="color:#4E7358;font-weight:700;">01 / {total:02d}</span>
            </div>
          </div>

          <div style="flex:0.85;background:linear-gradient(165deg,#4E7358 0%,#35523D 100%);border-radius:26px;padding:42px 38px;color:#F7F5EE;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-shadow:0 20px 44px rgba(36,51,40,0.14);">
            <div style="position:absolute;right:-60px;top:-60px;width:240px;height:240px;border-radius:50%;background:rgba(247,245,238,0.08);pointer-events:none;"></div>
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <span style="font-size:11.5px;letter-spacing:.2em;color:#D8E4D8;font-weight:700;">{kpi_title}</span>
              <span style="width:36px;height:36px;border-radius:50%;background:#C98E32;display:flex;align-items:center;justify-content:center;font-family:{tk['head_font']};font-size:15px;font-weight:700;color:#FFF;">{name_zh[:1]}</span>
            </div>

            <div style="background:rgba(247,245,238,0.12);border:1px solid rgba(247,245,238,0.22);border-radius:18px;padding:26px;">
              <div style="font-size:11.5px;color:#E9C88B;letter-spacing:.16em;font-weight:700;margin-bottom:8px;">{l0}</div>
              <div style="font-size:50px;font-family:{tk['head_font']};font-weight:600;color:#FFFFFF;line-height:1.05;">{v0}</div>
              <div style="font-size:14px;color:rgba(247,245,238,0.85);margin-top:8px;">{d0}</div>
            </div>

            <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
              <div style="background:rgba(255,255,255,0.10);border-radius:14px;padding:16px 18px;">
                <div style="font-size:24px;font-weight:700;color:#FFFFFF;">{v1}</div>
                <div style="font-size:11.5px;color:#D8E4D8;margin-top:4px;">{l1}</div>
              </div>
              <div style="background:rgba(255,255,255,0.10);border-radius:14px;padding:16px 18px;">
                <div style="font-size:24px;font-weight:700;color:#E9C88B;">{v2}</div>
                <div style="font-size:11.5px;color:#D8E4D8;margin-top:4px;">{l2}</div>
              </div>
            </div>
          </div>
        </div>
        """

    # C6: WeChat / Consumer Social Green
    if style_id == "social_green":
        return f"""
        <div style="width:100%;height:100%;background:linear-gradient(155deg,#E8FBF0 0%,#F7FEFA 50%,#FFFFFF 100%);color:#111827;font-family:{tk['font']};padding:48px 76px 32px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;right:-80px;top:-80px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,rgba(7,193,96,0.16),transparent 70%);pointer-events:none;"></div>
          <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;">
            <div style="display:flex;align-items:center;gap:12px;">
              <span style="width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,#07C160,#059669);color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:800;box-shadow:0 6px 16px rgba(7,193,96,0.28);">⚡</span>
              <span style="padding:6px 16px;border-radius:20px;background:#FFFFFF;border:1px solid #A7F3D0;color:#059669;font-size:13px;font-weight:700;">{eyebrow or en_tag}</span>
            </div>
            <span style="padding:6px 16px;border-radius:20px;background:#E6F9EE;color:#07C160;font-size:12px;font-weight:700;">● {name_zh} · 全页定制版</span>
          </div>

          <div style="display:grid;grid-template-columns:1.2fr 0.95fr;gap:38px;align-items:center;position:relative;z-index:2;">
            <div>
              <h1 style="font-size:56px;font-weight:800;color:#064E3B;line-height:1.14;margin:0 0 18px;">{title}</h1>
              {f'<div style="font-size:19px;color:#374151;line-height:1.65;margin-bottom:26px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:flex;gap:12px;flex-wrap:wrap;">
                <span style="padding:8px 18px;border-radius:20px;background:#07C160;color:#FFFFFF;font-size:14px;font-weight:700;box-shadow:0 6px 16px rgba(7,193,96,0.25);">✓ {name_zh}</span>
                <span style="padding:8px 18px;border-radius:20px;background:#FFFFFF;border:1px solid #A7F3D0;color:#065F46;font-size:14px;font-weight:700;">{v0} · {l0}</span>
                <span style="padding:8px 18px;border-radius:20px;background:#FFFFFF;border:1px solid #A7F3D0;color:#065F46;font-size:14px;font-weight:700;">{v1} · {l1}</span>
              </div>
            </div>

            <div style="background:#FFFFFF;border:1px solid #D1FAE5;border-radius:24px;padding:28px;box-shadow:0 16px 40px rgba(7,193,96,0.09);display:flex;flex-direction:column;gap:16px;">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="font-size:14px;font-weight:800;color:#064E3B;">🌱 {kpi_title_zh}看板</span>
                <span style="padding:3px 10px;border-radius:12px;background:#E6F9EE;color:#07C160;font-size:11px;font-weight:700;">Verified</span>
              </div>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
                <div style="background:#F0FDF4;border:1px solid #BBF7D0;border-radius:16px;padding:18px;">
                  <div style="font-size:30px;font-weight:800;color:#07C160;">{v0}</div>
                  <div style="font-size:12px;color:#065F46;font-weight:600;margin-top:4px;">{l0}</div>
                </div>
                <div style="background:#F0FDF4;border:1px solid #BBF7D0;border-radius:16px;padding:18px;">
                  <div style="font-size:30px;font-weight:800;color:#064E3B;">{v2}</div>
                  <div style="font-size:12px;color:#065F46;font-weight:600;margin-top:4px;">{l2}</div>
                </div>
              </div>
              <div style="background:#F9FAFB;border-radius:14px;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;">
                <span style="font-size:13px;font-weight:600;color:#374151;">{v3} · {l3}</span>
                <span style="color:#07C160;font-weight:800;">➔</span>
              </div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;color:#6B7280;border-top:1px solid #D1FAE5;padding-top:12px;position:relative;z-index:2;">
            <span>{footer_text}</span><span style="color:#07C160;font-weight:700;">01 / {total:02d}</span>
          </div>
        </div>
        """

    # C7 REMAKE: Obsidian Velvet Black & Champagne Metallic Gold Private Banking
    if style_id == "financial_banking":
        return f"""
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 72% 18%, #262015 0%, #11100D 52%, #090807 100%);color:#F5EFE3;font-family:{tk['font']};padding:28px;box-sizing:border-box;">
          <div style="width:100%;height:100%;border:1.5px solid rgba(212,175,106,0.55);padding:6px;box-sizing:border-box;">
            <div style="width:100%;height:100%;border:1px solid rgba(212,175,106,0.22);padding:46px 64px 32px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;position:relative;">
              <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(212,175,106,0.3);padding-bottom:14px;">
                <div style="display:flex;align-items:center;gap:10px;">
                  <span style="width:10px;height:10px;background:#D4AF6A;transform:rotate(45deg);"></span>
                  <span style="font-size:12px;color:#D4AF6A;letter-spacing:.26em;text-transform:uppercase;font-weight:700;">{eyebrow or en_tag}</span>
                </div>
                <span style="font-size:12px;color:#A89F8D;letter-spacing:.18em;font-family:monospace;">FOLIO 01 / {total:02d}</span>
              </div>

              <div style="display:grid;grid-template-columns:1.28fr 0.72fr;gap:48px;align-items:center;flex:1;">
                <div>
                  <div style="width:54px;height:2px;background:#D4AF6A;margin-bottom:24px;"></div>
                  <h1 style="font-size:58px;font-weight:600;color:#F5EFE3;font-family:{tk['head_font']};line-height:1.15;margin:0 0 22px;letter-spacing:.02em;">{title}</h1>
                  {f'<div style="font-size:19px;color:#C9BFA9;line-height:1.72;max-width:92%;border-left:2px solid #D4AF6A;padding-left:18px;">{subtitle}</div>' if subtitle else ''}
                </div>

                <div style="background:rgba(24,22,17,0.88);border:1px solid rgba(212,175,106,0.38);padding:32px;display:flex;flex-direction:column;gap:20px;">
                  <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(212,175,106,0.22);padding-bottom:12px;">
                    <span style="font-size:11px;color:#D4AF6A;letter-spacing:.22em;font-weight:700;">{kpi_title}</span>
                    <span style="font-size:11px;color:#A89F8D;">{name_zh}</span>
                  </div>
                  <div>
                    <div style="font-size:11.5px;color:#A89F8D;letter-spacing:.1em;">{l0}</div>
                    <div style="font-size:44px;font-weight:400;color:#D4AF6A;font-family:{tk['head_font']};line-height:1.1;margin-top:4px;">{v0}</div>
                  </div>
                  <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;border-top:1px solid rgba(212,175,106,0.2);padding-top:16px;">
                    <div>
                      <div style="font-size:24px;font-weight:600;color:#F5EFE3;font-family:{tk['head_font']};">{v1}</div>
                      <div style="font-size:11px;color:#A89F8D;margin-top:3px;">{l1}</div>
                    </div>
                    <div>
                      <div style="font-size:24px;font-weight:600;color:#D4AF6A;font-family:{tk['head_font']};">{v2}</div>
                      <div style="font-size:11px;color:#A89F8D;margin-top:3px;">{l2}</div>
                    </div>
                  </div>
                </div>
              </div>

              <div style="display:flex;justify-content:space-between;font-size:12px;color:#A89F8D;border-top:1px solid rgba(212,175,106,0.25);padding-top:12px;">
                <span>{footer_text}</span><span style="color:#D4AF6A;letter-spacing:.16em;">OBSIDIAN &amp; GOLD EDITION</span>
              </div>
            </div>
          </div>
        </div>
        """

    # C8: Oriental Classical (Song-Dynasty Xuan Paper & Ink-Wash)
    return f"""{asset_css}
    <div style="width:100%;height:100%;background:#F5F0E4;color:#221E1B;font-family:{tk['head_font']};padding:26px;position:relative;overflow:hidden;box-sizing:border-box;">
      <div style="width:100%;height:100%;border:2px solid #B8A68E;padding:4px;box-sizing:border-box;position:relative;">
        <div style="width:100%;height:100%;border:1px solid #D8CEBE;padding:40px 64px 26px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div class="ppt-asset-c8" style="position:absolute;right:0;top:0;width:52%;height:100%;opacity:0.78;mix-blend-mode:multiply;pointer-events:none;">
            <div style="position:absolute;inset:0;background:linear-gradient(90deg,#F5F0E4 0%,rgba(245,240,228,0.35) 55%,transparent 100%);"></div>
          </div>

          <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;border-bottom:1px solid #D8CEBE;padding-bottom:12px;">
            <div style="display:flex;align-items:center;gap:12px;">
              <span style="width:32px;height:1.5px;background:#A62B2B;"></span>
              <span style="font-size:13px;color:#A62B2B;letter-spacing:.3em;font-weight:700;">{eyebrow or f'东方雅集 · {name_zh}'}</span>
            </div>
            <span style="font-size:13px;color:#75685A;letter-spacing:.2em;">全卷共 {total:02d} 篇</span>
          </div>

          <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;">
            <div style="max-width:68%;">
              <h1 style="font-size:56px;font-weight:700;color:#221E1B;line-height:1.22;letter-spacing:.06em;margin:0 0 22px;">{title}</h1>
              {f'<div style="font-size:19px;color:#574C41;letter-spacing:.06em;line-height:1.8;border-left:3px solid #A62B2B;padding-left:20px;margin-bottom:28px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px;background:rgba(255,253,249,0.86);border:1px solid #D8CEBE;padding:16px 22px;">
                <div style="border-right:1px dashed #D8CEBE;padding-right:14px;"><div style="font-size:12px;color:#A62B2B;letter-spacing:.18em;font-weight:700;">〔卷一 · 辨势〕</div><div style="font-size:14px;color:#221E1B;margin-top:6px;line-height:1.45;">{ch0}</div></div>
                <div style="border-right:1px dashed #D8CEBE;padding-right:14px;"><div style="font-size:12px;color:#A62B2B;letter-spacing:.18em;font-weight:700;">〔卷二 · 立纲〕</div><div style="font-size:14px;color:#221E1B;margin-top:6px;line-height:1.45;">{ch1}</div></div>
                <div><div style="font-size:12px;color:#A62B2B;letter-spacing:.18em;font-weight:700;">〔卷三 · 致远〕</div><div style="font-size:14px;color:#221E1B;margin-top:6px;line-height:1.45;">{ch2}</div></div>
              </div>
            </div>

            <div style="display:flex;gap:18px;align-items:center;margin-right:24px;">
              <div style="border:2.5px solid #A62B2B;padding:16px 14px;background:rgba(245,240,228,0.92);box-shadow:inset 0 0 0 1px #A62B2B;">
                <div style="writing-mode:vertical-rl;font-size:20px;font-weight:700;color:#A62B2B;letter-spacing:.32em;line-height:1.4;">
                  {(f'{name_zh}·典藏之玺' if pres.is_demo else _esc(pres.author or '文渊阁藏·雅集之印'))}
                </div>
              </div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;color:#75685A;border-top:1px solid #D8CEBE;padding-top:10px;position:relative;z-index:2;letter-spacing:.12em;">
            <span>{footer_text}</span><span>卷首 · 01 / {total:02d}</span>
          </div>
        </div>
      </div>
    </div>
    """


def _build_main_stage(style_id: str, idx: int, total: int, pres: Presentation, s: Slide, tk: dict, chart_fn, image_fn) -> str:
    """Delegates inner slide content to the 5-architecture layout engine in inner_layouts.py."""
    return build_arch_stage(style_id, idx, total, pres, s, tk, chart_fn, image_fn)


def render_bespoke_slide(
    style_id: str,
    idx: int,
    total: int,
    pres: Presentation,
    s: Slide,
    chart_fn,
    image_fn,
) -> str:
    tk = AESTHETIC_TOKENS.get(style_id) or STYLE_TOKENS.get(style_id)
    if not tk:
        raise ValueError("Unknown style: " + str(style_id))
    if not is_showcase(pres):
        return render_content(tk, idx, total, pres, s, chart_fn, image_fn, _style_asset_css(style_id, idx))

    is_cover = s.slide_type == "cover" or (s.layout and s.layout.startswith("cover_"))
    if style_id in AESTHETIC_TOKENS:
        if is_cover:
            return render_aesthetic_cover(style_id, total, pres, s)
        badge_txt = _role_badge(s, idx, tk["lang"])
        stage_html = _build_main_stage(style_id, idx, total, pres, s, tk, chart_fn, image_fn)
        return render_aesthetic_inner(style_id, idx, total, pres, s, stage_html, badge_txt)

    if is_cover:
        return _render_cover(style_id, total, pres, s)

    title = _esc(s.title)
    footer_text = "演示示例 · 内容与数据为虚构占位" if pres.is_demo else _esc(s.footer or "")
    badge_txt = _role_badge(s, idx, tk["lang"])
    asset_css = _style_asset_css(style_id, idx)
    stage_html = _build_main_stage(style_id, idx, total, pres, s, tk, chart_fn, image_fn)

    # SHELL A: Left-Sidebar Editorial Luxury (W4)
    if style_id == "editorial_luxury":
        return f"""{asset_css}
        <div style="width:100%;height:100%;background:{tk['bg']};color:{tk['text']};font-family:{tk['font']};display:flex;box-sizing:border-box;">
          <div style="width:21%;background:#EFE9DC;border-right:1px solid #DED5C4;padding:44px 28px 30px 42px;display:flex;flex-direction:column;justify-content:space-between;flex-shrink:0;">
            <div>
              <div style="font-size:11px;color:#9C7A44;letter-spacing:.26em;text-transform:uppercase;font-weight:700;margin-bottom:10px;">MONOGRAPH</div>
              <div style="font-size:58px;font-weight:300;font-style:italic;color:#1C1612;font-family:{tk['head_font']};line-height:1;">No. 0{idx+1}</div>
              <div style="display:flex;align-items:center;gap:8px;margin:16px 0;">
                <span style="width:32px;height:1.5px;background:#9C7A44;"></span>
                <span style="width:5px;height:5px;background:#9C7A44;transform:rotate(45deg);"></span>
              </div>
              <div style="font-size:13px;color:#574C41;line-height:1.65;font-weight:600;">{_esc(pres.title)}</div>
              <div style="font-size:11.5px;color:#8C7A66;margin-top:8px;line-height:1.5;">Curated Evidence &amp; Architectural Notes</div>
            </div>
            <div>
              <div class="ppt-asset-w4" style="width:100%;height:165px;border:1px solid #C8B99E;margin-bottom:12px;"></div>
              <div style="font-size:11px;color:#8C7A66;letter-spacing:.15em;">PLATE {idx+1:02d} / {total:02d}</div>
            </div>
          </div>
          <div style="flex:1;padding:42px 64px 28px 48px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
            <div style="flex-shrink:0;margin-bottom:16px;">
              <div style="font-size:11px;color:#9C7A44;letter-spacing:.24em;text-transform:uppercase;font-weight:700;margin-bottom:6px;">{badge_txt}</div>
              <h2 style="font-size:38px;font-weight:400;color:#1C1612;margin:0;font-family:{tk['head_font']};line-height:1.18;">{title}</h2>
            </div>
            <div style="flex:1;display:flex;flex-direction:column;gap:16px;min-height:0;">
              {stage_html}
            </div>
            <div style="display:flex;justify-content:space-between;font-size:12px;color:#8C7A66;border-top:1px solid #DED5C4;padding-top:10px;margin-top:14px;flex-shrink:0;">
              <span>{footer_text}</span><span>{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # SHELL B: Diagonal Slashed Architectural Split (W7)
    if style_id == "editorial_split":
        return f"""{asset_css}
        <div style="width:100%;height:100%;background:#0D0E11;color:#F4F4F6;font-family:{tk['font']};display:flex;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="width:25%;height:100%;background:#D9FF00;color:#0D0E11;clip-path:polygon(0 0,100% 0,87% 100%,0 100%);padding:44px 42px 30px 36px;display:flex;flex-direction:column;justify-content:space-between;flex-shrink:0;box-sizing:border-box;">
            <div>
              <div style="font-size:74px;font-weight:900;line-height:0.9;letter-spacing:-.04em;">0{idx+1}</div>
              <div style="width:42px;height:4px;background:#0D0E11;margin:14px 0;"></div>
              <div style="font-size:11px;font-weight:900;letter-spacing:.16em;text-transform:uppercase;margin-bottom:12px;">{badge_txt}</div>
              <h2 style="font-size:27px;font-weight:900;color:#0D0E11;line-height:1.22;margin:0;">{title}</h2>
            </div>
            <div>
              <div style="background:#0D0E11;color:#D9FF00;padding:8px 12px;font-size:11px;font-weight:900;letter-spacing:.12em;margin-bottom:10px;">SWISS GRID // W7</div>
              <div style="font-size:11.5px;font-weight:800;color:#1F2937;">{_esc(pres.title)}<br>SLIDE {idx+1:02d} / {total:02d}</div>
            </div>
          </div>
          <div style="flex:1;padding:40px 58px 28px 20px;display:flex;flex-direction:column;justify-content:space-between;position:relative;min-width:0;">
            <div class="ppt-asset-w7" style="position:absolute;right:0;bottom:0;width:45%;height:45%;opacity:0.09;pointer-events:none;"></div>
            <div style="flex:1;display:flex;flex-direction:column;gap:16px;min-height:0;position:relative;z-index:1;">
              {stage_html}
            </div>
            <div style="display:flex;justify-content:space-between;font-size:12px;color:#9CA3AF;border-top:1px solid #2D313E;padding-top:10px;margin-top:14px;position:relative;z-index:1;flex-shrink:0;">
              <span>{footer_text}</span><span style="color:#D9FF00;font-weight:800;">{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # SHELL C: Bioluminescent Deep Ocean Teal & Frosted Aqua Spatial Glass (W8)
    if style_id == "visionos_glass":
        return f"""{asset_css}
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 20% 15%, #0B4650 0%, #05252E 52%, #02141A 100%);color:#ECFEFF;font-family:{tk['font']};padding:28px 44px;display:flex;gap:18px;align-items:center;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;width:440px;height:440px;border-radius:50%;background:radial-gradient(circle,rgba(0,229,195,0.22),transparent 70%);top:-120px;left:-80px;filter:blur(34px);pointer-events:none;"></div>
          <div style="width:56px;height:82%;background:rgba(0,229,195,0.08);backdrop-filter:blur(26px);border:1px solid rgba(0,229,195,0.28);border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:20px 0;position:relative;z-index:2;flex-shrink:0;">
            <div style="width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#00E5C3,#38BDF8);color:#02141A;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:12px;">0{idx+1}</div>
            <div style="display:flex;flex-direction:column;gap:14px;align-items:center;">
              <span style="width:9px;height:9px;border-radius:50%;background:#00E5C3;box-shadow:0 0 10px #00E5C3;"></span>
              <span style="width:7px;height:7px;border-radius:50%;background:rgba(236,254,255,0.3);"></span>
              <span style="width:7px;height:7px;border-radius:50%;background:rgba(236,254,255,0.3);"></span>
            </div>
            <span style="font-size:10px;color:#8CE0D9;font-family:monospace;">W8</span>
          </div>
          <div style="flex:1;height:100%;background:linear-gradient(145deg,rgba(0,229,195,0.11) 0%,rgba(255,255,255,0.03) 100%);backdrop-filter:blur(30px);border:1px solid rgba(140,224,217,0.26);border-radius:28px;padding:32px 48px 22px;display:flex;flex-direction:column;justify-content:space-between;position:relative;z-index:2;box-sizing:border-box;min-width:0;">
            <div style="flex-shrink:0;margin-bottom:14px;">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
                <span style="font-size:11.5px;letter-spacing:.18em;color:#00E5C3;text-transform:uppercase;font-weight:700;">{badge_txt}</span>
                <span style="font-size:12px;color:#99F6E4;">{_esc(pres.title)}</span>
              </div>
              <h2 style="font-size:36px;font-weight:800;color:#ECFEFF;margin:0;line-height:1.18;">{title}</h2>
            </div>
            <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;">
              {stage_html}
            </div>
            <div style="display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#8CE0D9;border-top:1px solid rgba(140,224,217,0.16);padding-top:10px;margin-top:12px;flex-shrink:0;">
              <span>{footer_text}</span>
              <div style="width:96px;height:4px;border-radius:2px;background:rgba(0,229,195,0.4);"></div>
              <span>{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # SHELL D: Song-Dynasty Double Book-Frame Oriental Scroll (C8)
    if style_id == "oriental_classical":
        return f"""{asset_css}
        <div style="width:100%;height:100%;background:#F5F0E4;color:#221E1B;font-family:{tk['font']};padding:22px;box-sizing:border-box;position:relative;overflow:hidden;">
          <div style="width:100%;height:100%;border:2px solid #B8A68E;padding:4px;box-sizing:border-box;">
            <div style="width:100%;height:100%;border:1px solid #D8CEBE;padding:32px 58px 22px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
              <div class="ppt-asset-c8" style="position:absolute;right:0;bottom:0;width:40%;height:42%;opacity:0.15;mix-blend-mode:multiply;pointer-events:none;"></div>
              <div style="flex-shrink:0;margin-bottom:14px;position:relative;z-index:1;">
                <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid #C8B99E;padding-bottom:8px;margin-bottom:10px;">
                  <div style="display:flex;align-items:center;gap:10px;">
                    <span style="background:#A62B2B;color:#F5F0E4;font-size:11px;font-weight:700;padding:2px 8px;letter-spacing:.15em;">〔卷 {idx+1:02d}〕</span>
                    <span style="font-size:13px;color:#A62B2B;letter-spacing:.22em;font-weight:700;">{badge_txt}</span>
                  </div>
                  <span style="font-size:12px;color:#75685A;letter-spacing:.15em;">{_esc(pres.title)}</span>
                </div>
                <h2 style="font-size:36px;font-weight:700;color:#221E1B;letter-spacing:.06em;margin:0;line-height:1.2;">{title}</h2>
              </div>
              <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;position:relative;z-index:1;">
                {stage_html}
              </div>
              <div style="display:flex;justify-content:space-between;font-size:12px;color:#75685A;border-top:1px solid #D8CEBE;padding-top:10px;margin-top:12px;position:relative;z-index:1;flex-shrink:0;">
                <span>{footer_text}</span><span>卷 {idx+1:02d} / 共 {total:02d}</span>
              </div>
            </div>
          </div>
        </div>
        """

    # SHELL D2: Obsidian Velvet Black & Champagne Metallic Gold Double Foil Frame (C7)
    if style_id == "financial_banking":
        return f"""
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 75% 15%, #231E15 0%, #11100D 55%, #090807 100%);color:#F5EFE3;font-family:{tk['font']};padding:22px;box-sizing:border-box;">
          <div style="width:100%;height:100%;border:1.5px solid rgba(212,175,106,0.52);padding:5px;box-sizing:border-box;">
            <div style="width:100%;height:100%;border:1px solid rgba(212,175,106,0.2);padding:30px 56px 22px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;">
              <div style="flex-shrink:0;margin-bottom:14px;border-bottom:1px solid rgba(212,175,106,0.28);padding-bottom:12px;">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
                  <div style="display:flex;align-items:center;gap:8px;">
                    <span style="width:8px;height:8px;background:#D4AF6A;transform:rotate(45deg);"></span>
                    <span style="font-size:11.5px;font-weight:700;letter-spacing:.22em;color:#D4AF6A;text-transform:uppercase;">{badge_txt}</span>
                  </div>
                  <span style="font-size:12px;color:#A89F8D;font-family:monospace;">FOLIO {idx+1:02d} / {total:02d}</span>
                </div>
                <h2 style="font-size:36px;font-weight:600;color:#F5EFE3;font-family:{tk['head_font']};margin:0;line-height:1.18;">{title}</h2>
              </div>
              <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;">{stage_html}</div>
              <div style="display:flex;justify-content:space-between;font-size:12px;color:#A89F8D;border-top:1px solid rgba(212,175,106,0.22);padding-top:10px;margin-top:12px;flex-shrink:0;">
                <span>{footer_text}</span><span style="color:#D4AF6A;font-weight:700;">OBSIDIAN &amp; GOLD · {idx+1:02d}/{total:02d}</span>
              </div>
            </div>
          </div>
        </div>
        """

    # SHELL D3: Swiss International Red Full-Bleed Top Banner (W5)
    if style_id == "data_journalism":
        return f"""
        <div style="width:100%;height:100%;background:#FFFFFF;color:#111111;font-family:{tk['font']};display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;">
          <div style="background:#E11D2E;color:#FFFFFF;padding:22px 68px;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #111111;flex-shrink:0;">
            <div>
              <div style="font-size:11px;font-weight:900;letter-spacing:.22em;opacity:0.9;margin-bottom:4px;text-transform:uppercase;">SWISS GRID // {badge_txt}</div>
              <h2 style="font-size:36px;font-weight:900;margin:0;color:#FFFFFF;letter-spacing:-.02em;font-family:{tk['head_font']};">{title}</h2>
            </div>
            <div style="text-align:right;">
              <div style="font-size:38px;font-weight:900;line-height:0.9;">0{idx+1}</div>
              <div style="font-size:11px;font-weight:700;opacity:0.85;margin-top:4px;">{_esc(pres.title)}</div>
            </div>
          </div>
          <div style="flex:1;padding:22px 68px 0;display:flex;flex-direction:column;gap:16px;min-height:0;">{stage_html}</div>
          <div style="padding:10px 68px 22px;display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:#555555;border-top:2px solid #111111;margin-top:14px;flex-shrink:0;">
            <span>{footer_text}</span><span style="color:#E11D2E;font-weight:900;">ZÜRICH GRID · {idx+1:02d} / {total:02d}</span>
          </div>
        </div>
        """

    # SHELL E: Full-Width Top Banner Style (C2 Alibaba Commercial)
    if style_id == "alibaba_commercial":
        return f"""
        <div style="width:100%;height:100%;background:{tk['bg']};color:{tk['text']};font-family:{tk['font']};display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;">
          <div style="background:linear-gradient(90deg,#FF5000 0%,#FF7A00 100%);padding:22px 72px;color:#FFFFFF;display:flex;justify-content:space-between;align-items:center;flex-shrink:0;">
            <div>
              <div style="font-size:11.5px;font-weight:700;letter-spacing:.16em;opacity:0.9;margin-bottom:4px;color:#FFE4D6;">{badge_txt}</div>
              <h2 style="font-size:34px;font-weight:800;margin:0;color:#FFFFFF;font-family:{tk['head_font']};">{title}</h2>
            </div>
            <div style="text-align:right;">
              <span style="padding:5px 14px;border-radius:20px;background:rgba(255,255,255,0.18);font-size:12px;font-weight:800;">{idx+1:02d} / {total:02d}</span>
              <div style="font-size:11px;opacity:0.8;margin-top:4px;">{_esc(pres.title)}</div>
            </div>
          </div>
          <div style="flex:1;padding:22px 72px 0;display:flex;flex-direction:column;gap:16px;min-height:0;">
            {stage_html}
          </div>
          <div style="padding:12px 72px 24px;display:flex;justify-content:space-between;font-size:12px;color:{tk['muted']};border-top:1px solid {tk['td_border']};margin-top:14px;flex-shrink:0;">
            <span>{footer_text}</span><span>{_esc(pres.title)} · {idx+1:02d} / {total:02d}</span>
          </div>
        </div>
        """

    # SHELL F: Standard Full-Canvas Architectural Shell (W1, W2, W3, W6, C1, C3, C4, C5, C6)
    extra_bg = ""
    if style_id == "brutalist_impact":
        extra_bg = "background:repeating-linear-gradient(90deg,rgba(255,255,255,0.06) 0px,rgba(255,255,255,0.06) 1px,transparent 1px,transparent 3px),linear-gradient(180deg,#E2E5EA 0%,#D4D8DF 100%);"
    elif style_id == "silicon_valley":
        extra_bg = "background-image:radial-gradient(ellipse at 88% 12%,rgba(99,91,255,0.09),transparent 50%),radial-gradient(ellipse at 12% 88%,rgba(0,212,255,0.08),transparent 50%);"

    top_stripe = ""
    if style_id == "goldman_institutional":
        top_stripe = '<div style="position:absolute;top:0;left:0;right:0;height:6px;background:linear-gradient(90deg,#00204A 75%,#C5A049 75%);"></div>'
    elif style_id == "feishu_workplace":
        top_stripe = '<div style="position:absolute;top:0;left:0;right:0;height:5px;background:linear-gradient(90deg,#3370FF,#14C9C9);"></div>'
    elif style_id == "government_formal":
        top_stripe = '<div style="position:absolute;top:0;left:0;right:0;height:7px;background:linear-gradient(90deg,#9E1414,#B81B1B 60%,#C59B27 100%);"></div>'
    elif style_id == "mckinsey_mece":
        top_stripe = '<div style="position:absolute;top:0;left:0;right:0;height:7px;background:linear-gradient(90deg,#202328 76%,#9B2C2C 76%);"></div>'
    elif style_id == "clean_tech_lab":
        top_stripe = '<div style="position:absolute;left:0;top:0;bottom:0;width:8px;background:linear-gradient(180deg,#4E7358 76%,#C98E32 76%);"></div>'
    elif style_id == "brutalist_impact":
        top_stripe = '<div style="position:absolute;top:0;left:0;right:0;height:5px;background:linear-gradient(90deg,#24282E 78%,#FF4F00 78%);"></div>'

    return f"""
    <div style="width:100%;height:100%;background:{tk['bg']};{extra_bg}color:{tk['text']};font-family:{tk['font']};padding:40px 72px 26px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
      {top_stripe}
      <div style="flex-shrink:0;margin-bottom:16px;border-bottom:{'1.5px solid #9FA8B5' if style_id=='brutalist_impact' else ('2px solid ' + tk['text'] if style_id in ('goldman_institutional','government_formal','mckinsey_mece') else 'none')};padding-bottom:{'10px' if style_id in ('brutalist_impact','goldman_institutional','government_formal','mckinsey_mece') else '0'};">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
          <span style="font-size:11.5px;font-weight:800;letter-spacing:.15em;text-transform:uppercase;padding:4px 12px;border-radius:{'2px' if style_id in ('brutalist_impact','mckinsey_mece') else '20px'};background:{'#24282E' if style_id=='brutalist_impact' else tk['accent_soft']};color:{'#FF4F00' if style_id=='brutalist_impact' else tk['accent']};">{badge_txt}</span>
          <span style="font-size:12px;font-weight:700;color:{tk['muted']};letter-spacing:.08em;">{_esc(pres.title)} · {tk['code']}</span>
        </div>
        <h2 style="font-size:38px;font-weight:{'500' if style_id=='clean_tech_lab' else '800'};color:{tk['text']};margin:0;line-height:1.16;font-family:{tk['head_font']};">{title}</h2>
      </div>

      <div style="flex:1;display:flex;flex-direction:column;gap:16px;min-height:0;">
        {stage_html}
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;font-size:12px;color:{tk['muted']};border-top:1px solid {tk['td_border']};padding-top:10px;margin-top:14px;flex-shrink:0;">
        <span>{footer_text}</span>
        <span style="font-weight:700;color:{tk['accent']};">{idx+1:02d} / {total:02d}</span>
      </div>
    </div>
    """
