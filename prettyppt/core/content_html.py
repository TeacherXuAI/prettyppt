"""Artwork and typography for user briefs, isolated from the fictional showcase.

Use the same style tokens as the gallery. No scenario text, benchmarks, seals,
direction arrows or implied comparisons are added to the supplied material.
"""
from dataclasses import replace
from functools import lru_cache
from html import escape

from .layout import COVER_LAYOUTS, readable_color, units
from .planner import create_presentation
from ..data.showcase import showcase_brief


@lru_cache(maxsize=260)
def _reference(scenario_id, style_id):
    sample = showcase_brief(scenario_id, style_id)
    return create_presentation(sample) if sample else None


def is_showcase(deck):
    # is_demo is a disclosure, not permission to invent extra data. In
    # particular, a user can edit a .deck.json downloaded from the gallery.
    return deck.is_demo and deck == _reference(deck.scenario_id, deck.style_id)


# CSS art deliberately has no data axes, percentages, or status indicators.
# Photo treatments use the four packaged images via _style_asset_css.
COVER_ART = {
    "W1": "background:radial-gradient(ellipse at 50% 0%,#4685e3 0,#3473d255 40%,transparent 72%)",
    "W2": "background:repeating-linear-gradient(90deg,#c5a04933 0 1px,transparent 1px 45px),linear-gradient(145deg,#00204a,#00132c);border-right:8px solid #c5a049",
    "W3": "background:linear-gradient(135deg,#00d4ff,#635bff 55%,#301387);border-radius:42px;transform:rotate(-24deg) skew(12deg,4deg) scale(.68,.58);box-shadow:-45px 78px #685aff88,-90px 156px #00c8ff44,0 30px 120px #5747ff66",
    "W4": "box-shadow:inset -2px 0 #c0a16d",
    "W5": "background:radial-gradient(circle at 50% 48%,white 0 27%,transparent 27.2%),#e11d2e",
    "W6": "border-radius:50%;transform:scale(.8);background:linear-gradient(#ff4f00,#ff4f00) center 12%/13px 74px no-repeat,conic-gradient(#eee,#aab4c1,#fff,#9aa4b1,#eee,#7b899a,#eee);box-shadow:0 0 0 12px #303641,0 0 0 32px #b9bfc7,0 28px 68px #1c1e2477",
    "W7": "clip-path:polygon(28% 0,100% 0,100% 100%,0 100%);box-shadow:inset -22px 0 #d9ff00",
    "W8": "border-radius:50%;box-shadow:inset 0 0 65px #00e5c399,0 0 90px #00e5c34d",
    "C1": "background:linear-gradient(135deg,#3370ff,#1651db);border-radius:55% 12% 55% 12%;transform:rotate(-14deg) scale(.78);box-shadow:-45px 48px #14c9c9,34px -36px #c6d9ff",
    "C2": "background:repeating-radial-gradient(circle at 0% 100%,#ff5000 0 58px,transparent 59px 80px);border-radius:0 100% 0 0",
    "C3": "background:linear-gradient(12deg,#b81b1b11 0 15%,transparent 15%),linear-gradient(-10deg,#c59b271a 0 14%,transparent 14%)",
    "C4": "background:repeating-linear-gradient(105deg,#202328 0 28px,#4a6670 29px 44px,#efebe5 44px 46px);clip-path:polygon(16% 8%,100% 0,84% 92%,0 100%)",
    "C5": "background:linear-gradient(65deg,#4e7358 49.8%,#7d9865 50%);border-radius:100% 0;transform:scale(.78);box-shadow:55px 42px #dfddae",
    "C6": "background:linear-gradient(140deg,#39e687,#059669);border-radius:100% 100% 100% 20%;transform:scale(.80,.68);box-shadow:76px 71px #08684d",
    "C7": "background:repeating-radial-gradient(ellipse at center,transparent 0 15px,#d4af6a 16px 17px);opacity:.17;border-radius:50%",
    "C8": "border-radius:50%;outline:1px solid #b89b72;outline-offset:12px",
    "A1": "background:radial-gradient(circle at 72% 27%,#df7432 0 10%,transparent 10.2%),linear-gradient(152deg,transparent 0 53%,#385d64 53% 70%,#1f343d 70%),#c6d6cb;box-shadow:0 0 0 14px #fff,0 0 0 16px #2b5260;transform:rotate(4deg) scale(.86)",
    "A2": "background:repeating-radial-gradient(ellipse at 50% 70%,#3e2620 0 33px,#c65d5799 34px 35px)",
    "A3": "background:linear-gradient(125deg,#6b1d2f 60%,#2dd4bf 60% 75%,#6b1d2f 75%);border-radius:50% 50% 0 0;box-shadow:20px 18px #431429",
    "A4": "background:radial-gradient(ellipse at 62% 40%,#ede3ce,#a9a3ff 28%,#7c5cff 42%,#12271d 68%);border-radius:50% 12% 50% 12%;transform:rotate(10deg) scale(.86)",
    "A5": "background:radial-gradient(ellipse at 50% 100%,#ffbc84 0%,#ff7959 26%,#ff70401a 26.4%,transparent 70%)",
    "A6": "background:radial-gradient(circle at 25% 25%,#e63926 0 24%,transparent 24.2%),conic-gradient(#111 0 25%,#f4b400 25% 50%,#1d4ed8 50% 75%,transparent 75%);border:4px solid #111",
    "A7": "background:repeating-linear-gradient(115deg,#c8f01d 0 45px,transparent 46px 66px);clip-path:polygon(20% 0,100% 0,100% 100%,0 100%)",
    "A8": "border:78px solid #fef3cf;border-radius:50%;box-shadow:18px 24px #003ba8;transform:rotate(-25deg) scale(.95,.69)",
    "A9": "background:radial-gradient(circle,#f23005 0 20%,transparent 20.2%),repeating-conic-gradient(#f5f2e5 0 14deg,transparent 14deg 18deg);border-radius:50%;transform:scale(.94)",
    "A10": "border-radius:50%;border:60px solid #c6f000;transform:rotate(-36deg) scale(1,.52);box-shadow:0 -80px #fff,0 80px #6591ff",
}

