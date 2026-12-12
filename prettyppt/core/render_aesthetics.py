"""Color Aesthetics Lab Rendering Engine (A1-A10) for PrettyPPT.

Implements 10 curated color-aesthetic styles across 3 tiers:
- Conservative Quiet Luxury (A1 Japanese 35mm Fuji Film, A2 Parisian Dusty Rose Salon)
- 60-30-10 Third-Color Pop Triads (A3 Vintage Burgundy & Icy Mint,
  A4 Misty Forest & Electric Purple, A5 Deep Navy Cream & Coral Sunset)
- Radical Avant-Garde & Poster Impact (A6 Bauhaus Primary,
  A7 Midnight Black White & Acid Lime, A8 Hot Rose Cream & Royal Blue,
  A9 Emerald Ivory & Vermilion, A10 Electric Cobalt White & Acid Lime)

Every cover and inner slide adheres strictly to the 60% Dominant / 30% Secondary /
10% Unexpected Third Accent proportion rule.
"""

from typing import Dict, Any
from prettyppt.core.models import Presentation, Slide
from prettyppt.core.scenario_signals import extract_cover_signals


AESTHETIC_TOKENS: Dict[str, Dict[str, Any]] = {
    "nordic_glacier": dict(
        code="A1",
        lang="zh",
        shell="fuji_film",
        inner_arch="editorial_magazine",
        bg="#F2EFE8",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB',sans-serif",
        head_font="'Georgia','Songti SC','STSong',serif",
        text="#1F343D",
        muted="#5E737C",
        accent="#DF7432",       # 10% 柯达落日琥珀橙
        accent2="#2B5260",      # 30% 富士经典青灰
        accent_soft="rgba(223,116,50,0.12)",
        accent_border="rgba(223,116,50,0.38)",
        card_bg="#FAF8F4",
        card_alt="#EAE5DA",
        card_border="1px solid #DDD6C8",
        card_radius="6px",
        card_shadow="0 6px 18px rgba(31,52,61,0.05)",
        card_top_bar="linear-gradient(90deg,#2B5260 72%,#DF7432 72%)",
        th_bg="#2B5260",
        th_text="#FAF8F4",
        td_border="#DDD6C8",
        hi_bg="rgba(223,116,50,0.10)",
        hi_text="#B8561C",
        banner_bg="#2B5260",
        banner_text="#FAF8F4",
        dark=False,
    ),
    "morandi_oatmeal": dict(
        code="A2",
        lang="zh",
        shell="parisian_salon",
        inner_arch="bento_grid",
        bg="#F6ECE9",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="'Georgia','Songti SC','STSong',serif",
        text="#38221D",
        muted="#7C625B",
        accent="#C65D57",       # 10% 干枯玫瑰赤陶
        accent2="#3E2620",      # 30% 意式浓缩深咖
        accent_soft="rgba(198,93,87,0.12)",
        accent_border="rgba(198,93,87,0.34)",
        card_bg="#FDF9F7",
        card_alt="#EFE2DD",
        card_border="1px solid #E5D3CD",
        card_radius="12px",
        card_shadow="0 8px 22px rgba(56,34,29,0.05)",
        card_top_bar="linear-gradient(90deg,#3E2620 75%,#C65D57 75%)",
        th_bg="#3E2620",
        th_text="#FDF9F7",
        td_border="#E5D3CD",
        hi_bg="rgba(198,93,87,0.10)",
        hi_text="#A2403B",
        banner_bg="#3E2620",
        banner_text="#FDF9F7",
        dark=False,
    ),
    "vintage_burgundy_mint": dict(
        code="A3",
        lang="zh",
        shell="burgundy_mint_banner",
        inner_arch="editorial_magazine",
        bg="#FAF5EC",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif",
        head_font="'Georgia','Songti SC','STSong',serif",
        text="#38121B",
        muted="#7C545E",
        accent="#0F9D8A",       # 10% 冰川薄荷青破局点睛
        accent2="#6B1D2F",      # 30% 勃艮第酒红
        accent_soft="rgba(15,157,138,0.12)",
        accent_border="rgba(15,157,138,0.38)",
        card_bg="#FFFFFF",
        card_alt="#F3EAE0",
        card_border="1px solid #E8DCD0",
        card_radius="8px",
        card_shadow="0 8px 24px rgba(107,29,47,0.06)",
        card_top_bar="linear-gradient(90deg,#6B1D2F 76%,#2DD4BF 76%)",
        th_bg="#6B1D2F",
        th_text="#FAF5EC",
        td_border="#EADFD3",
        hi_bg="#E6FAF7",
        hi_text="#0B7A6B",
        banner_bg="#6B1D2F",
        banner_text="#FAF5EC",
        dark=False,
    ),
    # A4: Forest Green + Sand Beige + Electric Purple ("Grow something slow" screenshot)
    "forest_cream_persimmon": dict(
        code="A4",
        lang="zh",
        shell="forest_purple",
        inner_arch="executive_consulting",
        bg="radial-gradient(ellipse at 50% 10%, #2B5944 0%, #1E3D2F 55%, #132A20 100%)",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC','Inter',sans-serif",
        head_font="-apple-system,BlinkMacSystemFont,'PingFang SC','Inter',sans-serif",
        text="#182E24",
        muted="#4A6256",
        accent="#7C5CFF",       # 10% 电光紫视觉焦点
        accent2="#1E3D2F",      # 60% 雾感森林绿
        accent_soft="rgba(124,92,255,0.14)",
        accent_border="rgba(124,92,255,0.42)",
        card_bg="#EDE3CE",      # 30% 温润沙米色卡片
        card_alt="#E2D5BA",
        card_border="1px solid #D4C5A6",
        card_radius="14px",
        card_shadow="0 12px 28px rgba(0,0,0,0.22)",
        card_top_bar="linear-gradient(90deg,#1E3D2F 72%,#8B6BFF 72%)",
        th_bg="#1E3D2F",
        th_text="#EDE3CE",
        td_border="#D4C5A6",
        hi_bg="rgba(124,92,255,0.14)",
        hi_text="#5B3AE0",
        banner_bg="#12271D",
        banner_text="#EDE3CE",
        dark=False,
    ),
    # A5: Deep Navy + Cream + Coral Sunset Glow ("Weekends that feel like a month" screenshot)
    "charcoal_sand_klein": dict(
        code="A5",
        lang="zh",
        shell="navy_coral_glow",
        inner_arch="bento_grid",
        bg="radial-gradient(ellipse at 52% 62%, rgba(255,117,80,0.38) 0%, rgba(26,46,74,0.92) 48%, #0E1B2E 100%)",
        font="-apple-system,BlinkMacSystemFont,'PingFang SC','Helvetica Neue',sans-serif",
        head_font="'Georgia','Songti SC','PingFang SC',serif",
        text="#F4EDE0",
        muted="#BAC6D8",
        accent="#FF7550",       # 10% 落日珊瑚红光晕与按钮
        accent2="#F4EDE0",      # 30% 暖奶油白
        accent_soft="rgba(255,117,80,0.20)",
        accent_border="rgba(255,117,80,0.52)",
        card_bg="rgba(18,35,59,0.78)",
        card_alt="rgba(255,117,80,0.14)",
        card_border="1px solid rgba(244,237,224,0.20)",
        card_radius="16px",
        card_shadow="0 16px 36px rgba(5,12,24,0.45)",
        card_top_bar="linear-gradient(90deg,#F4EDE0 72%,#FF7550 72%)",
        th_bg="rgba(244,237,224,0.12)",
        th_text="#F4EDE0",
        td_border="rgba(244,237,224,0.15)",
        hi_bg="rgba(255,117,80,0.20)",
        hi_text="#FF9477",
        banner_bg="linear-gradient(145deg,#1A3050 0%,#0E1D33 70%,rgba(255,117,80,0.28) 100%)",
        banner_text="#F4EDE0",
        dark=True,
    ),
    "bauhaus_primary": dict(
        code="A6",
        lang="zh",
        shell="bauhaus_grid",
        inner_arch="swiss_modular",
        bg="#F5F2E9",
        font="'Helvetica Neue','PingFang SC',sans-serif",
        head_font="'Helvetica Neue','Arial Black','PingFang SC',sans-serif",
        text="#111111",
        muted="#4A4945",
        accent="#E63926",       # 包豪斯红
        accent2="#1D4ED8",      # 包豪斯钴蓝
        accent_soft="#FCEAE8",
        accent_border="#111111",
        card_bg="#FFFFFF",
        card_alt="#F4B400",     # 包豪斯铬黄
        card_border="2.5px solid #111111",
        card_radius="0px",
        card_shadow="5px 5px 0 #111111",
        card_top_bar="linear-gradient(90deg,#E63926 33%,#1D4ED8 33%,#1D4ED8 66%,#F4B400 66%)",
        th_bg="#111111",
        th_text="#F5F2E9",
        td_border="#111111",
        hi_bg="#FFF4CC",
        hi_text="#111111",
        banner_bg="#111111",
        banner_text="#F5F2E9",
        dark=False,
    ),
    # A7: Midnight Black + Pure White + Acid Lime Green ("Ship faster than your standup" screenshot)
    "nocturne_lavender_acid": dict(
        code="A7",
        lang="zh",
        shell="midnight_lime",
        inner_arch="bento_grid",
        bg="radial-gradient(ellipse at 50% 95%, rgba(200,240,29,0.20) 0%, #0D100B 48%, #070807 100%)",
        font="-apple-system,BlinkMacSystemFont,'Inter','PingFang SC',sans-serif",
        head_font="'Georgia','Songti SC','PingFang SC',serif",
        text="#FFFFFF",
        muted="#9DA69B",
        accent="#C8F01D",       # 10% 酸橙绿点睛
        accent2="#FFFFFF",      # 30% 锐利纯白
        accent_soft="rgba(200,240,29,0.14)",
        accent_border="rgba(200,240,29,0.45)",
        card_bg="rgba(18,22,17,0.88)",
        card_alt="rgba(200,240,29,0.10)",
        card_border="1px solid rgba(255,255,255,0.14)",
        card_radius="14px",
        card_shadow="0 16px 36px rgba(0,0,0,0.52)",
        card_top_bar="linear-gradient(90deg,#FFFFFF 74%,#C8F01D 74%)",
        th_bg="rgba(255,255,255,0.08)",
        th_text="#C8F01D",
        td_border="rgba(255,255,255,0.12)",
        hi_bg="rgba(200,240,29,0.14)",
        hi_text="#C8F01D",
        banner_bg="linear-gradient(90deg,#1B2412,#11150E)",
        banner_text="#FFFFFF",
        dark=True,
    ),
    # A8: Hot Rose Pink + Butter Cream Yellow + Deep Royal Blue ("OUTLOUD" screenshot)
    "dopamine_coral_cobalt": dict(
        code="A8",
        lang="zh",
        shell="rose_cream_royal",
        inner_arch="swiss_modular",
        bg="#FE507F",
        font="'Helvetica Neue','PingFang SC',sans-serif",
        head_font="'Arial Black','Helvetica Neue','PingFang SC',sans-serif",
        text="#141B3A",
        muted="#4B5578",
        accent="#003BA8",       # 10% 镇场深宝蓝
        accent2="#FE507F",      # 60% 电光玫红
        accent_soft="rgba(0,59,168,0.12)",
        accent_border="#003BA8",
        card_bg="#FEF3CF",      # 30% 奶油黄卡片
        card_alt="#FFFFFF",
        card_border="2px solid #003BA8",
        card_radius="8px",
        card_shadow="5px 5px 0 #003BA8",
        card_top_bar="linear-gradient(90deg,#003BA8 75%,#FE507F 75%)",
        th_bg="#003BA8",
        th_text="#FEF3CF",
        td_border="#E5D6A8",
        hi_bg="rgba(0,59,168,0.12)",
        hi_text="#003BA8",
        banner_bg="#003BA8",
        banner_text="#FEF3CF",
        dark=False,
    ),
    # A9: Emerald Green + Ivory Cream + Vermilion Red ("BOLD NOVA SANS" screenshot)
    "emerald_ivory_vermilion": dict(
        code="A9",
        lang="zh",
        shell="emerald_ivory_red",
        inner_arch="editorial_magazine",
        bg="#018D4E",
        font="'Helvetica Neue','PingFang SC',sans-serif",
        head_font="'Arial Black','Helvetica Neue','PingFang SC',sans-serif",
        text="#0D3321",
        muted="#3E6351",
        accent="#F23005",       # 10% 番茄朱红点睛
        accent2="#018D4E",      # 60% 鲜活翠绿
        accent_soft="rgba(242,48,5,0.12)",
        accent_border="rgba(242,48,5,0.4)",
        card_bg="#F5F2E5",      # 30% 象牙白画报卡片
        card_alt="#EAE5D3",
        card_border="1.5px solid #D5CEBA",
        card_radius="10px",
        card_shadow="0 10px 26px rgba(0,40,20,0.18)",
        card_top_bar="linear-gradient(90deg,#018D4E 76%,#F23005 76%)",
        th_bg="#0D3321",
        th_text="#F5F2E5",
        td_border="#D5CEBA",
        hi_bg="rgba(242,48,5,0.11)",
        hi_text="#D42600",
        banner_bg="#0D3321",
        banner_text="#F5F2E5",
        dark=False,
    ),
    # A10: Electric Cobalt Blue + Pure White + Acid Lime Green ("#CLUB SOCIALFI" screenshot)
    "cobalt_white_lime": dict(
        code="A10",
        lang="zh",
        shell="cobalt_white_lime",
        inner_arch="product_stream",
        bg="#003EE6",
        font="-apple-system,BlinkMacSystemFont,'Inter','PingFang SC',sans-serif",
        head_font="'Arial Black','Inter','PingFang SC',sans-serif",
        text="#091A52",
        muted="#4A5D96",
        accent="#003EE6",       # 60% 亮宝蓝主色
        accent2="#A8D900",      # 10% 酸橙绿点睛
        accent_soft="#EEF3FF",
        accent_border="#BFD0FF",
        card_bg="#FFFFFF",      # 30% 极净纯白卡片
        card_alt="#F3F7FF",
        card_border="1.5px solid #D2DFFF",
        card_radius="16px",
        card_shadow="0 12px 28px rgba(0,26,110,0.16)",
        card_top_bar="linear-gradient(90deg,#003EE6 74%,#C6F000 74%)",
        th_bg="#003EE6",
        th_text="#FFFFFF",
        td_border="#D7E2FF",
        hi_bg="#F4FFD1",
        hi_text="#091A52",
        banner_bg="#091A52",
        banner_text="#C6F000",
        dark=False,
    ),
}


