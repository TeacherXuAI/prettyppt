"""Build self-contained, searchable galleries from the same briefs as the CLI."""

import json
import os
from pathlib import Path
from urllib.parse import quote

from .generator import generate_html_deck, generate_pptx_deck
from .planner import create_presentation
from .render16 import _asset_uri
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


def _build(output_path, kind, only_core=False, pptx_dir=None):
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    records, styles, briefs, scenarios = [], {}, {}, {}
    # Only store a repeated photo once. Omit unused photos in smaller collections.
    photos = {
        "__PPT_ASSET_W4__": _asset_uri("editorial.jpg"),
        "__PPT_ASSET_W7__": _asset_uri("architecture.jpg"),
        "__PPT_ASSET_W8__": _asset_uri("glass.jpg"),
        "__PPT_ASSET_C8__": _asset_uri("ink.jpg"),
    }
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
        document = generate_html_deck(deck)
        for token, uri in photos.items():
            if uri and uri in document:
                document = document.replace(uri, token)
                assets[token] = uri

        record = dict(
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

        # The style is the only difference between briefs in the same scenario.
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
:root{--ink:#17191f;--muted:#626875;--line:#dce0e6;--accent:#4045dc;--paper:#f7f8fa}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:14px/1.5 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}
body:has(dialog[open]){overflow:hidden}
[hidden]{display:none!important}
button,.button,input,select{font:inherit;color:inherit}
button,.button,select{cursor:pointer}
button,.button,select,input{background:white;border:1px solid var(--line);border-radius:9px;padding:8px 14px;line-height:1.5}
button,.button{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;gap:6px;white-space:nowrap;font-weight:550}
button:hover,.button:hover,select:hover{border-color:var(--accent);color:var(--accent)}
button:disabled{opacity:.45;cursor:default}
:focus-visible{outline:3px solid #737bf7;outline-offset:2px}
button.primary{background:var(--accent);border-color:var(--accent);color:white}
button.primary:hover{background:#2e32bc}
.frame{width:min(92%,1720px);margin:auto}
header{background:white;border-bottom:1px solid var(--line)}
.mast,.filters,.actions,.caption,.heading,.transport,.brand,.row{display:flex;align-items:center}
.mast,.filters,.caption,.heading,.row{justify-content:space-between;gap:12px}
.mast{padding:22px 0;gap:20px}
.brand{gap:10px;letter-spacing:-.8px;font:800 22px/1.1 -apple-system,BlinkMacSystemFont,Arial,sans-serif}
.brand svg{width:34px;height:34px}
.brand span{margin-left:8px;border-left:1px solid var(--line);padding-left:18px;font-size:16px;letter-spacing:0;font-weight:650}
#github{color:var(--muted);text-decoration:none;font-size:14px;font-weight:600;padding:7px 0}
#github:hover{color:var(--accent);text-decoration:underline}
.search{margin-left:auto;min-width:0;width:min(360px,40vw);position:relative}
.search svg{position:absolute;left:13px;top:10px;width:19px;height:19px;color:var(--muted)}
.search input{background:var(--paper);width:100%;padding-left:40px}
.filters{padding-bottom:20px;flex-wrap:wrap}
#filters,.actions{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
#filters button{border-color:transparent;background:transparent;padding:7px 12px;font-weight:500}
#filters button:hover{background:#f2f3fc}
#filters button[aria-pressed=true]{background:var(--ink);color:white}
#mobile-scene{display:none}
#style-filter{max-width:100%;font-weight:500}
.heading{margin:26px 0 20px;flex-wrap:wrap}
h1{font-size:22px;letter-spacing:-.5px;line-height:1.3;margin:0}
#count{color:var(--accent);font-variant-numeric:tabular-nums}
.hint{font-size:13px;color:var(--muted);margin:5px 0 0}
#expand[aria-pressed=true]{background:#eaeafe;color:#343ab9;border-color:#cacdf9}
#grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.card{isolation:isolate;position:relative;min-width:0;background:white;border-radius:14px;border:1px solid var(--line);padding:12px;transition:border-color .15s,box-shadow .15s}
.card:hover,.card:focus-within{border-color:#8589f5;box-shadow:0 9px 22px #1719360e}
.preview{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.preview .stage-wrap:first-child{grid-column:1/-1}
.stage-wrap{aspect-ratio:16/9;background:#e9ecf1;position:relative;overflow:hidden;border-radius:6px;isolation:isolate;pointer-events:none}
.stage-wrap::after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 0 1px #0001;border-radius:inherit}
.stage-inner{position:absolute;left:0;top:0;width:1440px;height:810px;transform:scale(0);transform-origin:top left;color:black;text-align:left;font:16px/normal "PingFang SC",-apple-system,sans-serif;white-space:normal}
.caption{margin:15px 3px 3px;align-items:flex-start}
.open{padding:0;border:0;background:none;border-radius:0;white-space:normal;justify-content:flex-start;text-align:left;font-size:16px;font-weight:650;gap:10px}
.open::after{content:"";position:absolute;inset:0;border-radius:14px;z-index:1}
.open:focus-visible{outline:none}
.open:focus-visible::after{outline:3px solid var(--accent)}
.open:hover,.card:hover .open{color:var(--accent)}
.code{font:600 13px/1.5 ui-monospace,Menlo,monospace;color:var(--accent)}
.scene{font-size:13px;color:var(--muted);white-space:nowrap;margin-top:2px}
#grid.expanded{grid-template-columns:minmax(0,1fr)}
.expanded .preview{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.expanded .preview .stage-wrap:first-child{grid-column:auto}
.swatches{display:flex;height:10px;overflow:hidden;border-radius:4px;border:1px solid var(--line);margin-top:14px}
.colors{display:flex;gap:8px;flex-wrap:wrap;justify-content:space-between;font-size:12px;color:var(--muted);margin-top:7px}
#empty{text-align:center;margin:64px 0}
footer{padding:28px 0 38px;color:var(--muted);font-size:13px;text-align:center}
dialog{background:var(--paper);border:0;padding:0;border-radius:18px;color:inherit;width:min(96vw,1500px);height:94vh;height:94dvh;max-width:none;max-height:none}
dialog[open]{display:flex;flex-direction:column}
dialog::backdrop{background:#0b0e19aa}
#toolbar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:17px 22px;border-bottom:1px solid var(--line);background:white}
#name{font-size:18px;margin:0;overflow-wrap:anywhere}
#close{padding:7px 11px}
#content{flex:1;min-height:0;overflow:auto;overscroll-behavior:contain}
#all-pages{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;padding:22px}
.page-item{display:block;text-align:left;white-space:normal;padding:9px;border-radius:12px}
.page-label{display:flex;align-items:baseline;gap:8px;font-size:14px;padding:1px 3px 8px}
#usage{background:#f0f1ff;border-bottom:1px solid #d2d6f4;padding:16px 22px}
#usage p{margin:0 0 6px}
#usage .row{justify-content:flex-start;margin:8px 0}
code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px;overflow-wrap:anywhere;user-select:all}
#player{height:100%;min-height:0;display:flex;flex-direction:column;background:#131419}
#screen{min-height:0;flex:1;display:grid;place-items:center;touch-action:pan-y;container-type:size}
#screen .stage-wrap{width:min(100cqw,177.77778cqh);border-radius:0}
.transport{background:#1e1f26;justify-content:center;gap:12px;padding:10px;color:white}
.transport button{background:#2b2d35;border-color:#4b4f59}
.transport button:hover{color:white;background:#3a3d48}
#counter{font-variant-numeric:tabular-nums;min-width:46px;text-align:center}
@media(min-width:1650px){#grid:not(.expanded){grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:1110px){
  #grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
  #toolbar{padding-right:60px}
  #close{position:absolute;top:16px;right:16px}
  #all-pages{gap:12px;padding:12px}
}
@media(max-width:760px){
  #grid,#all-pages{grid-template-columns:minmax(0,1fr)}
  .mast{padding:16px 0 12px;flex-wrap:wrap;gap:12px}
  .search{width:100%}
  #github{order:-1;font-size:13px}
  .brand{order:-2}
  .filters{gap:10px;padding-bottom:13px}
  #filters{display:none}
  #mobile-scene{display:block;width:36%}
  #style-filter{min-width:0;flex:1}
  select{padding:8px;font-size:13px}
  .heading{margin:16px 0 14px;position:relative}
  .heading>div:first-child{width:100%}
  .heading #expand{position:absolute;top:-5px;right:0;padding:6px 8px;font-size:12px}
  .heading .hint{margin-top:10px}
  .heading .actions:has(#clear[hidden]){position:absolute;right:0;top:0}
  h1{font-size:19px}
  .card{padding:9px}
  .open{font-size:15px;gap:6px}
  .caption{gap:6px;flex-wrap:wrap;margin-top:11px}
  .scene,.hint{font-size:12px}
  .expanded .preview{grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
  dialog{width:100vw;height:100vh;height:100dvh;border-radius:0}
  #toolbar{padding:14px 12px 12px;gap:8px;display:block}
  #toolbar>div:first-child{padding-right:44px;margin-bottom:10px}
  #name{font-size:16px}
  #close{top:12px;right:12px}
  .actions,.transport{gap:6px}
  .actions button,.actions a,.transport button{font-size:13px;padding:8px 10px}
  #usage{padding:12px}
  #usage .row{align-items:flex-start;flex-direction:column;gap:5px}
  .page-label{font-size:13px}
}
@media(max-width:380px){h1{font-size:16px}}
@media(max-width:360px){.brand{font-size:20px;gap:6px}.brand span{font-size:14px;margin-left:3px;padding-left:9px}}
@media(max-width:345px){#summary{font-size:13px}.heading #expand{padding:6px 4px}}
#viewer.playing #toggle-view{display:none}
@media(max-height:500px){dialog{width:100vw;height:100dvh;border-radius:0}#viewer.playing #toolbar{display:none}}
</style>
</head>
<body>
<header><div class="frame">
  <div class="mast">
    <div class="brand">
      <svg viewBox="0 0 34 34" fill="none" aria-hidden="true">
        <rect x="1" y="8" width="25" height="22" rx="5" fill="#b4b5ff"/>
        <rect x="5" y="4" width="25" height="22" rx="5" fill="#7679f5"/>
        <rect x="9" y="0" width="25" height="22" rx="5" fill="#4045dc"/>
        <path d="M18 6L26 11L18 16Z" fill="#fff"/>
      </svg>
      PrettyPPT<span>@@TITLE@@</span>
    </div>
    <label class="search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M15 15l6 6"/></svg>
      <input id="search" type="search" aria-label="搜索风格、场景或标题" placeholder="搜风格、场景或标题，如水墨、W3">
    </label>
    <a id="github" target="_blank" rel="noopener noreferrer" hidden aria-label="在 GitHub 上查看源码">GitHub ↗</a>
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
    <div class="actions">
      <button id="clear" hidden>清除筛选</button>
      <button id="expand" aria-pressed="false">平铺全部内页</button>
    </div>
  </div>
  <div id="grid"></div>
  <p id="empty" hidden>没有符合条件的模板。请清除筛选或换个关键词。</p>
</main>
<footer>PrettyPPT · 本地离线预览 · 案例中的人物、产品与数据仅用于展示排版</footer>

<dialog id="viewer" aria-labelledby="name">
  <div id="toolbar">
    <div><h2 id="name"></h2><p class="hint" id="info"></p></div>
    <div class="actions">
      <button id="toggle-view" class="primary">放映</button>
      <button id="download">下载 HTML</button>
      <a class="button" id="pptx" download hidden>下载 PPTX</a>
      <button id="recipe">下载示例 JSON</button>
      <button id="reuse" aria-expanded="false" aria-controls="usage">套用风格</button>
      <button id="close" aria-label="关闭预览">✕</button>
    </div>
  </div>
  <div id="content">
    <section id="usage" hidden>
      <p>安装 PrettyPPT 后，将自己的资料存为 materials.md，在同一目录运行以下命令。</p>
      <div class="row"><code id="command"></code><button id="copy">复制命令</button></div>
      <p class="hint">需要编辑示例？下载示例 JSON 后运行 <code id="sample-command"></code>。用自己的内容替换所有示例后，请把 is_demo 改为 false 并更新来源。</p>
      <p class="hint">HTML 保留完整视觉效果。PPTX 的文字和表格可编辑，版式与 HTML 有差异。</p>
    </section>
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
const search=$('search'),filter=$('style-filter'),filters=$('filters');
if(['http:','https:'].includes(location.protocol)){
  $('github').href='https://github.com/TeacherXuAI/prettyppt';
  $('github').hidden=false;
}
let scenario='all',expanded=false,active=null,current=0;
const node=(tag,cls='',label='')=>{
  const el=document.createElement(tag);
  el.className=cls;
  el.textContent=label;
  return el;
};
const baseName=r=>r.id.replace('/','--');
const label=r=>r.style_code+' · '+styles[r.style_id].name_zh+' / '+scenarios[r.scenario_id];
const fmt=i=>String(i+1).padStart(2,'0');
function standalone(r){
  let html=r.html;
  for(const [key,value] of Object.entries(ASSETS)){
    if(html.includes(key))html=html.split(key).join(value);
  }
  return html;
}

// Decode only the visible decks. Each stage has a private CSS and SVG id scope.
const parser=new DOMParser();
function slidesFor(r){
  const doc=parser.parseFromString(standalone(r),'text/html');
  const css=doc.head.querySelector('style').textContent;
  return Array.from(doc.querySelectorAll('section.slide'),slide=>{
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
  const css=node('style','',page.css+' .slide{box-shadow:none;border-radius:0;display:block}');
  root.append(css,document.importNode(page.slide,true));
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
    target.querySelectorAll('.stage-wrap').forEach((cell,i)=>mount(cell,slides[i]));
  }
},{rootMargin:'420px 0px'});

function card(r,index){
  const style=styles[r.style_id];
  const el=node('article','card');
  const preview=node('div','preview');
  preview.dataset.index=index;
  for(let i=0;i<(expanded?r.pages:Math.min(4,r.pages));i++)preview.append(stage());
  const caption=node('div','caption');
  const button=node('button','open');
  button.setAttribute('aria-label','预览 '+label(r)+'，共 '+r.pages+' 页');
  button.append(node('span','code',r.style_code),document.createTextNode(style.name_zh));
  button.onclick=()=>openViewer(r);
  caption.append(button,node('span','scene',scenarios[r.scenario_id]+' · '+r.pages+' 页'));
  el.append(preview,caption);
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
function draw(){
  nearby.disconnect();
  unmount(grid);
  const fragment=document.createDocumentFragment();
  const terms=search.value.trim().toLowerCase().split(/\s+/);
  let count=0;
  records.forEach((r,index)=>{
    const style=styles[r.style_id];
    const category=kind==='aesthetic'?style.tier:style.category;
    if(scenario!=='all'&&r.scenario_id!==scenario)return;
    if(!['all',r.style_id,category].includes(filter.value))return;
    const haystack=[r.id,label(r),style.name,style.badge,style.description,...r.slide_titles].join(' ').toLowerCase();
    if(!terms.every(term=>/^[wca]\d+$/.test(term)?term===r.style_code.toLowerCase():haystack.includes(term)))return;
    fragment.append(card(r,index));
    count++;
  });
  grid.classList.toggle('expanded',expanded);
  grid.replaceChildren(fragment);
  $('mobile-scene').value=scenario;
  filters.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.id===scenario));
  const filtering=scenario!=='all'||filter.value!=='all'||search.value.trim();
  $('count').textContent=count+' 套';
  $('summary').textContent=filtering?'符合筛选条件':'· '+Object.keys(styles).length+' 种风格 · '+Object.keys(scenarios).length+' 个场景';
  $('clear').hidden=!filtering;
  $('empty').hidden=count!==0;
  $('expand').hidden=count===0;
  $('expand').setAttribute('aria-pressed',expanded);
  $('expand').textContent=expanded?'收起内页':'平铺全部内页';
}
for(const [id,name] of Object.entries({all:'全部场景',...scenarios})){
  const b=node('button','',name);
  b.dataset.id=id;
  b.onclick=()=>{scenario=id;draw()};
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
$('notice').textContent=(kind==='aesthetic'?'主色 60% · 辅色 30% · 点缀色 10%。':'')+'示例内容均为虚构。可放映、下载或套用风格。';
$('mobile-scene').onchange=e=>{scenario=e.target.value;draw()};
filter.onchange=draw;
search.oninput=draw;
$('clear').onclick=()=>{search.value='';filter.value='all';scenario='all';draw();search.focus()};
$('expand').onclick=()=>{expanded=!expanded;draw()};

let pages=[];
function openViewer(r){
  active=r;
  pages=slidesFor(r);
  current=0;
  $('name').textContent=label(r);
  $('info').textContent='虚构示例 · '+r.pages+' 页 · 选择任意一页开始放映';
  const link=$('pptx');
  link.hidden=!r.pptx;
  if(r.pptx)link.href=r.pptx;
  else link.removeAttribute('href');
  $('command').textContent='prettyppt generate -i materials.md -s '+r.scenario_id+' -t '+r.style_code+' -o my-deck';
  $('sample-command').textContent='prettyppt generate -i '+baseName(r)+'.brief.json -o example';
  $('copy').textContent='复制命令';
  toggleUsage(false);
  const all=$('all-pages');
  pages.forEach((page,i)=>{
    const box=node('button','page-item'),title=node('span','page-label');
    title.append(node('span','code',fmt(i)),document.createTextNode(r.slide_titles[i]));
    const cell=stage();
    mount(cell,page);
    box.append(title,cell);
    box.onclick=()=>play(i);
    all.append(box);
  });
  viewer.showModal();
  $('content').scrollTop=0;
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
  if(active)$('info').textContent='虚构示例 · '+active.pages+' 页 · 选择任意一页开始放映';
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
$('recipe').onclick=()=>{
  const brief={...briefs[active.scenario_id],style_id:active.style_id};
  save(JSON.stringify(brief,null,2),baseName(active)+'.brief.json','application/json;charset=utf-8');
};
$('copy').onclick=async()=>{
  try{
    await navigator.clipboard.writeText($('command').textContent);
    $('copy').textContent='已复制';
  }catch(error){
    const range=document.createRange();
    range.selectNodeContents($('command'));
    const selection=getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    $('copy').textContent='请手动复制';
  }
};
draw();
</script>
</body>
</html>
"""
