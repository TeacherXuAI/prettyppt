"""Build self-contained, searchable galleries from the same briefs as the CLI."""

import hashlib
import json
import os
import re
from pathlib import Path
from urllib.parse import quote

from .generator import generate_html_deck, generate_pptx_deck
from .planner import create_presentation
from ..data.showcase import STYLE_DEFAULT_SCENARIO, showcase_brief
from ..templates.catalog import list_templates
from ..templates.scenarios import SCENARIOS
from ..templates.styles import ALL_STYLES


def build_gallery(output_path, pptx_dir=None, only_core=False):
    """Build the complete matrix, optionally with sibling editable PPTX files."""
    return _build(output_path, "gallery", only_core, pptx_dir)


def build_showcase_16(output_path):
    """One recommended scenario per style. Keep the original public function name."""
    return _build(output_path, "showcase")


def build_aesthetic_showcase(output_path):
    """One example per 60/30/10 palette."""
    return _build(output_path, "aesthetic")


def _js(value):
    # Safe even if a title, source or the deck's own script contains </script>.
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")


_INLINE_IMAGE = re.compile(r"data:image/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/]+={0,2}")


def _deduplicate_images(document, assets):
    """Keep each distinct embedded image once across all styles and scenarios."""
    def token(match):
        uri = match.group(0)
        digest = hashlib.sha256(uri.encode("ascii")).hexdigest()
        key = "__PPT_ASSET_" + digest + "__"
        assets.setdefault(key, uri)
        return key
    return _INLINE_IMAGE.sub(token, document)


def _blank_brief(scenario, style, roles, medium):
    """Construct an unfilled form from layout roles only. Never copy demo fields."""
    sections = []
    for role in roles:
        if role == "cover":
            continue
        section = dict(role=role, title="", sources=[])
        if role in ("solution", "process"):
            section["cards"] = [dict(title="", desc="")]
        elif role == "evidence":
            section["metrics"] = [dict(value="", label="")]
        elif role == "comparison":
            section["table"] = dict(headers=["", ""], rows=[["", ""]])
        else:
            section.update(body="", bullets=[], image_url="")
        sections.append(section)
    return dict(scenario_id=scenario, style_id=style, direction="classic", medium=medium,
                is_demo=False, title="", subtitle="", purpose="", audience="",
                cover="cover" in roles, cover_image="", sections=sections)


def _build(output_path, kind, only_core=False, pptx_dir=None):
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    records, styles, briefs, scenarios = [], {}, {}, {}
    assets = {}
    for spec in list_templates(only_core=only_core):
        sid, sc = spec["style_id"], spec["scenario_id"]
        style = ALL_STYLES[sid]
        if kind == "aesthetic" and style["category"] != "aesthetic":
            continue
        if kind != "gallery" and sc != STYLE_DEFAULT_SCENARIO[sid]:
            continue

        brief = showcase_brief(sc, sid)
        if not brief or not brief.get("is_demo"):
            raise ValueError("Missing fictional showcase brief for " + spec["id"])
        deck = create_presentation(brief)
        document = _deduplicate_images(generate_html_deck(deck), assets)
        edition = deck.decisions.get("edition") or {}
        roles = [s.slide_type for s in deck.slides]
        record = dict(
            roles=roles,
            blank=_blank_brief(sc, sid, roles, edition.get("medium") or brief.get("medium") or "meeting"),
            edition={k: edition[k] for k in ("name", "description", "pages") if k in edition},
            id=spec["id"], scenario_id=sc, style_id=sid, style_code=style["code"],
            pages=len(deck.slides), slide_titles=[s.title for s in deck.slides],
            recommended=STYLE_DEFAULT_SCENARIO[sid] == sc, html=document,
        )
        if pptx_dir:
            path = Path(pptx_dir) / (spec["id"].replace("/", "--") + ".pptx")
            path.parent.mkdir(parents=True, exist_ok=True)
            if not generate_pptx_deck(deck, path) or not path.is_file():
                raise OSError("Failed to export " + str(path))
            record["pptx"] = quote(Path(os.path.relpath(path, target.parent)).as_posix())

        # Store each source once. The planner applies the selected style on export.
        # Keep editable input rather than the (non-renderable) template descriptor.
        content = {key: value for key, value in brief.items() if key != "style_id"}
        if briefs.setdefault(sc, content) != content:
            raise ValueError("Inconsistent showcase content for " + sc)
        scenarios[sc] = SCENARIOS[sc]["name_zh"]
        styles[sid] = style
        records.append(record)

    # Lead with every style's signature example, then show the other pairings.
    def order(record):
        code = record["style_code"]
        return (not record["recommended"], "WCA".index(code[0]), int(code[1:]))

    records.sort(key=order)
    page_title = {"gallery": "模板画廊", "showcase": "风格精选", "aesthetic": "色彩实验室"}[kind]
    data = (
        "const ASSETS=" + _js(assets)
        + ";const records=" + _js(records)
        + ";const styles=" + _js(styles)
        + ";const briefs=" + _js(briefs)
        + ";const scenarios=" + _js(scenarios)
        + ";const kind=" + _js(kind) + ";"
    )
    page = _PAGE.replace("@@TITLE@@", page_title).replace("@@DATA@@", data)
    target.write_text(page, encoding="utf-8")
    return str(target.resolve())


_PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>PrettyPPT · @@TITLE@@</title>
<style>
:root{--ink:#20211f;--muted:#62635d;--line:#d9d9d4;--accent:#be3c0c;--paper:#f7f7f4;--panel:#eeeee9}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:14px/1.5 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}
body:has(dialog[open]){overflow:hidden}
[hidden]{display:none!important}
button,.button,input,select{font:inherit;color:inherit}
button,.button,select{cursor:pointer}
button,.button,select,input{background:transparent;border:1px solid var(--line);border-radius:5px;padding:7px 12px;line-height:1.5}
button,.button{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;gap:6px;white-space:nowrap;font-weight:550}
button:hover,.button:hover,select:hover{border-color:var(--accent);color:var(--accent)}
button:disabled{opacity:.5;cursor:default}
button.primary,.button.primary,button[aria-pressed=true]{color:white;background:var(--ink);border-color:var(--ink)}
button.primary:hover,.button.primary:hover,button[aria-pressed=true]:hover{background:var(--accent);border-color:var(--accent)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.frame{width:min(93.2%,1760px);margin:auto}
.mast,.filters,.actions,.caption,.heading,.transport,.brand,.row,.tools,.nav,.rate{display:flex;align-items:center}
.mast,.filters,.caption,.heading,.row{justify-content:space-between;gap:12px}
.mast{padding:16px 0;border-bottom:1px solid var(--line)}
.brand{gap:10px;letter-spacing:-.8px;font:800 23px/1.1 -apple-system,BlinkMacSystemFont,Arial,sans-serif}
.brand svg{width:30px;height:30px;color:var(--accent)}
.brand span{margin-left:8px;border-left:1px solid var(--line);padding-left:16px;font:500 14px/1.5 "PingFang SC","Microsoft YaHei",sans-serif;letter-spacing:0;color:var(--muted)}
.nav{gap:18px}
.nav a{color:var(--ink);text-decoration:none;font-weight:550}
.nav a:hover,.nav #studio{color:var(--accent)}
.search{margin-left:auto;min-width:0;width:min(313px,32vw);position:relative}
.search svg{position:absolute;left:13px;top:10px;width:18px;height:18px;color:var(--muted)}
.search input{background:white;width:100%;padding-left:40px}
.filters{padding:15px 0;border-bottom:1px solid var(--line)}
#filters,.actions,.tools,.rate{gap:7px;flex-wrap:wrap}
#filters{display:flex;align-items:center;gap:5px}
#filters button{border-color:transparent;padding:7px 10px;font-weight:550}
#filters button:not([aria-pressed=true]):hover{background:var(--panel)}
#mobile-scene{display:none}
#style-filter{max-width:214px;font-weight:500;min-width:0;background:white}
select{padding:7px 11px;font-weight:500;background:white}
.heading{padding:20px 0 16px;flex-wrap:wrap;background:var(--paper)}
@media(min-height:640px){
  .heading{position:sticky;top:0;z-index:3}
  .card{scroll-margin-top:150px}
}
h1{font-size:20px;letter-spacing:-.3px;line-height:1.4;margin:0}
#count{color:var(--accent);font-variant-numeric:tabular-nums}
.hint,.annotation{font-size:13px;color:var(--muted);margin:5px 0 0}
#clear{color:var(--accent);border:0;padding:0 7px;line-height:35px}
.black{display:inline-block;width:15px;height:15px;border:1px solid;border-radius:50%;background:linear-gradient(90deg,currentColor 50%,transparent 50%)}
body.mono .stage-wrap{filter:grayscale(1)}
#grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px 19px}
.card{isolation:isolate;position:relative;min-width:0;border-top:1px solid var(--line);padding-top:12px}
.card:hover,.card:focus-within{border-color:var(--accent)}
.preview{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px}
.preview.one{grid-template-columns:minmax(0,1fr)}
.stage-wrap{aspect-ratio:16/9;background:#e9e9e6;position:relative;overflow:hidden;isolation:isolate;pointer-events:none}
.stage-wrap::after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 0 1px #0001}
.stage-inner{position:absolute;left:0;top:0;width:1440px;height:810px;transform:scale(0);transform-origin:top left;color:black;text-align:left;font:16px/normal "PingFang SC",-apple-system,sans-serif;white-space:normal}
.caption{margin:0 0 10px;gap:7px}
.open{padding:0;border:0;background:none;border-radius:0;white-space:normal;justify-content:flex-start;text-align:left;font-size:16px;font-weight:650;gap:9px}
.open::after{content:"";position:absolute;inset:0;z-index:1}
.open:focus-visible{outline:none}
.open:focus-visible::after{outline:2px solid var(--accent);outline-offset:4px}
.open:hover,.card:hover .open{color:var(--accent)}
.pin{position:relative;z-index:2;padding:3px 8px;border:1px solid var(--line);font-size:12px;margin-left:auto}
.code,.page-label b{font:650 13px/1.5 ui-monospace,Menlo,monospace;color:var(--accent)}
.scene{font-size:12px;color:var(--muted);white-space:nowrap}
.annotation{margin:10px 0 0;display:flex;align-items:baseline;gap:12px}
.annotation .summary{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:1}
#grid.expanded{grid-template-columns:minmax(0,1fr)}
.expanded .preview{grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.swatches{display:flex;height:10px;overflow:hidden;border:1px solid var(--line);margin-top:10px}
.colors{display:flex;gap:8px;flex-wrap:wrap;justify-content:space-between;font-size:12px;color:var(--muted);margin-top:7px}
#empty{text-align:center;margin:64px 0}
footer{padding:28px 12px 38px;color:var(--muted);font-size:13px;text-align:center}
dialog{background:var(--paper);border:0;padding:0;border-radius:9px;color:inherit;width:min(96vw,1550px);height:94vh;height:94dvh;max-width:none;max-height:none}
dialog[open]{display:flex;flex-direction:column}
dialog::backdrop{background:#11130fc0}
#toolbar,.rate{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:15px 23px;border-bottom:1px solid var(--line)}
#toolbar>div:first-child{max-width:min(48%,650px)}
#name{font-size:18px;line-height:1.4;margin:0;overflow-wrap:anywhere}
#close{padding:7px 11px}
.rate{justify-content:flex-start;gap:6px;padding-block:10px;background:var(--panel);font-size:13px}
.rate button{padding:4px 10px}
.rate .hint{margin:0 0 0 auto;font-size:12px}
#dump{padding:4px 8px;font-size:12px}
#content{flex:1;min-height:0;overflow:auto;overscroll-behavior:contain}
#all-pages{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 16px;padding:20px 23px}
.page-item{display:block;text-align:left;white-space:normal;padding:0;border:none;border-radius:0}
.page-label{display:flex;align-items:baseline;gap:8px;font-size:14px;padding:0 0 7px}
.page-label .scene{margin-left:auto}
.page-note{display:block;font-weight:400;font-size:13px;line-height:1.6;color:var(--muted);margin-top:7px}
#usage{background:#fffaf1;border-bottom:1px solid var(--line);padding:14px 23px}
#usage p{margin:0 0 7px}
#usage .row{justify-content:flex-start;margin:10px 0;flex-wrap:wrap}
#usage button{background:white}
#usage .row>*{min-width:0;max-width:100%}
#usage h3{font-size:14px;margin:0}
#usage details{margin-top:11px;border-top:1px solid var(--line);padding-top:9px}
#usage summary{cursor:pointer;font-weight:550}
#usage summary:hover{color:var(--accent)}
#usage details p{margin:8px 0}
#prompt{flex:1;line-height:1.65;overflow-wrap:anywhere}
code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px;overflow-wrap:anywhere;user-select:all}
#player{height:100%;min-height:0;display:flex;flex-direction:column;background:#141513}
#screen{min-height:0;flex:1;display:grid;place-items:center;touch-action:pan-y;container-type:size}
#screen .stage-wrap{width:min(100cqw,177.77778cqh)}
.transport{background:#20211f;justify-content:center;gap:12px;padding:10px;color:white}
.transport button{background:#292b28;border-color:#4b4f49}
.transport button:hover{color:white;background:#383a35}
#counter{font-variant-numeric:tabular-nums;min-width:46px;text-align:center}
@media(min-width:1740px){#grid:not(.expanded){grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(min-width:1040px){#grid.short:not(.expanded){grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:1280px){
 #filters{gap:2px}#filters button{padding:6px 7px;font-size:13px}
 #style-filter{max-width:175px}
}
@media(max-width:1120px){
  #grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 14px}
  #filters{display:none}
  #mobile-scene{display:block;flex:1}
  #style-filter{max-width:none;flex:1}
  #toolbar{display:block;position:relative}
  #toolbar>div:first-child{max-width:none;padding-right:50px;margin-bottom:10px}
  #close{position:absolute;top:14px;right:18px}
  #all-pages{gap:16px 12px;padding:14px}
  .nav{gap:12px}
  .heading .hint{max-width:340px}
  .heading h1{font-size:18px}
}
@media(max-width:795px){
  #grid,#all-pages{grid-template-columns:minmax(0,1fr)}
  .mast{padding:13px 0 10px;flex-wrap:wrap;gap:10px}
  .search{width:100%;order:3}
  .nav{font-size:12px;flex-wrap:wrap}
  .nav a#directions{display:none}
  .brand{font-size:20px;gap:6px}
  .brand svg{width:25px;height:25px}
  .brand span{font-size:13px;margin-left:4px;padding-left:9px}
  .filters{gap:8px;padding:10px 0}
  #mobile-scene{width:35%;flex:none}
  #style-filter{flex:1}
  select{padding:7px 8px;font-size:13px}
  .heading{padding:12px 0;gap:10px}
  .heading>div:first-child{width:100%}
  .heading .hint{max-width:none;margin-top:3px;font-size:12px}
  .tools{gap:6px}
  #grid{gap:21px}
  .open{font-size:15px;gap:6px}
  .caption{gap:7px}
  .hint,.annotation{font-size:12px}
  .expanded .preview{grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
  dialog{width:100vw;height:100vh;height:100dvh;border-radius:0}
  #toolbar{padding:14px 12px 12px}
  #name{font-size:16px}
  #close{top:12px;right:12px}
  .rate{padding:8px 12px}
  .rate .hint{margin:0}
  .actions,.transport{gap:6px;flex-wrap:wrap}
  .tools button,.tools select,.actions button,.actions a,.transport button{font-size:13px;padding:7px 9px}
  #usage{padding:12px}
  #usage .row{align-items:flex-start;flex-direction:column;gap:5px}
  .page-label{font-size:13px}
}
@media(max-width:480px){.rate>span:first-child{display:none}.tools button,.tools select{font-size:12px;padding:6px 8px}}
@media(max-width:390px){.nav #studio{display:none}.nav{gap:6px}.rate button{padding:4px 7px}.page-label .scene{display:none}}
#viewer.playing :is(#toggle-view,.rate){display:none}
@media(max-height:500px){dialog{width:100vw;height:100dvh;border-radius:0}#viewer.playing #toolbar{display:none}}
</style>
</head>
<body>
<header><div class="frame">
  <div class="mast">
    <div class="brand">
      <svg aria-hidden="true" viewBox="0 0 32 32"><path fill="currentColor" d="M0 0h19v5H5v17H0zM8 8h24v17H8zM8 28h12v4H8z"/></svg>
      PrettyPPT<span>@@TITLE@@</span>
    </div>
    <label class="search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M15 15l6 6"/></svg>
      <input id="search" type="search" aria-label="搜索风格、场景或标题" placeholder="搜风格、场景或标题，如水墨、W3">
    </label>
    <nav class="nav">
      <a id="studio" hidden>菜场五种讲法 ↗</a>
      <a id="directions" hidden>录音机六种排版 ↗</a>
      <a id="github" target="_blank" rel="noopener noreferrer" hidden aria-label="在 GitHub 上查看源码">GitHub ↗</a>
    </nav>
  </div>
  <div class="filters">
    <div id="filters" role="group" aria-label="选择场景"></div>
    <select id="mobile-scene" aria-label="选择场景"></select>
    <select id="style-filter" aria-label="筛选风格"></select>
  </div>
</div></header>
<main class="frame">
  <div class="heading">
    <div>
      <h1><span id="count" aria-live="polite"></span> <span id="summary"></span></h1>
      <p class="hint" id="notice"></p>
    </div>
    <div class="tools">
      <button id="clear" hidden>清除筛选</button>
      <select id="focus" aria-label="选择预览内容"><option value="">连续内页</option></select>
      <button id="expand" aria-pressed="false">整套平铺</button>
      <button id="mono" aria-pressed="false"><span class="black" aria-hidden="true"></span>黑白</button>
      <button id="compare" aria-pressed="false" disabled>已选 0</button>
    </div>
  </div>
  <div id="grid"></div>
  <p id="empty" hidden>没有符合条件的模板。请清除筛选或换个关键词。</p>
</main>
<footer>PrettyPPT · 案例人物、产品及数据均为虚构。评价只留在本机，不会自动上传。</footer>

<dialog id="viewer" aria-labelledby="name">
  <div id="toolbar">
    <div><h2 id="name"></h2><p class="hint" id="info"></p></div>
    <div class="actions">
      <button id="toggle-view">放映</button>
      <button id="download">下载 HTML</button>
      <a class="button" id="pptx" download hidden>可编辑 PPTX</a>
      <button id="recipe" title="仅供复现虚构示例，含示例文案和数据">示例 JSON</button>
      <button class="primary" id="reuse" aria-expanded="false" aria-controls="usage">用我的资料</button>
      <button id="close" aria-label="关闭预览">✕</button>
    </div>
  </div>
  <div id="content">
    <section id="usage" hidden>
      <h3>把提示词和你的资料一起发给智能体</h3>
      <div class="row"><span id="prompt"></span><button id="copy-prompt">复制提示词</button></div>
      <div class="row"><button id="blank">下载空白 JSON</button><span>只保留场景、版式和字段结构，页数随内容调整。</span></div>
      <p class="hint">填写总标题和各节标题，补全正文、指标、表格或步骤，标注来源。按需复制条目，删除不用的章节，至少保留一节。图片填本地路径，缺图留空。</p>
      <div class="row"><code id="blank-command"></code><button id="copy-blank">复制命令</button></div>
      <details>
        <summary>快速排文字稿或复现虚构示例</summary>
        <p>安装 PrettyPPT 后，把标题和正文存为 materials.md。此方式不会自动识别表格、指标、步骤或图片。</p>
        <div class="row"><code id="command"></code><button id="copy">复制命令</button></div>
        <p class="hint">「示例 JSON」仅用于复现，包含虚构文案、数据、来源和配图设置。制作真实稿请用空白 JSON。</p>
        <code id="sample-command"></code>
      </details>
    </section>
    <div class="rate" role="group" aria-label="这套设计适合你的用途吗">
      <span>这套设计</span>
      <button data-rating="ready">会直接用</button>
      <button data-rating="minor">小改后用</button>
      <button data-rating="redo">需重做</button>
      <span class="hint" id="rated" aria-live="polite"></span>
      <button id="dump" hidden>导出评价</button>
    </div>
    <div id="all-pages"></div>
  </div>
  <section id="player" hidden aria-label="幻灯片放映">
    <div id="screen" tabindex="-1"></div>
    <div class="transport">
      <button id="back">总览</button>
      <button id="prev" aria-label="上一页">←</button>
      <span id="counter" aria-live="polite"></span>
      <button id="next" aria-label="下一页">→</button>
      <button id="full">全屏</button>
    </div>
  </section>
</dialog>
<noscript>离线画廊需要启用 JavaScript。</noscript>
<script>
@@DATA@@
const $=id=>document.getElementById(id);
const grid=$('grid'),viewer=$('viewer'),player=$('player'),screenBox=$('screen');
const search=$('search'),filter=$('style-filter'),filters=$('filters'),focusPage=$('focus');
if(['http:','https:'].includes(location.protocol)){
  $('github').href='https://github.com/TeacherXuAI/prettyppt';
  $('github').hidden=false;
  if(location.hostname==='teacherxuai.github.io'&&location.pathname.startsWith('/prettyppt/')){
    $('studio').href='/prettyppt/';
    $('directions').href='/prettyppt/directions.html';
    $('studio').hidden=$('directions').hidden=false;
  }
}
let scenario='all',expanded=false,active=null,current=0,comparing=false;
const shortlist=new Set();
const roles={cover:'封面',context:'背景页',solution:'方案页',evidence:'指标页',comparison:'对比页',business:'业务页',process:'流程页',closing:'结尾页'};
for(const [role,name] of Object.entries(roles))if(records.some(r=>r.roles.includes(role)))focusPage.add(new Option(name,role));
const node=(tag,cls='',label='')=>{
  const el=document.createElement(tag);
  el.className=cls;
  el.textContent=label;
  return el;
};
const baseName=r=>r.id.replace('/','--');
const label=r=>r.style_code+' · '+styles[r.style_id].name_zh+' / '+scenarios[r.scenario_id];
const fmt=i=>String(i+1).padStart(2,'0');
const details=r=>'虚构示例 · '+r.pages+' 页 · '+(r.edition.description||'选择任意一页开始放映');
function hydrate(text){
  return text.replace(/__PPT_ASSET_[a-f0-9]{64}__/g,key=>ASSETS[key]||key);
}
function standalone(r){return hydrate(r.html)}

// Parse only nearby decks. Keep the photos as tokens until their page is visible.
function slidesFor(r){
  const temp=document.createElement('template');
  temp.innerHTML=r.html;
  const css=temp.content.querySelector('style').textContent;
  return Array.from(temp.content.querySelectorAll('.viewport > section.slide'),slide=>{
    slide.classList.add('active');
    slide.removeAttribute('hidden');
    return {css,slide};
  });
}
const resizeStages=new ResizeObserver(entries=>{
  for(const {target,contentRect} of entries){
    if(target.firstElementChild)target.firstElementChild.style.transform='scale('+(contentRect.width/1440)+')';
  }
});
function mount(cell,page){
  const inner=node('div','stage-inner');
  const root=inner.attachShadow({mode:'open'});
  const css=node('style','',hydrate(page.css)+' .slide{box-shadow:none;border-radius:0;display:block}');
  const template=document.createElement('template');
  template.innerHTML=hydrate(page.slide.outerHTML);
  root.append(css,template.content);
  cell.append(inner);
  resizeStages.observe(cell);
}
function stage(){
  const cell=node('div','stage-wrap');
  cell.setAttribute('aria-hidden','true');
  return cell;
}
function unmount(root){
  for(const cell of root.querySelectorAll('.stage-wrap')){
    resizeStages.unobserve(cell);
    cell.replaceChildren();
  }
}
const nearby=new IntersectionObserver(entries=>{
  for(const {target,isIntersecting} of entries){
    if(!target.isConnected)continue;
    if(!isIntersecting){unmount(target);continue}
    if(target.querySelector('.stage-inner'))continue;
    const slides=slidesFor(records[Number(target.dataset.index)]);
    target.querySelectorAll('.stage-wrap').forEach(cell=>mount(cell,slides[Number(cell.dataset.slide)]));
  }
},{rootMargin:'300px 0px'});

function selectedPages(r){
  if(expanded)return r.roles.map((_,i)=>i);
  if(focusPage.value)return [r.roles.indexOf(focusPage.value)];
  const first=r.roles[0]==='cover'&&r.pages>1?1:0;
  return r.roles.map((_,i)=>i).slice(first,first+4);
}
function card(r,index){
  const style=styles[r.style_id], chosen=selectedPages(r);
  const el=node('article','card');
  const preview=node('div','preview'+(chosen.length===1?' one':''));
  preview.dataset.index=index;
  for(const i of chosen){
    const cell=stage();cell.dataset.slide=i;preview.append(cell);
  }
  const caption=node('div','caption');
  const button=node('button','open');
  button.setAttribute('aria-label','预览 '+label(r)+'，共 '+r.pages+' 页');
  button.append(node('span','code',r.style_code),document.createTextNode(style.name_zh));
  button.onclick=()=>openViewer(r,!expanded&&focusPage.value?chosen[0]:0);
  const pin=node('button','pin');
  pin.dataset.id=r.id;
  pin.onclick=()=>{
    if(shortlist.has(r.id))shortlist.delete(r.id);
    else if(shortlist.size<3)shortlist.add(r.id);
    if(comparing){
      if(!shortlist.size)comparing=false;
      draw();
    }else syncComparison();
  };
  caption.append(button,pin);
  const note=node('div','annotation');
  const page=chosen.length===1?chosen[0]:-1;
  const subtitle=page>=0?fmt(page)+'  '+r.slide_titles[page]:(r.edition.name||briefs[r.scenario_id].title);
  note.append(node('span','scene',scenarios[r.scenario_id]),node('span','summary',subtitle));
  el.append(caption,preview,note);
  if(kind==='aesthetic'){
    const bar=node('div','swatches'),legend=node('div','colors');
    for(const ratio of [60,30,10]){
      const [hex,name]=style['palette_'+ratio];
      const block=node('span');
      block.style.width=ratio+'%';
      block.style.backgroundColor=hex;
      block.title=name+' '+hex;
      bar.append(block);
      legend.append(node('span','',name));
    }
    el.append(bar,legend);
  }
  nearby.observe(preview);
  return el;
}
function syncComparison(){
  const n=shortlist.size;
  grid.querySelectorAll('.pin').forEach(p=>{
    const selected=shortlist.has(p.dataset.id);
    p.setAttribute('aria-pressed',selected);
    p.textContent=selected?'移出对照':'＋ 对照';
    p.disabled=!selected&&n===3;
    p.title=p.disabled?'最多同时选择三套。可先移出一套。':p.textContent;
  });
  $('compare').disabled=!n;
  $('compare').textContent=comparing?'退出对照':'对照 '+n;
  $('compare').setAttribute('aria-pressed',comparing);
}
function draw(){
  nearby.disconnect();
  unmount(grid);
  const fragment=document.createDocumentFragment();
  const terms=search.value.trim().toLowerCase().split(/\s+/);
  let count=0;
  records.forEach((r,index)=>{
    const style=styles[r.style_id];
    const category=kind==='aesthetic'?style.tier:style.category;
    if(comparing){
      if(!shortlist.has(r.id))return;
    }else{
      if(scenario!=='all'&&r.scenario_id!==scenario)return;
      if(!['all',r.style_id,category].includes(filter.value))return;
      const haystack=[r.id,label(r),style.name,style.badge,style.description,r.edition.name,r.edition.description,...r.slide_titles].join(' ').toLowerCase();
      if(!terms.every(term=>/^[wca]\d+$/.test(term)?term===r.style_code.toLowerCase():haystack.includes(term)))return;
    }
    if(!expanded&&focusPage.value&&!r.roles.includes(focusPage.value))return;
    fragment.append(card(r,index));
    count++;
  });
  grid.classList.toggle('expanded',expanded);
  grid.classList.toggle('short',count<=2);
  grid.replaceChildren(fragment);
  $('mobile-scene').value=scenario;
  filters.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.id===scenario));
  const filtering=scenario!=='all'||filter.value!=='all'||search.value.trim();
  $('count').textContent=count+' 套';
  $('summary').textContent=comparing?'正在对照':filtering?'符合筛选条件':'· '+Object.keys(styles).length+' 种风格 · '+Object.keys(scenarios).length+' 个场景';
  $('clear').hidden=!filtering||comparing;
  $('empty').hidden=count!==0;
  $('expand').hidden=count===0;
  $('expand').setAttribute('aria-pressed',expanded);
  $('expand').textContent=expanded?'收起平铺':'整套平铺';
  const note=comparing?'切换页面类型，比较同一部分的构图。点开任意一套查看全文。':kind==='gallery'?'先选场景，再看同一份内容的不同排法。最多选三套对照。':'每种风格展示一个推荐场景。点开任意一套查看全文。';
  $('notice').textContent=(kind==='aesthetic'?'色板比例为 60%、30%、10%。':'')+note;
  syncComparison();
}
function pick(id){
  scenario=id;
  comparing=false;
  draw();
}
for(const [id,name] of Object.entries({all:'全部场景',...scenarios})){
  const b=node('button','',name);
  b.dataset.id=id;
  b.onclick=()=>pick(id);
  filters.append(b);
  $('mobile-scene').add(new Option(name,id));
}
const categories=kind==='aesthetic'
  ? {conservative:'柔和配色',triadic:'三色对比',radical:'高对比配色'}
  : {western:'现代商业',chinese:'中国职场',aesthetic:'色彩美学'};
filter.add(new Option('全部风格','all'));
const groups=[];
for(const [id,name] of Object.entries(categories)){
  const group=node('optgroup');
  group.label=name;
  const members=Object.values(styles).filter(s=>(kind==='aesthetic'?s.tier:s.category)===id);
  if(!members.length)continue;
  filter.add(new Option(name+' · '+members.length+' 款',id));
  members.sort((a,b)=>Number(a.code.slice(1))-Number(b.code.slice(1)));
  for(const s of members)group.append(new Option(s.code+' · '+s.name_zh,s.id));
  groups.push(group);
}
filter.append(...groups);
$('mobile-scene').onchange=e=>pick(e.target.value);
filter.onchange=search.oninput=()=>{comparing=false;draw()};
$('clear').onclick=()=>{search.value='';filter.value='all';pick('all');search.focus()};
$('expand').onclick=()=>{expanded=!expanded;draw()};
$('mono').onclick=()=>$('mono').setAttribute('aria-pressed',document.body.classList.toggle('mono'));
$('compare').onclick=()=>{comparing=!comparing;draw();window.scrollTo(0,0)};
focusPage.onchange=()=>{expanded=false;draw()};

// Only one current choice per template. Storage can be unavailable in file:// or private windows.
const key='prettyppt.local-review.0.5.'+kind;
const buttons=Array.from(document.querySelectorAll('[data-rating]'));
const votes=new Map();
let saved=true;
try{
  const existing=JSON.parse(localStorage.getItem(key)||'{}');
  for(const r of records)if(buttons.some(b=>b.dataset.rating===existing[r.id]))votes.set(r.id,existing[r.id]);
}catch{saved=false}
function rating(){
  buttons.forEach(b=>b.setAttribute('aria-pressed',votes.get(active.id)===b.dataset.rating));
  $('rated').textContent=(saved?'仅本机':'仅本页')+' · 已评 '+votes.size+' 套';
  $('dump').hidden=!votes.size;
}
buttons.forEach(b=>b.onclick=()=>{
  if(votes.get(active.id)===b.dataset.rating)votes.delete(active.id);
  else votes.set(active.id,b.dataset.rating);
  try{localStorage.setItem(key,JSON.stringify(Object.fromEntries(votes)))}catch{saved=false}
  rating();
});
$('dump').onclick=()=>{
  const rows=Array.from(votes,([id,value])=>({id,rating:buttons.find(b=>b.dataset.rating===value).textContent}));
  save(JSON.stringify({version:'0.5',kind,ratings:rows},null,2),'PrettyPPT-reviews.json','application/json;charset=utf-8');
};

let pages=[];
function openViewer(r,startPage=0){
  active=r;
  pages=slidesFor(r);
  current=startPage;
  $('name').textContent=label(r);
  $('info').textContent=details(r);
  const link=$('pptx');
  link.hidden=!r.pptx;
  if(r.pptx)link.href=r.pptx;
  else link.removeAttribute('href');
  const flags='-s '+r.scenario_id+' -t '+r.style_code+' --direction classic';
  $('usage').querySelector('details').open=false;
  $('command').textContent='prettyppt generate -i materials.md '+flags+' --medium '+r.blank.medium+' --review -o my-deck';
  $('blank-command').textContent='prettyppt generate -i '+baseName(r)+'.blank.json --review -o my-deck';
  $('sample-command').textContent='prettyppt generate -i '+baseName(r)+'.brief.json -o example';
  $('prompt').textContent='请用 $prettyppt 把附件做成'+scenarios[r.scenario_id]+'，直接套用 '+r.style_code+'（'+flags+'）。新建 brief，只用我的资料和来源，不沿用示例文案、数字或配图。按内容选择指标 metrics、表格 table 或步骤 cards（role 为 process）。封面图填 cover_image，内页图填 image_url，缺图留空。按听众和用途调整页数，检查数据、裁切与中文断行，交付可编辑 PPTX、离线网页和源文件。';
  $('copy-prompt').textContent='复制提示词';
  $('copy').textContent=$('copy-blank').textContent='复制命令';
  toggleUsage(false);
  rating();
  const all=$('all-pages');
  pages.forEach((page,i)=>{
    const box=node('button','page-item'),title=node('span','page-label');
    const guidance=r.edition.pages?.[i]||{};
    title.append(node('span','code',fmt(i)),document.createTextNode(r.slide_titles[i]));
    if(guidance.layout)title.append(node('span','scene',guidance.layout));
    const cell=stage();
    mount(cell,page);
    box.append(title,cell);
    if(guidance.image)box.append(node('span','page-note',guidance.image));
    box.onclick=()=>play(i);
    all.append(box);
  });
  viewer.showModal();
  $('content').scrollTop=0;
  if(startPage)all.children[startPage].focus();
}
function toggleUsage(on){
  $('usage').hidden=!on;
  $('reuse').setAttribute('aria-expanded',on);
  if(on)$('content').scrollTop=0;
}
function show(i){
  current=Math.max(0,Math.min(pages.length-1,i));
  $('counter').textContent=(current+1)+' / '+pages.length;
  screenBox.setAttribute('aria-label',active.slide_titles[current]);
  $('prev').disabled=current===0;
  $('next').disabled=current===pages.length-1;
  unmount(screenBox);
  const cell=stage();
  screenBox.replaceChildren(cell);
  mount(cell,pages[current]);
}
function play(i){
  toggleUsage(false);
  viewer.classList.add('playing');
  $('content').hidden=true;
  $('info').textContent='虚构示例 · 使用方向键或左右滑动翻页';
  player.hidden=false;
  show(i);
  screenBox.focus({preventScroll:true});
}
function overview(){
  if(document.fullscreenElement===player)document.exitFullscreen();
  viewer.classList.remove('playing');
  $('content').hidden=false;
  if(active)$('info').textContent=details(active);
  player.hidden=true;
  unmount(screenBox);
  screenBox.replaceChildren();
  if(viewer.open)$('all-pages').children[current].focus();
}
$('prev').onclick=()=>show(current-1);
$('next').onclick=()=>show(current+1);
$('back').onclick=overview;
$('toggle-view').onclick=()=>player.hidden?play(current):overview();
$('reuse').onclick=()=>{
  if(!player.hidden)overview();
  toggleUsage($('usage').hidden);
};
$('close').onclick=()=>viewer.close();
viewer.oncancel=e=>{
  if(!player.hidden){e.preventDefault();overview()}
};
viewer.onclose=()=>{
  overview();
  unmount($('all-pages'));
  $('all-pages').replaceChildren();
  active=null;
  pages=[];
};
viewer.onkeydown=e=>{
  if(player.hidden||e.metaKey||e.ctrlKey||e.altKey)return;
  const key=e.key;
  if(['ArrowRight','PageDown'].includes(key)||(key===' '&&e.target===screenBox))show(current+1);
  else if(['ArrowLeft','PageUp'].includes(key))show(current-1);
  else if(key==='Home')show(0);
  else if(key==='End')show(pages.length-1);
  else if(key.toLowerCase()==='f')$('full').click();
  else return;
  e.preventDefault();
};
let start=null;
screenBox.ontouchstart=e=>{start=e.touches.length===1?e.touches[0]:null};
screenBox.ontouchend=e=>{
  if(!start)return;
  const end=e.changedTouches[0],dx=end.clientX-start.clientX,dy=end.clientY-start.clientY;
  if(Math.abs(dx)>36&&Math.abs(dx)>1.5*Math.abs(dy))show(current+(dx<0?1:-1));
  start=null;
};
$('full').hidden=!document.fullscreenEnabled||!player.requestFullscreen;
$('full').onclick=async()=>{
  try{
    if(document.fullscreenElement===player)await document.exitFullscreen();
    else await player.requestFullscreen();
  }catch(error){$('full').hidden=true}
};
document.onfullscreenchange=()=>{$('full').textContent=document.fullscreenElement===player?'退出全屏':'全屏'};

function save(content,name,type){
  const a=node('a');
  const url=URL.createObjectURL(new Blob([content],{type}));
  a.href=url;
  a.download=name;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),30000);
}
$('download').onclick=()=>save(standalone(active),baseName(active)+'.html','text/html;charset=utf-8');
$('blank').onclick=()=>save(JSON.stringify(active.blank,null,2),baseName(active)+'.blank.json','application/json;charset=utf-8');
$('recipe').onclick=()=>{
  const brief={...briefs[active.scenario_id],style_id:active.style_id};
  save(JSON.stringify(brief,null,2),baseName(active)+'.brief.json','application/json;charset=utf-8');
};
function copyFrom(button,source){
  button.onclick=async()=>{
    try{
      await navigator.clipboard.writeText(source.textContent);
      button.textContent='已复制';
    }catch(error){
      const range=document.createRange();
      range.selectNodeContents(source);
      const selection=getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent='请手动复制';
    }
  };
}
copyFrom($('copy'),$('command'));
copyFrom($('copy-blank'),$('blank-command'));
copyFrom($('copy-prompt'),$('prompt'));
draw();
const initial=records.find(r=>r.id===location.hash.slice(1));
if(initial)openViewer(initial);
</script>
</body>
</html>
"""