def _esc(val) -> str:
    import html
    return html.escape(str(val)) if val is not None else ""


def _palette_chip_bar(c60: str, c30: str, c10: str, label: str, text_color: str, border_color: str) -> str:
    """Subtle 60-30-10 proportion indicator pill rendered in cover metadata."""
    return f"""
    <div style="display:inline-flex;align-items:center;gap:8px;padding:4px 12px;border-radius:20px;border:1px solid {border_color};font-size:11px;font-weight:700;color:{text_color};letter-spacing:.08em;">
      <span style="display:inline-flex;width:44px;height:8px;border-radius:4px;overflow:hidden;border:1px solid rgba(128,128,128,0.3);">
        <span style="width:60%;background:{c60};"></span>
        <span style="width:30%;background:{c30};"></span>
        <span style="width:10%;background:{c10};"></span>
      </span>
      <span>{label}</span>
    </div>
    """


def render_aesthetic_cover(style_id: str, total: int, pres: Presentation, s: Slide) -> str:
    tk = AESTHETIC_TOKENS[style_id]
    title = _esc(s.title)
    subtitle = _esc(s.subtitle) if s.subtitle else ""
    eyebrow = _esc(s.eyebrow) if s.eyebrow else ""
    footer_text = "演示示例 · 内容与数据为虚构占位" if pres.is_demo else _esc(s.footer or "")
    aud = _esc(pres.audience) if pres.audience else _esc(pres.scenario_id.upper())
    sig = extract_cover_signals(pres)
    k0, k1, k2, k3 = sig["k0"], sig["k1"], sig["k2"], sig["k3"]
    v0, l0, d0 = _esc(k0["value"]), _esc(k0["label"]), _esc(k0["delta"] or k0["subtext"] or sig["kpi_title_zh"])
    v1, l1 = _esc(k1["value"]), _esc(k1["label"])
    v2, l2 = _esc(k2["value"]), _esc(k2["label"])
    v3, l3 = _esc(k3["value"]), _esc(k3["label"])
    nav_spans = "".join(f"<span>{_esc(n)}</span>" for n in sig["nav"])
    cta_zh = _esc(sig["cta_zh"])
    cta_en = _esc(sig["cta_en"])
    kpi_title = _esc(sig["kpi_title"])
    chart_title = _esc(sig["chart_title"])
    summary_line = _esc(sig["summary_line"])
    ch0 = _esc(sig["chapters"][0])

    # A1: Japanese Film · Fuji Cyan & Amber (60% Warm Film Paper / 30% Fuji Slate-Teal / 10% Sunset Amber)
    if style_id == "nordic_glacier":
        return f"""
        <div style="width:100%;height:100%;background:#F2EFE8;color:#1F343D;font-family:{tk['font']};padding:26px 34px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;">
          <div style="flex:1;border:1.5px solid #2B5260;background:#FAF8F4;display:grid;grid-template-columns:1.18fr 0.82fr;position:relative;overflow:hidden;">
            <div style="padding:52px 58px 38px;display:flex;flex-direction:column;justify-content:space-between;">
              <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #DDD6C8;padding-bottom:14px;">
                <span style="font-size:11.5px;font-family:monospace;font-weight:800;letter-spacing:.18em;color:#2B5260;">FUJI 400 // 35MM · {eyebrow or _esc(sig['en_tag'])}</span>
                <span style="width:10px;height:10px;border-radius:50%;background:#DF7432;"></span>
              </div>

              <div>
                <div style="display:inline-flex;align-items:center;gap:10px;margin-bottom:18px;">
                  <span style="padding:4px 12px;background:#DF7432;color:#FAF8F4;font-size:11px;font-weight:800;letter-spacing:.16em;">{_esc(sig['name_zh'])}</span>
                  <span style="font-size:12px;color:#5E737C;font-family:monospace;">CLASSIC CHROME · f/2.8</span>
                </div>
                <h1 style="font-size:62px;font-weight:500;color:#1F343D;font-family:{tk['head_font']};line-height:1.14;margin:0 0 22px;">{title}</h1>
                {f'<div style="font-size:19px;color:#556B74;line-height:1.72;max-width:94%;">{subtitle}</div>' if subtitle else ''}
              </div>

              <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid #DDD6C8;padding-top:14px;">
                {_palette_chip_bar('#F2EFE8', '#2B5260', '#DF7432', '60 / 30 / 10 · JAPANESE FILM', '#5E737C', '#DDD6C8')}
                <span style="font-size:12px;font-family:monospace;color:#DF7432;font-weight:800;">EXP 01 / {total:02d}</span>
              </div>
            </div>

            <div style="background:linear-gradient(165deg,#2B5260 0%,#1A3640 100%);color:#FAF8F4;padding:48px 44px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
              <div style="position:absolute;top:0;left:0;right:0;height:6px;background:linear-gradient(90deg,#DF7432 24%,transparent 24%);"></div>
              <div style="display:flex;justify-content:space-between;font-family:monospace;font-size:11px;color:rgba(250,248,244,0.68);letter-spacing:.16em;">
                <span>KODAK AMBER 10%</span><span>ISO 400</span>
              </div>

              <div style="border:1px solid rgba(250,248,244,0.22);padding:26px;background:rgba(0,0,0,0.16);">
                <div style="font-size:11px;letter-spacing:.2em;color:#DF7432;font-weight:800;margin-bottom:10px;">● {kpi_title}</div>
                <div style="font-size:52px;font-family:{tk['head_font']};font-weight:600;color:#FAF8F4;line-height:1.06;">{v0}</div>
                <div style="font-size:13px;color:rgba(250,248,244,0.82);margin-top:8px;">{l0} · {d0}</div>
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:20px;padding-top:16px;border-top:1px solid rgba(250,248,244,0.16);">
                  <div><div style="font-size:24px;font-weight:700;color:#DF7432;">{v1}</div><div style="font-size:11px;opacity:0.78;">{l1}</div></div>
                  <div><div style="font-size:24px;font-weight:700;color:#FAF8F4;">{v2}</div><div style="font-size:11px;opacity:0.78;">{l2}</div></div>
                </div>
              </div>

              <div style="display:flex;justify-content:space-between;font-size:11.5px;color:rgba(250,248,244,0.65);">
                <span>{footer_text}</span><span style="font-family:monospace;">{aud}</span>
              </div>
            </div>
          </div>
        </div>
        """

    # A2: Parisian Rose Clay & Espresso (60% Blush Alabaster / 30% Roasted Espresso / 10% Dried-Rose Terracotta)
    if style_id == "morandi_oatmeal":
        return f"""
        <div style="width:100%;height:100%;background:#F6ECE9;color:#38221D;font-family:{tk['font']};display:flex;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="width:37%;background:#3E2620;color:#FDF9F7;padding:52px 44px 36px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
            <div style="position:absolute;top:0;right:0;width:6px;height:100%;background:linear-gradient(180deg,#C65D57 26%,rgba(246,236,233,0.15) 26%);"></div>
            <div>
              <div style="font-size:11px;letter-spacing:.26em;color:#E7CFC9;text-transform:uppercase;font-weight:700;">{eyebrow or _esc(sig['en_tag'])}</div>
              <div style="width:42px;height:2px;background:#C65D57;margin:16px 0;"></div>
              <div style="font-size:15px;color:rgba(253,249,247,0.82);line-height:1.8;font-family:{tk['head_font']};font-style:italic;">
                "{_esc(pres.purpose or 'Blush alabaster grounded in deep roasted espresso, lit by a quiet note of dried rose clay.')}"
              </div>
            </div>
            <div style="display:flex;flex-direction:column;gap:16px;">
              <div style="width:74px;height:74px;border-radius:50%;background:#C65D57;border:2px solid rgba(253,249,247,0.35);display:flex;align-items:center;justify-content:center;font-family:{tk['head_font']};font-size:28px;font-style:italic;color:#FDF9F7;">01</div>
              <div style="font-size:12px;letter-spacing:.2em;color:#E7CFC9;text-transform:uppercase;">{aud}</div>
              <div style="font-size:11px;color:rgba(253,249,247,0.55);">{footer_text}</div>
            </div>
          </div>

          <div style="flex:1;padding:54px 72px 36px 64px;display:flex;flex-direction:column;justify-content:space-between;">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E5D3CD;padding-bottom:14px;">
              <span style="font-size:11.5px;color:#C65D57;font-weight:800;letter-spacing:.22em;text-transform:uppercase;">A2 · {_esc(sig['name_zh'])}</span>
              {_palette_chip_bar('#F6ECE9', '#3E2620', '#C65D57', '60 / 30 / 10 · SALON LUXURY', '#7C625B', '#E5D3CD')}
            </div>

            <div>
              <h1 style="font-size:62px;font-weight:400;color:#38221D;font-family:{tk['head_font']};line-height:1.14;margin:0 0 22px;">{title}</h1>
              {f'<div style="font-size:19px;color:#6E514A;line-height:1.7;border-left:3px solid #C65D57;padding-left:18px;max-width:92%;margin-bottom:32px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px;padding-top:24px;border-top:1px solid #E5D3CD;">
                <div style="background:#FDF9F7;border:1px solid #E5D3CD;border-radius:12px;padding:18px;">
                  <div style="font-size:10.5px;color:#C65D57;font-weight:800;letter-spacing:.14em;">CHAPTER I</div>
                  <div style="font-size:24px;font-weight:700;color:#38221D;font-family:{tk['head_font']};margin-top:6px;">{v0}</div>
                  <div style="font-size:12px;color:#7C625B;margin-top:4px;">{l0}</div>
                </div>
                <div style="background:#FDF9F7;border:1px solid #E5D3CD;border-radius:12px;padding:18px;">
                  <div style="font-size:10.5px;color:#3E2620;font-weight:800;letter-spacing:.14em;">CHAPTER II</div>
                  <div style="font-size:24px;font-weight:700;color:#38221D;font-family:{tk['head_font']};margin-top:6px;">{v1}</div>
                  <div style="font-size:12px;color:#7C625B;margin-top:4px;">{l1}</div>
                </div>
                <div style="background:#FDF9F7;border:1px solid #E5D3CD;border-radius:12px;padding:18px;">
                  <div style="font-size:10.5px;color:#C65D57;font-weight:800;letter-spacing:.14em;">CHAPTER III</div>
                  <div style="font-size:24px;font-weight:700;color:#C65D57;font-family:{tk['head_font']};margin-top:6px;">{v2}</div>
                  <div style="font-size:12px;color:#7C625B;margin-top:4px;">{l2}</div>
                </div>
              </div>
            </div>

            <div style="display:flex;justify-content:space-between;font-size:12px;color:#7C625B;border-top:1px solid #E5D3CD;padding-top:12px;">
              <span>PARISIAN SALON MONOGRAPH</span><span style="color:#C65D57;font-weight:700;">01 / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # A3: Vintage Burgundy & Icy Mint (60% Cream / 30% Burgundy / 10% Icy Mint Cold-Warm Pop!)
    if style_id == "vintage_burgundy_mint":
        return f"""
        <div style="width:100%;height:100%;background:#FAF5EC;color:#38121B;font-family:{tk['font']};display:flex;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="width:42%;background:linear-gradient(160deg,#6B1D2F 0%,#48101E 100%);color:#FAF5EC;padding:52px 48px 36px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
            <div style="position:absolute;top:0;right:0;bottom:0;width:8px;background:#2DD4BF;"></div>
            <div>
              <span style="display:inline-block;padding:5px 14px;border-radius:20px;background:rgba(45,212,191,0.18);border:1px solid #2DD4BF;color:#2DD4BF;font-size:11.5px;font-weight:800;letter-spacing:.16em;">{eyebrow or _esc(sig['en_tag'])}</span>
              <div style="font-size:14px;color:rgba(250,245,236,0.82);margin-top:20px;line-height:1.7;">
                {_esc(pres.purpose or subtitle or '以浓郁勃艮第酒红定调稳重质感，切入 10% 冰川薄荷青破局冷暖视觉张力。')}
              </div>
            </div>

            <div style="background:rgba(0,0,0,0.22);border:1px solid rgba(45,212,191,0.35);border-radius:12px;padding:22px;">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
                <span style="font-size:11px;font-weight:800;color:#2DD4BF;letter-spacing:.16em;">{kpi_title}</span>
                <span style="width:8px;height:8px;border-radius:50%;background:#2DD4BF;box-shadow:0 0 10px #2DD4BF;"></span>
              </div>
              <div style="font-size:48px;font-weight:700;color:#2DD4BF;font-family:{tk['head_font']};line-height:1.05;">{v0}</div>
              <div style="font-size:12.5px;color:#E8D5D9;margin-top:6px;">{l0} · {d0}</div>
            </div>

            <div style="font-size:12px;color:rgba(250,245,236,0.65);border-top:1px solid rgba(255,255,255,0.14);padding-top:12px;">
              {aud}
            </div>
          </div>

          <div style="flex:1;padding:54px 68px 36px 56px;display:flex;flex-direction:column;justify-content:space-between;">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid #6B1D2F;padding-bottom:14px;">
              <span style="font-size:12px;font-weight:800;color:#6B1D2F;letter-spacing:.18em;">A3 · {_esc(sig['name_zh'])}</span>
              {_palette_chip_bar('#FAF5EC', '#6B1D2F', '#2DD4BF', '60 / 30 / 10 · COLD-WARM POP', '#6B1D2F', '#DFCFC4')}
            </div>

            <div>
              <div style="display:inline-flex;align-items:center;gap:8px;margin-bottom:14px;">
                <span style="width:28px;height:3px;background:#0F9D8A;"></span>
                <span style="font-size:12px;font-weight:800;color:#0F9D8A;letter-spacing:.16em;text-transform:uppercase;">{_esc(sig['en_tag'])}</span>
              </div>
              <h1 style="font-size:62px;font-weight:700;color:#38121B;font-family:{tk['head_font']};line-height:1.12;margin:0 0 22px;">{title}</h1>
              {f'<div style="font-size:19px;color:#6E454E;line-height:1.68;margin-bottom:32px;max-width:92%;">{subtitle}</div>' if subtitle else ''}
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;">
                <div style="background:#FFFFFF;border:1px solid #E8DCD0;border-top:3px solid #6B1D2F;padding:16px 18px;border-radius:6px;">
                  <div style="font-size:26px;font-weight:800;color:#6B1D2F;font-family:{tk['head_font']};">{v1}</div>
                  <div style="font-size:12px;color:#7C545E;margin-top:4px;">{l1}</div>
                </div>
                <div style="background:#FFFFFF;border:1px solid #E8DCD0;border-top:3px solid #0F9D8A;padding:16px 18px;border-radius:6px;">
                  <div style="font-size:26px;font-weight:800;color:#0F9D8A;font-family:{tk['head_font']};">{v2}</div>
                  <div style="font-size:12px;color:#7C545E;margin-top:4px;">{l2}</div>
                </div>
                <div style="background:#FFFFFF;border:1px solid #E8DCD0;border-top:3px solid #6B1D2F;padding:16px 18px;border-radius:6px;">
                  <div style="font-size:26px;font-weight:800;color:#38121B;font-family:{tk['head_font']};">{v3}</div>
                  <div style="font-size:12px;color:#7C545E;margin-top:4px;">{l3}</div>
                </div>
              </div>
            </div>

            <div style="display:flex;justify-content:space-between;font-size:12px;color:#7C545E;border-top:1px solid #E8DCD0;padding-top:12px;">
              <span>{footer_text}</span><span style="color:#0F9D8A;font-weight:800;">01 / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # A4: Forest Green + Sand Beige + Electric Purple ("Grow something slow" Awwwards layout)
    if style_id == "forest_cream_persimmon":
        return f"""
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 50% 18%, #346650 0%, #1E3D2F 54%, #12261D 100%);color:#F7F3EA;font-family:{tk['font']};padding:34px 56px 26px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;width:480px;height:480px;left:50%;top:12%;transform:translateX(-50%);border-radius:50%;background:radial-gradient(circle,rgba(139,107,255,0.18),transparent 70%);filter:blur(40px);pointer-events:none;"></div>

          <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;">
            <span style="font-size:13px;font-weight:800;letter-spacing:.14em;color:#EDE3CE;">✦ {eyebrow or _esc(sig['en_tag'])}</span>
            <div style="display:flex;gap:18px;padding:7px 22px;border-radius:24px;background:rgba(237,227,206,0.12);border:1px solid rgba(237,227,206,0.22);font-size:12px;color:#EDE3CE;font-weight:600;">
              {nav_spans}
            </div>
            {_palette_chip_bar('#1E3D2F', '#EDE3CE', '#8B6BFF', '60 / 30 / 10 · FOREST & PURPLE', '#EDE3CE', 'rgba(237,227,206,0.28)')}
          </div>

          <div style="text-align:center;position:relative;z-index:2;padding:12px 0;">
            <div style="display:inline-flex;align-items:center;gap:18px;">
              <span style="width:36px;height:36px;border-radius:50%;background:#8B6BFF;color:#FFFFFF;display:inline-flex;align-items:center;justify-content:center;font-size:16px;box-shadow:0 0 24px rgba(139,107,255,0.6);">✦</span>
              <h1 style="font-size:66px;font-weight:700;color:#F7F3EA;line-height:1.1;letter-spacing:-.025em;margin:0;">{title}</h1>
              <span style="width:46px;height:46px;border-radius:50%;background:#8B6BFF;color:#FFFFFF;display:inline-flex;align-items:center;justify-content:center;font-size:20px;box-shadow:0 0 28px rgba(139,107,255,0.65);">↗</span>
            </div>
            {f'<div style="font-size:19px;color:rgba(237,227,206,0.84);line-height:1.6;max-width:760px;margin:16px auto 20px;">{subtitle}</div>' if subtitle else ''}
            <div style="display:inline-flex;gap:12px;">
              <span style="padding:10px 24px;border-radius:24px;background:#8B6BFF;color:#FFFFFF;font-size:13.5px;font-weight:800;box-shadow:0 8px 24px rgba(139,107,255,0.45);">{cta_zh} · {total}P →</span>
              <span style="padding:10px 20px;border-radius:24px;background:rgba(237,227,206,0.14);border:1px solid rgba(237,227,206,0.3);color:#EDE3CE;font-size:13px;font-weight:700;">{aud}</span>
            </div>
          </div>

          <div style="display:grid;grid-template-columns:1fr 1.12fr 1fr;gap:22px;position:relative;z-index:2;align-items:stretch;">
            <div style="background:#EDE3CE;color:#182E24;border-radius:18px;padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 16px 36px rgba(0,0,0,0.25);">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
                <span style="font-size:11.5px;font-weight:800;color:#4A6256;">{kpi_title}</span>
                <span style="padding:2px 8px;border-radius:10px;background:rgba(139,107,255,0.18);color:#5B3AE0;font-size:10.5px;font-weight:800;">LIVE</span>
              </div>
              <div style="display:flex;flex-direction:column;gap:10px;">
                <div><div style="display:flex;justify-content:space-between;font-size:12px;font-weight:700;margin-bottom:4px;"><span>{l1}</span><span>{v1}</span></div><div style="height:6px;background:rgba(24,46,36,0.12);border-radius:3px;"><div style="width:94%;height:100%;background:#8B6BFF;border-radius:3px;"></div></div></div>
                <div><div style="display:flex;justify-content:space-between;font-size:12px;font-weight:700;margin-bottom:4px;"><span>{l2}</span><span>{v2}</span></div><div style="height:6px;background:rgba(24,46,36,0.12);border-radius:3px;"><div style="width:86%;height:100%;background:#1E3D2F;border-radius:3px;"></div></div></div>
              </div>
              <div style="font-size:11.5px;color:#4A6256;margin-top:10px;">{summary_line}</div>
            </div>

            <div style="background:linear-gradient(155deg,#8B6BFF 0%,#6B4CE6 100%);color:#FFFFFF;border-radius:20px;padding:20px 24px;text-align:center;box-shadow:0 20px 44px rgba(107,76,230,0.38);display:flex;flex-direction:column;justify-content:space-between;align-items:center;">
              <div style="font-size:11px;font-weight:800;letter-spacing:.16em;opacity:0.9;">HEADLINE // 10% PURPLE</div>
              <svg viewBox="0 0 180 96" style="width:170px;height:90px;display:block;" xmlns="http://www.w3.org/2000/svg">
                <path d="M 20 84 A 70 70 0 0 1 160 84" fill="none" stroke="rgba(255,255,255,0.25)" stroke-width="12" stroke-linecap="round"/>
                <path d="M 20 84 A 70 70 0 0 1 146 42" fill="none" stroke="#EDE3CE" stroke-width="12" stroke-linecap="round"/>
                <text x="90" y="76" fill="#FFFFFF" font-size="30" font-weight="900" text-anchor="middle">{v0}</text>
              </svg>
              <div style="font-size:12px;opacity:0.92;font-weight:600;">{l0} · {d0}</div>
            </div>

            <div style="background:#EDE3CE;color:#182E24;border-radius:18px;padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 16px 36px rgba(0,0,0,0.25);">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="font-size:11.5px;font-weight:800;color:#4A6256;">{chart_title}</span>
                <span style="font-size:13px;font-weight:900;color:#5B3AE0;">{v3}</span>
              </div>
              <svg viewBox="0 0 260 66" style="width:100%;height:66px;display:block;" xmlns="http://www.w3.org/2000/svg">
                <path d="M6,56 C52,52 96,38 144,30 C192,22 222,12 254,6" fill="none" stroke="#7C5CFF" stroke-width="3.2" stroke-linecap="round"/>
                <circle cx="254" cy="6" r="5" fill="#7C5CFF"/>
              </svg>
              <div style="font-size:11.5px;color:#4A6256;display:flex;justify-content:space-between;"><span>{footer_text}</span><span>01 / {total:02d}</span></div>
            </div>
          </div>
        </div>
        """

    # A5: Deep Navy + Cream + Coral Sunset Atmospheric Glow ("Weekends that feel like a month" Awwwards layout)
    if style_id == "charcoal_sand_klein":
        fluted = "background-image:repeating-linear-gradient(90deg,rgba(244,237,224,0.03) 0px,rgba(244,237,224,0.03) 2px,transparent 2px,transparent 14px);"
        return f"""
        <div style="width:100%;height:100%;background:#101E33;color:#F4EDE0;font-family:{tk['font']};padding:38px 60px 28px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;width:720px;height:520px;left:42%;top:58%;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,117,80,0.72) 0%,rgba(235,96,64,0.34) 36%,rgba(26,51,86,0.12) 68%,transparent 100%);filter:blur(32px);pointer-events:none;"></div>
          <div style="position:absolute;inset:0;{fluted}pointer-events:none;"></div>

          <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;">
            <span style="font-size:14px;font-weight:800;letter-spacing:.1em;color:#F4EDE0;">✦ {eyebrow or _esc(sig['en_tag'])}</span>
            <div style="display:flex;gap:18px;padding:7px 22px;border-radius:24px;background:rgba(16,30,51,0.62);border:1px solid rgba(244,237,224,0.22);backdrop-filter:blur(14px);font-size:12px;color:#F4EDE0;">
              {nav_spans}
            </div>
            {_palette_chip_bar('#12233B', '#F4EDE0', '#FF7550', '60 / 30 / 10 · CORAL GLOW', '#F4EDE0', 'rgba(244,237,224,0.28)')}
          </div>

          <div style="display:grid;grid-template-columns:1.22fr 0.78fr;gap:40px;align-items:end;flex:1;position:relative;z-index:2;padding-bottom:26px;">
            <div>
              <div style="font-size:12px;letter-spacing:.22em;color:#F4EDE0;opacity:0.82;text-transform:uppercase;margin-bottom:14px;">{aud}</div>
              <h1 style="font-size:66px;font-weight:400;color:#F4EDE0;font-family:{tk['head_font']};line-height:1.08;letter-spacing:-.02em;margin:0 0 20px;">{title}</h1>
              {f'<div style="font-size:19px;color:rgba(244,237,224,0.88);line-height:1.65;max-width:90%;margin-bottom:28px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:flex;gap:14px;align-items:center;">
                <span style="padding:11px 24px;border-radius:24px;background:#FF7550;color:#FFFFFF;font-size:13.5px;font-weight:800;box-shadow:0 10px 28px rgba(255,117,80,0.45);">{cta_zh} →</span>
                <span style="font-size:13px;color:#F4EDE0;opacity:0.85;">共 {total} 页 · {_esc(sig['name_zh'])}</span>
              </div>
            </div>

            <div style="background:rgba(14,27,46,0.72);backdrop-filter:blur(22px);border:1px solid rgba(244,237,224,0.24);border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;gap:16px;box-shadow:0 24px 54px rgba(0,0,0,0.4);">
              <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(244,237,224,0.16);padding-bottom:12px;">
                <span style="font-size:11.5px;letter-spacing:.16em;color:#FF9477;font-weight:800;">{kpi_title}</span>
                <span style="width:9px;height:9px;border-radius:50%;background:#FF7550;box-shadow:0 0 10px #FF7550;"></span>
              </div>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
                <div style="background:rgba(244,237,224,0.08);border-radius:14px;padding:16px;">
                  <div style="font-size:11px;color:#BAC6D8;">{l0}</div>
                  <div style="font-size:32px;font-weight:800;color:#F4EDE0;margin-top:4px;">{v0}</div>
                </div>
                <div style="background:rgba(244,237,224,0.08);border-radius:14px;padding:16px;">
                  <div style="font-size:11px;color:#BAC6D8;">{l1}</div>
                  <div style="font-size:32px;font-weight:800;color:#FF7550;margin-top:4px;">{v1}</div>
                </div>
              </div>
              <div style="background:#FF7550;color:#FFFFFF;border-radius:14px;padding:13px 18px;display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:800;">
                <span>{v2} {l2} · {v3} {l3}</span><span>↗</span>
              </div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;color:rgba(244,237,224,0.72);border-top:1px solid rgba(244,237,224,0.18);padding-top:12px;position:relative;z-index:2;">
            <span>{footer_text}</span><span style="color:#FF7550;font-weight:800;">01 / {total:02d}</span>
          </div>
        </div>
        """

    # A6: Bauhaus Primary Constructivism (60% Raw Canvas / 30% Black Grid / 10% Red+Blue+Yellow)
    if style_id == "bauhaus_primary":
        return f"""
        <div style="width:100%;height:100%;background:#F5F2E9;color:#111111;font-family:{tk['font']};padding:34px 48px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;">
          <div style="border:3px solid #111111;flex:1;display:flex;flex-direction:column;background:#F5F2E9;">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #111111;padding:12px 24px;background:#111111;color:#F5F2E9;">
              <div style="display:flex;align-items:center;gap:12px;">
                <span style="width:14px;height:14px;border-radius:50%;background:#E63926;display:inline-block;"></span>
                <span style="width:14px;height:14px;background:#1D4ED8;display:inline-block;"></span>
                <span style="width:14px;height:14px;background:#F4B400;display:inline-block;"></span>
                <span style="font-size:12px;font-weight:900;letter-spacing:.18em;margin-left:6px;">BAUHAUS // {eyebrow or aud}</span>
              </div>
              <span style="font-size:12px;font-weight:800;font-family:monospace;">60% CANVAS · 30% BLACK · 10% PRIMARY</span>
            </div>

            <div style="flex:1;display:grid;grid-template-columns:1.35fr 0.85fr;min-height:0;">
              <div style="padding:46px 52px;border-right:3px solid #111111;display:flex;flex-direction:column;justify-content:space-between;">
                <div style="font-size:13px;font-weight:900;letter-spacing:.2em;text-transform:uppercase;color:#E63926;">● {_esc(sig['en_tag'])}</div>
                <div>
                  <h1 style="font-size:64px;font-weight:900;color:#111111;line-height:1.06;letter-spacing:-.035em;margin:0 0 22px;">{title}</h1>
                  {f'<div style="font-size:19px;font-weight:600;color:#2E2D2A;line-height:1.6;max-width:92%;">{subtitle}</div>' if subtitle else ''}
                </div>
                <div style="display:flex;gap:14px;align-items:center;">
                  <span style="background:#111111;color:#F5F2E9;padding:8px 18px;font-size:12.5px;font-weight:900;letter-spacing:.12em;">{total:02d} SLIDES · {_esc(sig['name_zh'])}</span>
                  <span style="font-size:12.5px;font-weight:700;color:#4A4945;">{footer_text}</span>
                </div>
              </div>

              <div style="display:grid;grid-template-rows:1fr 1fr;min-height:0;">
                <div style="border-bottom:3px solid #111111;display:grid;grid-template-columns:1fr 1fr;">
                  <div style="border-right:3px solid #111111;display:flex;align-items:center;justify-content:center;padding:24px;background:#FFFFFF;">
                    <div style="width:150px;height:150px;border-radius:50%;background:#E63926;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#FFFFFF;border:3px solid #111111;text-align:center;padding:8px;">
                      <div style="font-size:28px;font-weight:900;line-height:1.05;">{v0}</div>
                      <div style="font-size:10.5px;font-weight:800;margin-top:4px;">{l0}</div>
                    </div>
                  </div>
                  <div style="background:#1D4ED8;color:#FFFFFF;padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="font-size:11px;font-weight:900;letter-spacing:.16em;">PRIMARY BLUE</div>
                    <div>
                      <div style="font-size:38px;font-weight:900;line-height:1;">{v1}</div>
                      <div style="font-size:12px;font-weight:700;margin-top:6px;">{l1}</div>
                    </div>
                  </div>
                </div>
                <div style="display:grid;grid-template-columns:0.75fr 1.25fr;">
                  <div style="background:#F4B400;border-right:3px solid #111111;padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="font-size:46px;font-weight:900;line-height:1;color:#111111;">A6</div>
                    <div style="font-size:11.5px;font-weight:900;color:#111111;">FORM FOLLOWS FUNCTION</div>
                  </div>
                  <div style="background:#FFFFFF;padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="font-size:11.5px;font-weight:900;letter-spacing:.12em;color:#4A4945;">{kpi_title}</div>
                    <div>
                      <div style="font-size:36px;font-weight:900;color:#111111;line-height:1;">{v2}</div>
                      <div style="font-size:12.5px;font-weight:700;color:#4A4945;margin-top:6px;">{l2}</div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        """

    # A7: Midnight Black + Pure White + Acid Lime Green ("Ship faster than your standup" Awwwards layout)
    if style_id == "nocturne_lavender_acid":
        return f"""
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 50% 92%, rgba(200,240,29,0.26) 0%, #10140E 42%, #070807 100%);color:#FFFFFF;font-family:{tk['font']};padding:34px 60px 24px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(255,255,255,0.12);padding-bottom:14px;position:relative;z-index:2;">
            <span style="font-size:13px;font-weight:800;letter-spacing:.14em;color:#FFFFFF;">◆ {eyebrow or _esc(sig['en_tag'])}</span>
            {_palette_chip_bar('#080A08', '#FFFFFF', '#C8F01D', '60 / 30 / 10 · MIDNIGHT LIME', '#D4DDD0', 'rgba(255,255,255,0.22)')}
            <span style="padding:5px 14px;border-radius:16px;background:#FFFFFF;color:#080A08;font-size:11.5px;font-weight:800;">01 / {total:02d}</span>
          </div>

          <div style="display:grid;grid-template-columns:0.36fr 1.28fr 0.36fr;align-items:center;gap:20px;position:relative;z-index:2;padding:10px 0;">
            <div style="display:flex;flex-direction:column;gap:26px;">
              <div><div style="font-size:30px;font-weight:700;color:#FFFFFF;font-family:{tk['head_font']};">{v0}</div><div style="font-size:11px;color:#9DA69B;">{l0}</div></div>
              <div><div style="font-size:30px;font-weight:700;color:#C8F01D;font-family:{tk['head_font']};">{v1}</div><div style="font-size:11px;color:#9DA69B;">{l1}</div></div>
            </div>

            <div style="text-align:center;">
              <h1 style="font-size:66px;font-weight:400;color:#FFFFFF;font-family:{tk['head_font']};line-height:1.1;letter-spacing:-.02em;margin:0 0 16px;">
                {title} <span style="font-style:italic;color:#C8F01D;">· 2026</span>
              </h1>
              {f'<div style="font-size:18px;color:#A9B2A7;line-height:1.6;max-width:640px;margin:0 auto 24px;">{subtitle}</div>' if subtitle else ''}
              <div style="display:inline-flex;gap:12px;">
                <span style="padding:11px 24px;border-radius:24px;background:#C8F01D;color:#080A08;font-size:13.5px;font-weight:900;">{cta_en} →</span>
                <span style="padding:11px 22px;border-radius:24px;background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.2);color:#FFFFFF;font-size:13px;font-weight:600;">{total} Slides · {_esc(sig['name_zh'])}</span>
              </div>
            </div>

            <div style="display:flex;flex-direction:column;gap:26px;text-align:right;">
              <div><div style="font-size:30px;font-weight:700;color:#FFFFFF;font-family:{tk['head_font']};">{v2}</div><div style="font-size:11px;color:#9DA69B;">{l2}</div></div>
              <div><div style="font-size:30px;font-weight:700;color:#FFFFFF;font-family:{tk['head_font']};">{v3}</div><div style="font-size:11px;color:#9DA69B;">{l3}</div></div>
            </div>
          </div>

          <div style="display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:18px;position:relative;z-index:2;">
            <div style="background:rgba(16,20,15,0.88);border:1px solid rgba(255,255,255,0.14);border-radius:16px;padding:18px 20px;">
              <div style="display:flex;justify-content:space-between;font-size:11px;color:#9DA69B;margin-bottom:10px;"><span>OPENING CHAPTER</span><span style="color:#C8F01D;font-weight:800;">● LIVE</span></div>
              <div style="font-size:14px;font-weight:700;margin-bottom:6px;overflow-wrap:anywhere;">{ch0}</div>
              <div style="height:5px;background:rgba(255,255,255,0.1);border-radius:3px;"><div style="width:86%;height:100%;background:#C8F01D;border-radius:3px;"></div></div>
            </div>
            <div style="background:rgba(16,20,15,0.92);border:1px solid rgba(200,240,29,0.34);border-radius:16px;padding:18px 22px;display:flex;align-items:center;justify-content:space-between;gap:16px;">
              <div>
                <div style="font-size:11px;color:#C8F01D;font-weight:800;letter-spacing:.12em;">{chart_title}</div>
                <div style="font-size:36px;font-weight:700;font-family:{tk['head_font']};line-height:1;margin-top:6px;">{v0}</div>
              </div>
              <svg viewBox="0 0 180 56" style="width:165px;height:56px;" xmlns="http://www.w3.org/2000/svg">
                <path d="M4,48 L44,38 L86,42 L128,18 L174,8" fill="none" stroke="#C8F01D" stroke-width="2.8" stroke-linecap="round"/>
                <circle cx="174" cy="8" r="4.5" fill="#C8F01D"/>
              </svg>
            </div>
            <div style="background:rgba(16,20,15,0.88);border:1px solid rgba(255,255,255,0.14);border-radius:16px;padding:18px 20px;display:flex;flex-direction:column;justify-content:space-between;">
              <div style="font-size:11px;color:#9DA69B;">{kpi_title}</div>
              <div style="font-size:22px;font-weight:800;color:#C8F01D;">{v1} · {l1}</div>
              <div style="font-size:11px;color:#7D867B;">{footer_text}</div>
            </div>
          </div>
        </div>
        """

    # A8: Hot Rose Pink + Butter Cream Yellow + Deep Royal Blue ("OUTLOUD" poster screenshot)
    if style_id == "dopamine_coral_cobalt":
        return f"""
        <div style="width:100%;height:100%;background:#FE507F;color:#FEF3CF;font-family:{tk['font']};padding:34px 54px 28px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(254,243,207,0.45);padding-bottom:12px;">
            <span style="font-size:15px;font-weight:900;letter-spacing:.08em;color:#FEF3CF;">{eyebrow or _esc(sig['en_tag'])}</span>
            {_palette_chip_bar('#FE507F', '#FEF3CF', '#003BA8', '60 / 30 / 10 · ROSE × ROYAL BLUE', '#FEF3CF', 'rgba(254,243,207,0.5)')}
            <span style="padding:6px 16px;background:#FEF3CF;color:#003BA8;font-size:12px;font-weight:900;border:2px solid #003BA8;">EDITION 01 / {total:02d}</span>
          </div>

          <div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:12px 0;">
            <h1 style="font-size:80px;font-weight:900;color:#FEF3CF;font-family:{tk['head_font']};line-height:1.02;letter-spacing:-.04em;margin:0 0 24px;text-shadow:5px 5px 0 #003BA8;">{title}</h1>

            <div style="display:grid;grid-template-columns:1.15fr 0.85fr;gap:28px;align-items:stretch;">
              <div style="background:#FEF3CF;color:#141B3A;border:3px solid #003BA8;box-shadow:8px 8px 0 #003BA8;padding:26px 30px;display:flex;flex-direction:column;justify-content:space-between;">
                <div style="font-size:12px;font-weight:900;color:#003BA8;letter-spacing:.16em;margin-bottom:8px;">● {_esc(sig['name_zh'])} · STANDOUT EDITION</div>
                <div style="font-size:20px;font-weight:800;color:#141B3A;line-height:1.55;">{subtitle or '高能电光玫红配奶油黄，用 10% 深宝蓝镇住全场视觉焦点。'}</div>
                <div style="display:flex;gap:12px;margin-top:18px;">
                  <span style="padding:7px 16px;background:#003BA8;color:#FEF3CF;font-size:12.5px;font-weight:900;">{cta_zh}</span>
                  <span style="padding:7px 16px;border:2px solid #003BA8;color:#003BA8;font-size:12.5px;font-weight:900;">{total} SLIDES</span>
                </div>
              </div>

              <div style="background:#003BA8;color:#FEF3CF;border:3px solid #FEF3CF;padding:28px 30px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <span style="font-size:11.5px;font-weight:900;letter-spacing:.18em;color:#FE507F;">{kpi_title}</span>
                  <span style="width:28px;height:28px;border-radius:50%;background:#FEF3CF;color:#003BA8;display:flex;align-items:center;justify-content:center;font-weight:900;">★</span>
                </div>
                <div style="font-size:58px;font-weight:900;line-height:1;letter-spacing:-.03em;margin:10px 0;">{v0}</div>
                <div style="display:flex;justify-content:space-between;border-top:1.5px solid rgba(254,243,207,0.3);padding-top:12px;font-size:13px;font-weight:700;">
                  <span>{l0}</span>
                  <span style="color:#FE507F;">{v1} · {l1}</span>
                </div>
              </div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:800;color:#FEF3CF;border-top:2px solid rgba(254,243,207,0.45);padding-top:10px;">
            <span>{footer_text}</span><span>ROSE · CREAM · ROYAL BLUE · A8</span>
          </div>
        </div>
        """

    # A9: Emerald Green + Ivory Cream + Vermilion Red ("BOLD NOVA SANS" tomato-pop poster screenshot)
    if style_id == "emerald_ivory_vermilion":
        return f"""
        <div style="width:100%;height:100%;background:#018D4E;color:#F5F2E5;font-family:{tk['font']};padding:36px 56px 28px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid rgba(245,242,229,0.35);padding-bottom:12px;">
            <span style="font-size:12px;font-weight:900;letter-spacing:.22em;color:#F5F2E5;">BOLD EDITORIAL // {eyebrow or _esc(sig['en_tag'])}</span>
            {_palette_chip_bar('#018D4E', '#F5F2E5', '#F23005', '60 / 30 / 10 · EMERALD & VERMILION', '#F5F2E5', 'rgba(245,242,229,0.4)')}
          </div>

          <div style="flex:1;display:grid;grid-template-columns:1.3fr 0.7fr;gap:36px;align-items:center;position:relative;">
            <div style="position:relative;">
              <div style="position:absolute;top:-22px;right:18px;width:116px;height:116px;border-radius:50%;background:radial-gradient(circle at 35% 30%, #FF5722 0%, #F23005 68%, #B81D00 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#F5F2E5;box-shadow:0 16px 34px rgba(0,0,0,0.28);transform:rotate(-8deg);z-index:3;">
                <span style="font-size:24px;font-weight:900;line-height:1;">{v1}</span>
                <span style="font-size:9.5px;font-weight:800;letter-spacing:.1em;margin-top:3px;">{_esc(sig['name_zh'])}</span>
              </div>
              <h1 style="font-size:74px;font-weight:900;color:#F5F2E5;font-family:{tk['head_font']};line-height:1.02;letter-spacing:-.035em;margin:0 0 24px;position:relative;z-index:2;max-width:88%;">{title}</h1>
              {f'<div style="font-size:20px;color:rgba(245,242,229,0.92);line-height:1.62;max-width:90%;font-weight:600;">{subtitle}</div>' if subtitle else ''}
            </div>

            <div style="background:#F5F2E5;color:#0D3321;border-radius:18px;padding:32px;display:flex;flex-direction:column;justify-content:space-between;gap:20px;box-shadow:0 22px 48px rgba(0,40,20,0.28);position:relative;">
              <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0D3321;padding-bottom:12px;">
                <span style="font-size:12px;font-weight:900;letter-spacing:.16em;color:#018D4E;">{kpi_title}</span>
                <span style="width:14px;height:14px;border-radius:50%;background:#F23005;"></span>
              </div>
              <div>
                <div style="font-size:12px;font-weight:800;color:#3E6351;">{l0}</div>
                <div style="font-size:48px;font-weight:900;color:#F23005;line-height:1.05;margin-top:4px;">{v0}</div>
              </div>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;border-top:1.5px solid #D5CEBA;padding-top:14px;">
                <div><div style="font-size:22px;font-weight:900;color:#0D3321;">{v2}</div><div style="font-size:11px;color:#3E6351;font-weight:700;">{l2}</div></div>
                <div><div style="font-size:22px;font-weight:900;color:#018D4E;">{v3}</div><div style="font-size:11px;color:#3E6351;font-weight:700;">{l3}</div></div>
              </div>
            </div>
          </div>

          <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:rgba(245,242,229,0.85);border-top:1.5px solid rgba(245,242,229,0.35);padding-top:10px;">
            <span>{footer_text}</span><span style="background:#F23005;color:#F5F2E5;padding:2px 12px;border-radius:12px;font-weight:900;">01 / {total:02d}</span>
          </div>
        </div>
        """

    # A10: Electric Cobalt Blue + Pure White + Acid Lime Green ("#CLUB SOCIALFI" poster screenshot)
    grid_line = "background-image:linear-gradient(rgba(255,255,255,0.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.08) 1px,transparent 1px);background-size:48px 48px;"
    return f"""
    <div style="width:100%;height:100%;background:#003EE6;{grid_line}color:#FFFFFF;font-family:{tk['font']};padding:34px 54px 28px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
      <div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;">
        <div style="display:inline-flex;align-items:center;gap:8px;padding:6px 16px;border-radius:24px;background:#FFFFFF;color:#003EE6;font-size:12px;font-weight:900;">
          <span style="width:10px;height:10px;border-radius:50%;background:#C6F000;"></span>
          <span># {eyebrow or _esc(sig['en_tag'])}</span>
        </div>
        {_palette_chip_bar('#003EE6', '#FFFFFF', '#C6F000', '60 / 30 / 10 · COBALT & LIME', '#FFFFFF', 'rgba(255,255,255,0.38)')}
        <span style="padding:7px 18px;border-radius:24px;border:1.5px solid #FFFFFF;font-size:12px;font-weight:800;">01 / {total:02d}</span>
      </div>

      <div style="flex:1;display:grid;grid-template-columns:1.25fr 0.75fr;gap:34px;align-items:center;position:relative;z-index:2;">
        <div>
          <div style="display:inline-flex;align-items:center;gap:10px;margin-bottom:14px;">
            <span style="font-size:52px;font-weight:900;color:#C6F000;line-height:1;">#</span>
            <span style="padding:5px 14px;border-radius:20px;background:#C6F000;color:#091A52;font-size:12px;font-weight:900;letter-spacing:.1em;">{_esc(sig['name_zh'])} · ACID LIME</span>
          </div>
          <h1 style="font-size:74px;font-weight:900;color:#FFFFFF;font-family:{tk['head_font']};line-height:1.0;letter-spacing:-.04em;margin:0 0 22px;">{title}</h1>
          {f'<div style="font-size:19px;color:rgba(255,255,255,0.9);line-height:1.62;max-width:92%;margin-bottom:26px;">{subtitle}</div>' if subtitle else ''}
          <div style="display:flex;gap:12px;align-items:center;">
            <span style="padding:11px 24px;border-radius:28px;background:#C6F000;color:#091A52;font-size:14px;font-weight:900;">{cta_en} · {total}P ↗</span>
            <span style="padding:11px 20px;border-radius:28px;background:rgba(255,255,255,0.14);border:1px solid rgba(255,255,255,0.35);font-size:13px;font-weight:700;">{aud}</span>
          </div>
        </div>

        <div style="position:relative;display:flex;flex-direction:column;gap:18px;">
          <div style="background:#FFFFFF;color:#091A52;border-radius:22px;padding:26px 28px;box-shadow:0 22px 48px rgba(0,22,92,0.38);transform:rotate(-1.5deg);">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
              <span style="padding:3px 10px;border-radius:12px;background:#003EE6;color:#FFFFFF;font-size:11px;font-weight:800;">{kpi_title}</span>
              <span style="font-size:20px;font-weight:900;color:#003EE6;">↗</span>
            </div>
            <div style="font-size:50px;font-weight:900;color:#003EE6;line-height:1;">{v2 if sig['scenario_id']=='pitch_deck' else v0}</div>
            <div style="font-size:13px;font-weight:700;color:#4A5D96;margin-top:6px;">{summary_line}</div>
          </div>

          <div style="display:flex;justify-content:space-between;align-items:center;gap:14px;">
            <div style="flex:1;background:rgba(255,255,255,0.14);border:1.5px solid rgba(255,255,255,0.35);border-radius:18px;padding:18px 20px;">
              <div style="font-size:26px;font-weight:900;color:#FFFFFF;">{v1}</div>
              <div style="font-size:11.5px;opacity:0.85;">{l1}</div>
            </div>
            <div style="width:94px;height:94px;border-radius:50%;background:#C6F000;color:#091A52;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;box-shadow:0 12px 26px rgba(0,0,0,0.24);transform:rotate(8deg);flex-shrink:0;">
              <span style="font-size:20px;line-height:1;">A10</span>
              <span style="font-size:9.5px;letter-spacing:.08em;margin-top:2px;">GO LIVE!</span>
            </div>
          </div>
        </div>
      </div>

      <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:rgba(255,255,255,0.82);border-top:1px solid rgba(255,255,255,0.28);padding-top:10px;position:relative;z-index:2;">
        <span>{footer_text}</span><span style="color:#C6F000;font-weight:900;">COBALT · WHITE · ACID LIME</span>
      </div>
    </div>
    """


def render_aesthetic_inner(
    style_id: str,
    idx: int,
    total: int,
    pres: Presentation,
    s: Slide,
    stage_html: str,
    badge_txt: str,
) -> str:
    """Renders the bespoke 60-30-10 outer architectural shell for A1-A10 inner pages."""
    tk = AESTHETIC_TOKENS[style_id]
    title = _esc(s.title)
    footer_text = "演示示例 · 内容与数据为虚构占位" if pres.is_demo else _esc(s.footer or "")

    # A1: Japanese 35mm Film Frame Shell (Warm Film Paper + Fuji Slate-Teal Border + Sunset Amber Badge)
    if style_id == "nordic_glacier":
        return f"""
        <div style="width:100%;height:100%;background:#F2EFE8;color:#1F343D;font-family:{tk['font']};padding:20px 28px;box-sizing:border-box;">
          <div style="width:100%;height:100%;background:#FAF8F4;border:1.5px solid #2B5260;padding:30px 56px 22px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;position:relative;">
            <div style="position:absolute;top:0;left:0;right:0;height:5px;background:linear-gradient(90deg,#2B5260 76%,#DF7432 76%);"></div>
            <div style="flex-shrink:0;margin-bottom:14px;">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
                <div style="display:flex;align-items:center;gap:10px;">
                  <span style="padding:3px 10px;background:#DF7432;color:#FAF8F4;font-size:11px;font-weight:800;font-family:monospace;letter-spacing:.12em;">FRAME 0{idx+1}</span>
                  <span style="font-size:11.5px;font-weight:800;color:#2B5260;letter-spacing:.16em;text-transform:uppercase;">{badge_txt}</span>
                </div>
                <span style="font-size:11.5px;font-family:monospace;color:#5E737C;">FUJI 400 // {_esc(pres.title)}</span>
              </div>
              <h2 style="font-size:36px;font-weight:500;color:#1F343D;font-family:{tk['head_font']};margin:0;line-height:1.18;">{title}</h2>
            </div>
            <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;">{stage_html}</div>
            <div style="display:flex;justify-content:space-between;font-size:11.5px;font-family:monospace;color:#5E737C;border-top:1px solid #DDD6C8;padding-top:10px;margin-top:12px;flex-shrink:0;">
              <span>{footer_text}</span><span style="color:#DF7432;font-weight:800;">EXP {idx+1:02d} / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # A2: Parisian Espresso Sidebar + Dusty Rose Alabaster Stage
    if style_id == "morandi_oatmeal":
        return f"""
        <div style="width:100%;height:100%;background:#F6ECE9;color:#38221D;font-family:{tk['font']};display:flex;box-sizing:border-box;">
          <div style="width:20%;background:#3E2620;color:#FDF9F7;padding:42px 26px 28px 34px;display:flex;flex-direction:column;justify-content:space-between;flex-shrink:0;position:relative;">
            <div style="position:absolute;top:0;right:0;width:5px;height:100%;background:linear-gradient(180deg,#C65D57 22%,transparent 22%);"></div>
            <div>
              <div style="font-size:10.5px;letter-spacing:.22em;color:#E7CFC9;font-weight:700;margin-bottom:8px;">SALON</div>
              <div style="font-size:60px;font-weight:400;font-style:italic;font-family:{tk['head_font']};line-height:1;color:#FDF9F7;">0{idx+1}</div>
              <div style="width:32px;height:2px;background:#C65D57;margin:16px 0;"></div>
              <div style="font-size:13px;font-weight:700;color:#FDF9F7;line-height:1.55;">{_esc(pres.title)}</div>
              <div style="font-size:11px;color:rgba(253,249,247,0.68);margin-top:8px;">60% Blush · 30% Espresso · 10% Rose Clay</div>
            </div>
            <div>
              <div style="display:inline-block;padding:4px 10px;background:#C65D57;color:#FDF9F7;font-size:11px;font-weight:800;letter-spacing:.12em;margin-bottom:10px;">A2 · PARISIAN</div>
              <div style="font-size:11px;color:#E7CFC9;">PLATE {idx+1:02d} / {total:02d}</div>
            </div>
          </div>
          <div style="flex:1;padding:38px 60px 26px 46px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
            <div style="flex-shrink:0;margin-bottom:14px;">
              <div style="font-size:11px;font-weight:800;color:#C65D57;letter-spacing:.2em;text-transform:uppercase;margin-bottom:6px;">{badge_txt}</div>
              <h2 style="font-size:36px;font-weight:400;color:#38221D;font-family:{tk['head_font']};margin:0;line-height:1.18;">{title}</h2>
            </div>
            <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;">{stage_html}</div>
            <div style="display:flex;justify-content:space-between;font-size:12px;color:#7C625B;border-top:1px solid #E5D3CD;padding-top:10px;margin-top:12px;flex-shrink:0;">
              <span>{footer_text}</span><span style="color:#C65D57;font-weight:700;">{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
        </div>
        """

    # A3: Burgundy Banner Sliced by 10% Icy Mint Ribbon + Warm Cream Canvas
    if style_id == "vintage_burgundy_mint":
        return f"""
        <div style="width:100%;height:100%;background:#FAF5EC;color:#38121B;font-family:{tk['font']};display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;">
          <div style="background:linear-gradient(90deg,#6B1D2F 0%,#4F1221 100%);padding:22px 72px;color:#FAF5EC;display:flex;justify-content:space-between;align-items:center;border-bottom:4px solid #2DD4BF;flex-shrink:0;">
            <div>
              <div style="font-size:11.5px;font-weight:800;letter-spacing:.18em;color:#2DD4BF;margin-bottom:4px;">● {badge_txt}</div>
              <h2 style="font-size:34px;font-weight:700;margin:0;color:#FAF5EC;font-family:{tk['head_font']};">{title}</h2>
            </div>
            <div style="text-align:right;">
              <span style="padding:5px 14px;border-radius:20px;background:rgba(45,212,191,0.18);border:1px solid #2DD4BF;color:#2DD4BF;font-size:12px;font-weight:800;">{idx+1:02d} / {total:02d}</span>
              <div style="font-size:11px;color:#E8D5D9;margin-top:4px;">{_esc(pres.title)} · A3</div>
            </div>
          </div>
          <div style="flex:1;padding:22px 72px 0;display:flex;flex-direction:column;gap:15px;min-height:0;">{stage_html}</div>
          <div style="padding:10px 72px 22px;display:flex;justify-content:space-between;font-size:12px;color:#7C545E;border-top:1px solid #E8DCD0;margin-top:12px;flex-shrink:0;">
            <span>{footer_text}</span><span style="color:#0F9D8A;font-weight:800;">BURGUNDY × ICY MINT · {idx+1:02d}/{total:02d}</span>
          </div>
        </div>
        """

    # A4: Misty Forest Green + Sand Beige Cards + Electric Purple Glow ("Grow something slow")
    if style_id == "forest_cream_persimmon":
        return f"""
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 50% 0%,#2B5944 0%,#1E3D2F 56%,#132A20 100%);color:#EDE3CE;font-family:{tk['font']};padding:26px 46px 22px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;right:-60px;top:-60px;width:320px;height:320px;border-radius:50%;background:radial-gradient(circle,rgba(139,107,255,0.22) 0%,transparent 70%);pointer-events:none;"></div>
          <div style="display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:14px;flex-shrink:0;position:relative;z-index:2;">
            <div>
              <div style="display:inline-flex;align-items:center;gap:8px;margin-bottom:6px;">
                <span style="width:10px;height:10px;border-radius:50%;background:#8B6BFF;box-shadow:0 0 12px #8B6BFF;"></span>
                <span style="font-size:11.5px;font-weight:800;letter-spacing:.18em;color:#C4B5FF;text-transform:uppercase;">{badge_txt}</span>
              </div>
              <h2 style="font-size:35px;font-weight:800;color:#EDE3CE;font-family:{tk['head_font']};margin:0;line-height:1.15;">{title}</h2>
            </div>
            <div style="display:flex;align-items:center;gap:12px;">
              <span style="font-size:12px;color:rgba(237,227,206,0.75);">{_esc(pres.title)}</span>
              <span style="padding:5px 14px;border-radius:20px;background:#8B6BFF;color:#FFFFFF;font-size:12px;font-weight:800;box-shadow:0 4px 14px rgba(139,107,255,0.45);">{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
          <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;color:#182E24;position:relative;z-index:2;">{stage_html}</div>
          <div style="display:flex;justify-content:space-between;font-size:11.5px;color:rgba(237,227,206,0.72);border-top:1px solid rgba(237,227,206,0.18);padding-top:10px;margin-top:12px;flex-shrink:0;position:relative;z-index:2;">
            <span>{footer_text}</span><span style="color:#B49EFF;font-weight:800;">FOREST · SAND · ELECTRIC PURPLE · A4</span>
          </div>
        </div>
        """

    # A5: Deep Navy + Cream + Warm Coral Sunset Glow ("Weekends that feel like a month")
    if style_id == "charcoal_sand_klein":
        return f"""
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 52% 84%,rgba(255,117,80,0.40) 0%,rgba(22,42,72,0.92) 48%,#0E1B2E 100%);color:#F4EDE0;font-family:{tk['font']};padding:30px 56px 22px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0,transparent 78px,rgba(244,237,224,0.03) 78px,rgba(244,237,224,0.03) 80px);pointer-events:none;"></div>
          <div style="display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:14px;border-bottom:1px solid rgba(244,237,224,0.16);margin-bottom:16px;flex-shrink:0;position:relative;z-index:2;">
            <div>
              <div style="display:inline-flex;align-items:center;gap:8px;margin-bottom:6px;">
                <span style="width:9px;height:9px;border-radius:50%;background:#FF7550;box-shadow:0 0 10px #FF7550;"></span>
                <span style="font-size:11.5px;font-weight:800;letter-spacing:.18em;color:#FF9A7D;text-transform:uppercase;">{badge_txt}</span>
              </div>
              <h2 style="font-size:36px;font-weight:500;color:#F4EDE0;font-family:{tk['head_font']};margin:0;line-height:1.16;">{title}</h2>
            </div>
            <div style="display:flex;align-items:center;gap:12px;">
              <span style="font-size:12px;color:#BAC6D8;">{_esc(pres.title)} · A5</span>
              <span style="padding:5px 14px;border-radius:20px;background:#FF7550;color:#FFFFFF;font-size:12px;font-weight:800;">{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
          <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;position:relative;z-index:2;">{stage_html}</div>
          <div style="display:flex;justify-content:space-between;font-size:12px;color:#BAC6D8;border-top:1px solid rgba(244,237,224,0.15);padding-top:10px;margin-top:12px;flex-shrink:0;position:relative;z-index:2;">
            <span>{footer_text}</span><span style="color:#FF9A7D;font-weight:800;">NAVY · CREAM · CORAL SUNSET</span>
          </div>
        </div>
        """

    # A6: Bauhaus Primary Constructivist Frame
    if style_id == "bauhaus_primary":
        return f"""
        <div style="width:100%;height:100%;background:#F5F2E9;color:#111111;font-family:{tk['font']};padding:22px 34px;box-sizing:border-box;">
          <div style="width:100%;height:100%;border:3px solid #111111;padding:28px 46px 20px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;">
            <div style="flex-shrink:0;border-bottom:3px solid #111111;padding-bottom:10px;margin-bottom:14px;">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
                <div style="display:flex;align-items:center;gap:8px;">
                  <span style="width:11px;height:11px;border-radius:50%;background:#E63926;display:inline-block;"></span>
                  <span style="width:11px;height:11px;background:#1D4ED8;display:inline-block;"></span>
                  <span style="width:11px;height:11px;background:#F4B400;display:inline-block;"></span>
                  <span style="font-size:11.5px;font-weight:900;letter-spacing:.14em;margin-left:6px;text-transform:uppercase;">{badge_txt}</span>
                </div>
                <span style="background:#111111;color:#F5F2E9;padding:3px 10px;font-size:11.5px;font-weight:900;">BAUHAUS // {idx+1:02d}/{total:02d}</span>
              </div>
              <h2 style="font-size:36px;font-weight:900;color:#111111;margin:0;line-height:1.15;letter-spacing:-.02em;">{title}</h2>
            </div>
            <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;">{stage_html}</div>
            <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:800;color:#111111;border-top:2.5px solid #111111;padding-top:8px;margin-top:12px;flex-shrink:0;">
              <span>{footer_text}</span><span>{_esc(pres.title)} · A6</span>
            </div>
          </div>
        </div>
        """

    # A7: Midnight Black + Pure White + Acid Lime ("Ship faster than your standup")
    if style_id == "nocturne_lavender_acid":
        return f"""
        <div style="width:100%;height:100%;background:radial-gradient(ellipse at 50% 106%,rgba(200,240,29,0.22) 0%,#0B0E0A 44%,#060706 100%);color:#FFFFFF;font-family:{tk['font']};padding:32px 62px 22px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;top:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#FFFFFF 76%,#C8F01D 76%);"></div>
          <div style="flex-shrink:0;margin-bottom:16px;position:relative;z-index:2;">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
              <div style="display:flex;align-items:center;gap:10px;">
                <span style="padding:4px 12px;border-radius:20px;background:#C8F01D;color:#070807;font-size:11.5px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;">{badge_txt}</span>
                <span style="font-size:11.5px;font-family:monospace;color:#9DA69B;">VELOCITY // LIVE</span>
              </div>
              <span style="font-size:12px;font-family:monospace;color:#9DA69B;">{_esc(pres.title)} · <strong style="color:#C8F01D;">{idx+1:02d}/{total:02d}</strong></span>
            </div>
            <h2 style="font-size:38px;font-weight:500;color:#FFFFFF;font-family:{tk['head_font']};margin:0;line-height:1.15;">{title}</h2>
          </div>
          <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;position:relative;z-index:2;">{stage_html}</div>
          <div style="display:flex;justify-content:space-between;font-size:12px;font-family:monospace;color:#8E968C;border-top:1px solid rgba(255,255,255,0.12);padding-top:10px;margin-top:12px;flex-shrink:0;position:relative;z-index:2;">
            <span>{footer_text}</span><span style="color:#C8F01D;font-weight:800;">MIDNIGHT · WHITE · ACID LIME · A7</span>
          </div>
        </div>
        """

    # A8: Hot Rose Pink + Butter Cream + Deep Royal Blue ("OUTLOUD" poster)
    if style_id == "dopamine_coral_cobalt":
        return f"""
        <div style="width:100%;height:100%;background:#FE507F;color:#FEF3CF;font-family:{tk['font']};padding:26px 52px 20px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="position:absolute;top:0;left:0;right:0;height:8px;background:#003BA8;"></div>
          <div style="display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:12px;border-bottom:2.5px solid #003BA8;margin-bottom:14px;flex-shrink:0;">
            <div>
              <div style="display:inline-flex;align-items:center;gap:8px;margin-bottom:6px;">
                <span style="padding:3px 12px;background:#003BA8;color:#FEF3CF;font-size:11px;font-weight:900;letter-spacing:.14em;text-transform:uppercase;">{badge_txt}</span>
                <span style="font-size:11.5px;font-weight:900;color:#003BA8;letter-spacing:.12em;">OUTLOUD EDITION</span>
              </div>
              <h2 style="font-size:36px;font-weight:900;color:#FEF3CF;font-family:{tk['head_font']};margin:0;line-height:1.12;letter-spacing:-.02em;">{title}</h2>
            </div>
            <div style="display:flex;align-items:center;gap:10px;">
              <span style="font-size:12px;font-weight:800;color:#FEF3CF;">{_esc(pres.title)}</span>
              <span style="padding:4px 12px;background:#003BA8;color:#FEF3CF;font-size:12px;font-weight:900;">{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
          <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;color:#141B3A;">{stage_html}</div>
          <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:800;color:#FEF3CF;border-top:2px solid rgba(0,59,168,0.45);padding-top:9px;margin-top:12px;flex-shrink:0;">
            <span>{footer_text}</span><span style="background:#003BA8;color:#FEF3CF;padding:2px 10px;">ROSE · CREAM · ROYAL BLUE · A8</span>
          </div>
        </div>
        """

    # A9: Emerald Green + Ivory Cream Editorial Sheet + Vermilion Red ("BOLD NOVA SANS")
    if style_id == "emerald_ivory_vermilion":
        return f"""
        <div style="width:100%;height:100%;background:#018D4E;color:#F5F2E5;font-family:{tk['font']};padding:22px 42px 18px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
          <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:12px;flex-shrink:0;">
            <div>
              <div style="display:inline-flex;align-items:center;gap:8px;margin-bottom:5px;">
                <span style="width:12px;height:12px;border-radius:50%;background:#F23005;display:inline-block;"></span>
                <span style="padding:2px 10px;border-radius:14px;background:#F23005;color:#F5F2E5;font-size:11px;font-weight:900;letter-spacing:.14em;text-transform:uppercase;">{badge_txt}</span>
              </div>
              <h2 style="font-size:35px;font-weight:900;color:#F5F2E5;font-family:{tk['head_font']};margin:0;line-height:1.12;letter-spacing:-.02em;">{title}</h2>
            </div>
            <div style="display:flex;align-items:center;gap:10px;">
              <span style="font-size:12px;font-weight:700;color:rgba(245,242,229,0.88);">{_esc(pres.title)}</span>
              <span style="padding:4px 12px;border-radius:20px;background:#F23005;color:#F5F2E5;font-size:12px;font-weight:900;">{idx+1:02d} / {total:02d}</span>
            </div>
          </div>
          <div style="flex:1;background:#F5F2E5;color:#0D3321;border-radius:14px;padding:18px 30px;box-shadow:0 14px 30px rgba(0,38,18,0.22);display:flex;flex-direction:column;gap:14px;min-height:0;overflow:hidden;">
            {stage_html}
          </div>
          <div style="display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:rgba(245,242,229,0.88);padding-top:9px;margin-top:8px;flex-shrink:0;">
            <span>{footer_text}</span><span><span style="color:#F23005;background:#F5F2E5;padding:1px 8px;border-radius:10px;font-weight:900;">● EMERALD · IVORY · VERMILION · A9</span></span>
          </div>
        </div>
        """

    # A10: Electric Cobalt Blue + Pure White Cards + Acid Lime ("#CLUB SOCIALFI")
    return f"""
    <div style="width:100%;height:100%;background:#003EE6;color:#FFFFFF;font-family:{tk['font']};padding:26px 50px 20px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-sizing:border-box;">
      <div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.08) 1px,transparent 1px);background-size:48px 48px;pointer-events:none;"></div>
      <div style="display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:12px;border-bottom:1.5px solid rgba(255,255,255,0.28);margin-bottom:14px;flex-shrink:0;position:relative;z-index:2;">
        <div>
          <div style="display:inline-flex;align-items:center;gap:8px;margin-bottom:6px;">
            <span style="padding:3px 12px;border-radius:20px;background:#C6F000;color:#091A52;font-size:11.5px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;"># {badge_txt}</span>
            <span style="font-size:11.5px;font-weight:800;color:rgba(255,255,255,0.82);letter-spacing:.12em;">CLUB SOCIALFI SYSTEM</span>
          </div>
          <h2 style="font-size:36px;font-weight:900;color:#FFFFFF;font-family:{tk['head_font']};margin:0;line-height:1.12;letter-spacing:-.02em;">{title}</h2>
        </div>
        <div style="display:flex;align-items:center;gap:10px;">
          <span style="font-size:12px;font-weight:700;color:rgba(255,255,255,0.86);">{_esc(pres.title)}</span>
          <span style="padding:5px 14px;border-radius:20px;background:#C6F000;color:#091A52;font-size:12px;font-weight:900;">{idx+1:02d} / {total:02d}</span>
        </div>
      </div>
      <div style="flex:1;display:flex;flex-direction:column;gap:15px;min-height:0;color:#091A52;position:relative;z-index:2;">{stage_html}</div>
      <div style="display:flex;justify-content:space-between;font-size:11.5px;font-weight:700;color:rgba(255,255,255,0.85);border-top:1px solid rgba(255,255,255,0.26);padding-top:9px;margin-top:12px;flex-shrink:0;position:relative;z-index:2;">
        <span>{footer_text}</span><span style="color:#C6F000;font-weight:900;">COBALT · WHITE · ACID LIME · A10</span>
      </div>
    </div>
    """