CSS = """
.pp {position:relative;width:100%;height:100%;padding:50px 74px 38px;display:grid;
     grid-template-rows:auto minmax(0,1fr) auto;gap:26px;overflow-wrap:anywhere;
     font-family:var(--font);color:var(--ink);background:var(--bg);line-height:1.45}
.pp * {min-width:0;min-height:0}
.pp::before {content:"";position:absolute;inset:0 0 auto;height:7px;background:var(--stripe)}
.pp h1,.pp h2,.pp h3,.pp p {margin:0;white-space:pre-wrap}
.pp h1,.pp h2,.pp h3,.pp strong {font-family:var(--head);line-height:1.37}
.pp header {display:flex;align-items:center;gap:18px;font-size:18px;letter-spacing:.04em;min-height:30px}
.pp header:before {content:"";width:42px;height:6px;background:var(--mark);flex:none}
.pp footer {display:flex;justify-content:space-between;gap:16px;border-top:1px solid;padding-top:14px;
            font-size:16px;font-variant-numeric:tabular-nums;opacity:.82}
.pp footer span:last-child {flex:none;letter-spacing:.1em}
.pp-cover {display:grid;grid-template-columns:1.28fr 1fr;gap:48px;align-items:center}
.pp-headline {font-size:80px}
.pp-cover h1 {font-size:1em;letter-spacing:-.025em;text-wrap:balance}
.pp-cover p {font-size:.4em;line-height:1.5;margin-top:1em}
.pp-art {width:94%;aspect-ratio:1;justify-self:center}
.pp-fit {display:flex;flex-direction:column;justify-content:safe center;height:100%;white-space:pre-wrap}
.pp-fit>* {flex:none}
.pp-title {font-size:46px;height:auto;max-height:142px}
.pp-title h2 {font-size:1em}
.pp-content {display:grid;grid-template-rows:auto minmax(0,1fr);gap:31px}
.pp-panel {background:var(--panel);border:var(--edge);border-radius:var(--radius);
           box-shadow:var(--shadow);color:var(--body);padding:30px 34px}
.pp-grid {display:grid;gap:20px;grid-template-columns:repeat(var(--n),minmax(0,1fr));
          grid-auto-rows:minmax(0,1fr)}
.pp-grid.pp-matrix {grid-template-columns:1fr 1fr}
.pp-grid.pp-feature {grid-template-columns:.96fr 1.04fr;grid-template-rows:1fr 1fr}
.pp-feature>article:first-child {grid-row:span 2;background:var(--banner);color:var(--banner-ink)}
.pp-grid.pp-rows {grid-template-columns:1fr;gap:12px}
.pp-grid.pp-rows>article {padding:10px 24px}
.pp-rows .pp-fit {display:grid;grid-template-columns:1fr 1.7fr;gap:38px;align-items:center}
.pp-rows .pp-fit p {margin:0}
.pp-item {font-size:23px}
.pp-item h3 {font-size:1.33em}
.pp-item small {font-size:.77em;display:block;margin-bottom:.7em;letter-spacing:.05em}
.pp-item strong {display:block;font-size:1.45em;margin-top:.43em}
.pp-item p {margin:.67em 0 0}
.pp-metrics .pp-item strong {font-size:2.25em;margin:.19em 0}
.pp-metrics .pp-item small {margin:.35em 0 0;font-size:.88em}
.pp-metrics.pp-rows .pp-fit>div:last-child {display:grid;grid-template-columns:1fr 1.25fr;align-items:center;gap:0 22px}
.pp-metrics.pp-rows strong {grid-column:1;grid-row:1/3;margin:0}
.pp-metrics.pp-rows p,.pp-metrics.pp-rows small {grid-column:2;margin:0}
.pp-block {display:grid;gap:24px;grid-auto-rows:minmax(0,1fr)}
.pp-pair {grid-template-columns:1fr 1.26fr}
.pp-copy {border-left:6px solid var(--mark);padding:12px 28px;font-size:33px}
.pp-list {display:grid;gap:14px;grid-auto-rows:minmax(0,1fr)}
.pp-list article {padding:15px 26px;display:grid;grid-template-columns:64px 1fr;align-items:center}
.pp-list b {font-family:var(--head);font-size:27px;font-weight:600}
.pp-list .pp-fit {font-size:25px}
.pp table {width:100%;height:100%;table-layout:fixed;border-collapse:collapse;color:var(--body);
           background:var(--panel);white-space:pre-wrap}
.pp-table {font-size:22px}
.pp td,.pp th {text-align:left;padding:6px 12px;border-bottom:1px solid var(--rule)}
.pp th {background:var(--banner);color:var(--banner-ink);font-weight:700}
.pp img {display:block;width:100%;height:100%;object-fit:contain}
.pp-chart {display:flex;flex-direction:column;gap:10px;align-items:center;justify-content:center;
           font-size:22px;padding:15px 28px}
.pp-chart svg {flex:1}
.pp-swiss_modular .pp-panel {border:2px solid var(--body);border-top:12px solid var(--mark)}
.pp-swiss_modular h1,.pp-swiss_modular h2 {font-weight:900}
.pp-editorial_magazine .pp-item {border:0;border-top:1px solid;box-shadow:none}
.pp-editorial_magazine .pp-list article {border:0;border-bottom:1px solid;box-shadow:none}
.pp-editorial_magazine .pp-copy {font-family:var(--head);border-left-width:2px}
.pp-executive_consulting .pp-title {border-bottom:2px solid;padding-bottom:12px}
.pp-product_stream .pp-item {border-top:6px solid var(--mark)}
.pp-C3,.pp-C7,.pp-C8 {outline:4px double var(--mark);outline-offset:-24px}
.pp-C3::before,.pp-C7::before,.pp-C8::before {display:none}
.pp-W1 .pp-art,.pp-A5 .pp-art {align-self:center}
.pp-W3 {background:radial-gradient(ellipse at 83% 31%,#dbe3ff,transparent 57%),var(--bg)}
.pp-A6 {outline:3px solid #111;outline-offset:-20px}
.pp-A7 h1 {font-style:italic}
.pp-A8 h1 {color:#fef3cf;text-shadow:4px 5px #003ba8}
/* Covers. Full-bleed artwork sits behind the text layer. */
.pp-front {isolation:isolate}
.pp-front .pp-art {z-index:-1}
.pp-front .pp-cover {grid-template-rows:minmax(0,1fr)}
.pp-front .pp-headline {position:relative}
.pp-front .pp-headline:before {content:"";width:70px;height:5px;background:var(--mark);margin:0 0 25px}
.pp-front header:before {width:12px;height:12px;border-radius:50%}
.pp-front.pp-W1,.pp-front.pp-C3,.pp-front.pp-C7,.pp-front.pp-A5 {padding-inline:100px}
.pp-front:is(.pp-W1,.pp-C3,.pp-C7,.pp-A5) .pp-cover {display:block;text-align:center}
.pp-front:is(.pp-W1,.pp-C3,.pp-C7,.pp-A5) .pp-headline {align-items:center;padding-inline:76px}
.pp-front:is(.pp-W1,.pp-C3,.pp-C7,.pp-A5) .pp-headline:before {display:none}
.pp-front:is(.pp-W1,.pp-C3,.pp-C7,.pp-A5) header {justify-content:center}
.pp-front.pp-W1 .pp-art {position:absolute;inset:-78px 0 auto;width:100%;height:390px;aspect-ratio:auto}
.pp-W1 h1 {background:linear-gradient(178deg,#fff 40%,#a4adc0);background-clip:text;color:transparent}
.pp-W1 .pp-headline {font-size:94px}
.pp-W1 .pp-headline p {color:#bcccdc}
.pp-front:is(.pp-W2,.pp-W4,.pp-W5,.pp-A2) {padding-left:620px}
.pp-front:is(.pp-W2,.pp-W4,.pp-W5,.pp-W7,.pp-A2,.pp-A7) .pp-cover {display:block}
.pp-front:is(.pp-W2,.pp-W4,.pp-W5,.pp-W7,.pp-A2,.pp-A7) .pp-art {position:absolute;top:0;left:0;width:39%;height:100%;aspect-ratio:auto}
.pp-W2 .pp-headline:before {background:#ad832c}
.pp-W2 .pp-headline {font-size:74px}
.pp-W2 .pp-headline p {border-left:3px solid #b39348;padding-left:20px;color:#405476}
.pp-front.pp-W4 {padding-left:735px;background:#f6f2e9}
.pp-W4.pp-front .pp-art {width:46%}
.pp-W4 .pp-headline {font-size:76px}
.pp-W4 .pp-headline p {font-style:italic}
.pp-front.pp-W5 {padding-left:702px}
.pp-W5.pp-front .pp-art {width:44%}
.pp-W5 .pp-headline {font-size:100px}
.pp-W5 .pp-headline p {font-size:.32em}
.pp-W5.pp-front header {border-bottom:4px solid;padding-bottom:20px}
.pp-W6 .pp-cover {grid-template-columns:1fr 1.14fr}
.pp-W6 .pp-headline {align-self:end;padding-top:70px}
.pp-W6 header {font-family:monospace;letter-spacing:.18em}
.pp-W7.pp-front {padding-right:705px}
.pp-W7.pp-front .pp-art {left:auto;right:0;width:52%}
.pp-W7 .pp-headline {font-size:93px}
.pp-W7 .pp-headline h1 {color:#d9ff00}
.pp-W8.pp-front {background:radial-gradient(ellipse at 12% 65%,#0c5b65,#041a22 72%)}
.pp-W8 .pp-headline {padding:44px;max-height:500px;background:#a4f7ed15;border:1px solid #c8fcff44;
                     backdrop-filter:blur(24px);border-radius:38px;box-shadow:0 20px 48px #02081233;font-size:71px}
.pp-W8 .pp-cover {grid-template-columns:1.53fr 1fr}
.pp-W8 .pp-art {width:100%}
.pp-front:is(.pp-C1,.pp-C5,.pp-C8,.pp-A1,.pp-A9) .pp-cover {grid-template-columns:1fr 1.28fr}
.pp-front:is(.pp-C1,.pp-C5,.pp-C8,.pp-A1,.pp-A9) .pp-art {grid-area:1/1}
.pp-front.pp-C1 .pp-headline {background:white;border-radius:32px;box-shadow:0 15px 36px #14397710;
                              max-height:480px;padding:47px;font-size:68px}
.pp-C2.pp-front {background:linear-gradient(132deg,#fff9ee 0 64%,#ffdec6 64%)}
.pp-C2 .pp-headline {font-size:94px;padding-bottom:65px}
.pp-C2 .pp-headline h1 {color:#c13600}
.pp-C2 .pp-art {position:absolute;bottom:0;right:0;width:43%}
.pp-C2.pp-front footer {width:54%}
.pp-C2.pp-front .pp-headline {padding-right:26px}
.pp-C3.pp-front {outline:none;background:linear-gradient(#fffdf8 0 89%,#a21219 89%)}
.pp-C3.pp-front header {color:#a21219;border-bottom:8px double;padding:15px 0 24px;letter-spacing:.22em}
.pp-C3 .pp-headline h1 {color:#9e1414}
.pp-C3.pp-front footer {border:0;color:#fff;opacity:1}
.pp-C3.pp-front .pp-art {position:absolute;inset:0 0 11% 0;width:100%;height:auto;aspect-ratio:auto}
.pp-C4.pp-front {background:linear-gradient(90deg,#202328 0 56%,#efece6 56%);color:#fff}
.pp-C4.pp-front .pp-headline {font-size:78px}
.pp-C4.pp-front .pp-headline:before {background:#e15858}
.pp-C4.pp-front .pp-headline {padding-right:10px}
.pp-C4.pp-front footer {width:53%}
.pp-C4.pp-front header {width:53%}
.pp-C4.pp-front .pp-art {width:89%}
.pp-C5 .pp-headline {text-align:center;align-items:center;padding-top:58px}
.pp-C5 .pp-headline p {color:#4e7358}
.pp-C5.pp-front header {border-bottom:1px solid #4e7358;padding-bottom:18px}
.pp-C6.pp-front {background:linear-gradient(155deg,#e0fbea,#ffffff 60%)}
.pp-C6 .pp-headline {justify-content:safe end;padding-bottom:34px}
.pp-C6.pp-front .pp-art {width:86%;align-self:start}
.pp-C7.pp-front {outline-color:#937345}
.pp-C7 .pp-headline {color:#efd5a6;font-size:85px}
.pp-C7 .pp-headline p {color:#f3ecde}
.pp-C7.pp-front .pp-art {position:absolute;inset:35px auto auto 397px;width:646px;height:646px}
.pp-C8 .pp-headline {text-align:right;align-items:flex-end;padding-right:22px}
.pp-C8 .pp-headline:before {width:31px;height:36px;border:4px double #f5f0e4}
.pp-C8 header {justify-content:flex-end;color:#8a2828}
.pp-C8 .pp-art {width:103%}
.pp-A1.pp-front {background:linear-gradient(90deg,#2b5260 0 25%,#f2efe8 25%)}
.pp-A1.pp-front header,.pp-A1.pp-front footer {margin-left:47%}
.pp-A1.pp-front .pp-headline {padding-left:35px}
.pp-A1.pp-front .pp-art {width:104%}
.pp-A2.pp-front {padding-left:566px}
.pp-A2.pp-front .pp-art {width:35%}
.pp-A2.pp-front .pp-headline {font-size:88px}
.pp-A3.pp-front {background:linear-gradient(#6b1d2f 0 27%,#2dd4bf 27% 28%,#faf5ec 28%)}
.pp-A3.pp-front header {color:#faf5ec}
.pp-A3 .pp-headline {padding-top:110px;color:#6b1d2f}
.pp-A3 .pp-art {width:85%;align-self:end}
.pp-A4 .pp-headline {padding-bottom:56px}
.pp-A4 .pp-headline p {font-weight:500;color:#e1dbff}
.pp-A5.pp-front {background:radial-gradient(ellipse at 50% 110%,#bc593c,#182842 52%,#0e1b2e)}
.pp-A5.pp-front .pp-headline {padding-bottom:86px;font-size:85px}
.pp-A5.pp-front .pp-art {position:absolute;bottom:0;left:0;width:100%;height:35%;aspect-ratio:auto}
.pp-A6 .pp-cover {grid-template-columns:1fr 1fr;gap:30px}
.pp-A6 .pp-headline {border-top:7px solid;border-bottom:7px solid;padding-block:20px}
.pp-A6.pp-front .pp-headline:before {width:48%;height:20px}
.pp-A6 .pp-art {height:100%;width:100%;aspect-ratio:auto}
.pp-A7.pp-front {padding-right:470px}
.pp-A7.pp-front .pp-art {left:auto;right:0;width:32%}
.pp-A7.pp-front .pp-headline {font-size:108px}
.pp-A7 .pp-headline p {color:#c8f01d;font-size:.29em}
.pp-A8.pp-front {background:linear-gradient(168deg,#fe507f 0 79%,#003ba8 79%)}
.pp-A8 .pp-headline {font-size:94px;padding-bottom:75px}
.pp-A8 .pp-headline p {color:#141b3a;font-weight:600}
.pp-A8.pp-front footer {color:#fef3cf;background:#003ba8;padding-inline:18px;padding-bottom:10px;opacity:1}
.pp-A8 .pp-art {width:87%}
.pp-A9.pp-front {background:linear-gradient(90deg,#01874b 0 43%,#f5f2e5 43%);color:#0d3321}
.pp-A9 .pp-headline {color:#0d3321}
.pp-A9.pp-front .pp-headline:before {background:#f23005}
.pp-A9.pp-front header,.pp-A9.pp-front footer {margin-left:46%}
.pp-A9.pp-front .pp-art {width:90%}
.pp-A10.pp-front .pp-art {width:84%}
.pp-A10 .pp-headline {justify-content:safe start;padding-top:62px}
.pp-A10 .pp-headline p {color:#c6f000;font-weight:700}

/* Interior page families use the data fields as supplied. */
.pp-inside.pp-bento_grid .pp-pair {grid-template-columns:1.06fr 1fr}
.pp-bento_grid .pp-pair>.pp-copy {border:var(--edge);border-radius:var(--radius);background:var(--banner);color:var(--banner-ink);padding:36px}
.pp-bento_grid .pp-item small,.pp-bento_grid .pp-list b {color:var(--emphasis)}
.pp-feature>article:first-child small {color:inherit}
.pp-inside.pp-editorial_magazine .pp-list b {font-size:42px;font-style:italic;color:var(--emphasis)}
.pp-inside.pp-editorial_magazine .pp-pair>.pp-copy {border:0;border-right:1px solid;padding-right:40px}
.pp-inside.pp-editorial_magazine .pp-item,.pp-inside.pp-editorial_magazine .pp-list article {border-radius:0}
.pp-inside.pp-swiss_modular .pp-pair,.pp-inside.pp-product_stream .pp-pair {grid-template-columns:1fr;grid-template-rows:2fr 3fr}
.pp-inside.pp-swiss_modular .pp-list,.pp-inside.pp-product_stream .pp-list {grid-template-columns:repeat(var(--n),minmax(0,1fr))}
.pp-inside.pp-swiss_modular .pp-list article,.pp-inside.pp-product_stream .pp-list article {display:grid;grid-template-columns:auto;grid-template-rows:auto minmax(0,1fr)}
.pp-inside.pp-swiss_modular .pp-pair>.pp-copy {background:var(--banner);color:var(--banner-ink);border:0}
.pp-inside.pp-swiss_modular .pp-list b {font-size:40px;font-weight:900}
.pp-inside.pp-product_stream .pp-list b {font-size:20px;border-radius:24px;background:var(--mark);color:var(--number);padding:4px 14px;justify-self:start}
.pp-inside.pp-product_stream .pp-pair>.pp-copy {border:0;background:var(--panel);border-radius:var(--radius);color:var(--body)}
.pp-inside.pp-executive_consulting .pp-list article {border-left:5px solid var(--mark)}
.pp-inside.pp-executive_consulting .pp-pair>.pp-copy {border:0;background:var(--banner);color:var(--banner-ink)}
.pp-inside.pp-executive_consulting .pp-pair {grid-template-columns:.8fr 1.25fr}
.pp-inside.pp-executive_consulting .pp-item {border-radius:0}
.pp-inside:is(.pp-W4,.pp-W7,.pp-A2) {padding-left:327px}
.pp-inside:is(.pp-W4,.pp-W7,.pp-A2) header {position:absolute;left:0;top:0;width:270px;height:100%;padding:54px 30px;
                     flex-direction:column;align-items:flex-start;justify-content:flex-start;gap:22px;letter-spacing:0}
.pp-inside:is(.pp-W4,.pp-W7,.pp-A2) .pp-content {grid-row:1 / 3}
.pp-inside:is(.pp-W4,.pp-W7,.pp-A2) header:before {content:attr(data-page);font-family:var(--head);font-size:90px;font-weight:700;line-height:1;width:auto;height:auto;background:transparent}
.pp-inside.pp-W4 header {background:#eae2d5;color:#4d3722}
.pp-inside.pp-W7 header {background:#d9ff00;color:#0d0e11}
.pp-inside.pp-A2 header {background:#3e2620;color:#fff5f1}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) {padding-top:0;gap:0}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) header {padding-top:20px}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) header,.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) .pp-title {
    margin-inline:-74px;padding-inline:74px;background:var(--banner);color:var(--banner-ink)}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) .pp-title {padding-block:12px 22px;max-height:154px}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) .pp-content {margin-inline:-74px}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) .pp-content .pp-title {margin-inline:0}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) .pp-content>:last-child {margin-inline:74px;width:auto}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) .pp-content>img {width:calc(100% - 148px)}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) footer {margin-top:20px}
.pp-inside:is(.pp-W5,.pp-C2,.pp-A3) header:before {background:currentColor}
.pp-inside.pp-W8 {padding:53px 95px}
.pp-inside.pp-W8:after {content:"";border:1px solid #9feae855;position:absolute;inset:25px 45px;border-radius:32px;pointer-events:none}
.pp-inside.pp-C3 .pp-title {color:#ac1e19;text-align:center;border-bottom:6px double}
.pp-inside.pp-C8 {padding-right:114px}
.pp-inside.pp-C8 .pp-title {text-align:right}
.pp-inside.pp-C8 .pp-pair {grid-template-columns:1.25fr 1fr}
.pp-inside.pp-C8 .pp-pair>.pp-copy {grid-column:2;grid-row:1;border-right:0;border-left:1px solid;text-align:right}
.pp-inside.pp-A9 {background:#f5f2e5;color:#0d3321;outline:16px solid #018d4e;outline-offset:-16px}
.pp-inside.pp-A9 header:before {background:#f23005}
.pp-inside.pp-A10 .pp-item {border-top-color:#c6f000}

"""

# CSS sizes the page, and a second pass accounts for the user's installed fonts.
# Measure invisible pages too, so the browser's print dialog needs no page turns.
FIT_SCRIPT = """
function fitText() {
  for (const slide of slides) {
    if (!slide.querySelector('.pp-fit')) continue;
    slide.style.display='block';
    for (const box of slide.querySelectorAll('.pp-fit')) {
      box.style.fontSize='';
      let hi=parseFloat(getComputedStyle(box).fontSize);
      if (box.scrollHeight<=box.clientHeight+1 && box.scrollWidth<=box.clientWidth+1) continue;
      let lo=1;
      while (hi-lo>0.5) {
        const mid=(lo+hi)/2;
        box.style.fontSize=mid+'px';
        if (box.scrollHeight<=box.clientHeight+1 && box.scrollWidth<=box.clientWidth+1) lo=mid;
        else hi=mid;
      }
      box.style.fontSize=lo+'px';
    }
    slide.style.display='';
  }
}
fitText();
if (document.fonts) document.fonts.ready.then(fitText);
"""


def _text(value):
    return escape(str(value)) if value is not None else ""


def _tag(tag, value):
    return f'<{tag}>{_text(value)}</{tag}>' if value else ""


def _tiles(slide, arch):
    metrics = bool(slide.metrics)
    items = slide.metrics or slide.cards
    count = len(items)
    layout = slide.layout
    variant = ""
    if layout in ("ledger", "roadmap", "numbered_rows", "metric_ledger", "metric_rows", "steps"):
        variant = "pp-rows"
    elif layout in ("matrix", "comparison", "contrast") and count > 2:
        variant = "pp-matrix"
    elif count == 3 and (arch == "bento_grid" or layout in ("spotlight", "hero_metric")):
        variant = "pp-feature"
    cards = []
    for i, item in enumerate(items):
        if metrics:
            heading = _tag("h3", item.label)
            body = _tag("strong", item.value) + _tag("p", item.delta) + _tag("small", item.subtext)
        else:
            heading = _tag("small", item.tag or f"{i+1:02d}") + _tag("h3", item.title)
            body = _tag("p", item.desc) + _tag("strong", item.metric)
        cards.append(f'<article class="pp-panel pp-item"><div class="pp-fit"><div>{heading}</div><div>{body}</div></div></article>')
    return f'<div class="pp-grid {variant} {"pp-metrics" if metrics else ""}" style="--n:{count}">{"".join(cards)}</div>'


def _copy(slide):
    content = ""
    body = "\n".join(filter(None, [slide.subtitle, slide.body]))
    if body:
        size = 42 if units(body) <= 90 else 30
        content += f'<div class="pp-copy pp-fit"><p style="font-size:{size/30}em">{_text(body)}</p></div>'
    if slide.bullets:
        lines = "".join(
            f'<article class="pp-panel"><b>{i+1:02d}</b><div class="pp-fit"><p>{_text(b)}</p></div></article>'
            for i,b in enumerate(slide.bullets)
        )
        content += f'<div class="pp-list" style="--n:{len(slide.bullets)}">{lines}</div>'
    paired = "pp-pair" if body and slide.bullets else ""
    return f'<div class="pp-block {paired}">{content}</div>'


def _evidence(slide, tk, theme, chart_fn, image_fn):
    if slide.table:
        def row(values, tag):
            return "<tr>" + "".join(f"<{tag}>{_text(v)}</{tag}>" for v in values) + "</tr>"
        head = row(slide.table["headers"], "th")
        body = "".join(row(values, "td") for values in slide.table["rows"])
        return f'<div class="pp-table pp-fit"><table><thead>{head}</thead><tbody>{body}</tbody></table></div>'
    if slide.chart:
        bg = tk["card_bg"] if tk["card_bg"].startswith("#") else theme.bg_color
        chart_theme = replace(theme, text_color=tk["text"], bg_color=bg)
        svg = chart_fn(slide.chart, 1230, 430, chart_theme)
        return f'<div class="pp-panel pp-chart">{_tag("strong",slide.chart.get("title"))}{svg}</div>'
    if slide.image_url:
        image = f'<img alt="{_text(slide.title)}" src="{image_fn(slide.image_url)}">'
        if slide.body or slide.bullets:
            return f'<div class="pp-block pp-pair">{_copy(slide)}{image}</div>'
        return image
    if slide.cards or slide.metrics:
        return _tiles(slide, tk["inner_arch"])
    return _copy(slide)


def render_content(tk, idx, total, deck, slide, chart_fn, image_fn, assets):
    code = tk["code"]
    ink = {"A4":"#EDE3CE","A9":"#FFFFFF","A10":"#FFFFFF"}.get(code, tk["text"])
    mark = {"A4":"#B8AAFF","A9":"#F5F2E5","A10":"#C6F000"}.get(code, tk["accent"])
    css = {
        "font":tk["font"], "head":tk["head_font"], "bg":tk["bg"], "ink":ink,
        "body":tk["text"], "mark":mark, "stripe":tk["card_top_bar"], "panel":tk["card_bg"],
        "radius":tk["card_radius"], "edge":tk["card_border"], "shadow":tk["card_shadow"],
        "banner":tk["banner_bg"], "banner-ink":tk["banner_text"], "rule":tk["td_border"],
    }
    panel = tk["card_bg"] if tk["card_bg"].startswith("#") else deck.theme.bg_color
    css["emphasis"] = readable_color(tk["accent"], panel)
    css["number"] = readable_color("#FFFFFF", mark)
    style = escape(";".join(f"--{k}:{v}" for k,v in css.items()))
    cover = slide.layout in COVER_LAYOUTS or (not slide.layout and slide.slide_type == "cover")
    page = f"{idx+1:02d} / {total:02d}"
    label = slide.eyebrow or (deck.audience if cover else deck.title)
    note = " · ".join(filter(None, [slide.footer, "演示示例 · 内容与数据为虚构占位" if deck.is_demo else None]))
    if cover:
        art = f'<div class="pp-art ppt-asset-{code.lower()}" aria-hidden="true" style="{COVER_ART[code]}"></div>'
        copy = _tag("h1", slide.title) + _tag("p", slide.subtitle)
        content = f'<div class="pp-cover"><div class="pp-fit pp-headline"><div>{copy}</div></div>{art}</div>'
    else:
        body = _evidence(slide, tk, deck.theme, chart_fn, image_fn)
        content = f'<div class="pp-content"><div class="pp-title pp-fit"><h2>{_text(slide.title)}</h2></div>{body}</div>'
    return (
        f'{assets}<div class="pp {"pp-front" if cover else "pp-inside"} pp-{code} pp-{tk["inner_arch"]}" style="{style}">'
        f'<header data-page="{idx+1:02d}">{_text(label)}</header>{content}'
        f'<footer><span>{_text(note)}</span><span>{page}</span></footer></div>'
    )
