"""Offline direction selector and review wall for real, rendered presentations."""

import json
import re
from urllib.parse import unquote, urlsplit

from .content_html import FIT_SCRIPT
from .direction import DIRECTIONS, MEDIA
from .generator import generate_html_deck
from ..templates.scenarios import SCENARIOS
from ..templates.styles import ALL_STYLES

# Reuse embedded photographs across pages and directions. Storing the intervening
# HTML as string fragments avoids reserved placeholder strings in user content.
_PHOTO = re.compile(r"(data:image/(?:jpeg|png|gif|webp);base64,[a-zA-Z0-9+/=]+)")
_LINKS = ("pptx", "html", "brief")


def _reuse_command(deck, design):
    """Reapply the selected layout, including when the new brief names a direction."""
    medium = design.get("medium")
    key = design.get("id")
    if medium not in MEDIA or deck.scenario_id not in SCENARIOS or deck.mode == "free":
        return ""
    code = ALL_STYLES.get(deck.style_id, {}).get("code")
    if code and key == code:
        flags = "-t " + code + " --direction classic"
    elif key in DIRECTIONS:
        flags = "--direction " + key
        if code and design.get("palette") == "style":
            flags += " -t " + code
    else:
        return ""
    return ("prettyppt generate -i brief.json -s " + deck.scenario_id + " " + flags
            + " --medium " + medium + " --review -o my-deck")


def _url(value):
    """Allow HTTPS or files under the directory containing the review."""
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError("Expected a non-empty relative path or HTTPS URL")
    if re.search(r"[\x00-\x1f\x7f\\]", value):
        raise ValueError("Invalid link")
    parsed = urlsplit(value)
    if (parsed.scheme == "https" and parsed.hostname and parsed.username is None
            and not re.search(r"\s", parsed.netloc) and not parsed.netloc.endswith(":")):
        # Reading .port validates numeric syntax and range.
        if parsed.port != 0:
            return value
    path = unquote(parsed.path)
    if (parsed.scheme or parsed.netloc or not path or path.startswith("/")
            or re.search(r"[\x00-\x1f\x7f\\:]", path) or ".." in path.split("/")):
        raise ValueError("Only relative files and HTTPS links are supported")
    return value


def build_contact(decks, links=None, gallery_url=None, related=None):
    """Return a standalone HTML contact sheet. All previews work offline.

    Optional links is a parallel list of {pptx, html, brief} dictionaries.
    Pass related={"title": ..., "url": ...} for a companion review.
    Only display public design guidance, never speaker notes or local paths.
    """
    decks = list(decks)
    if not decks:
        raise ValueError("At least one presentation is required")
    if links is None:
        links = [{} for _ in decks]
    if len(links) != len(decks):
        raise ValueError("Provide one links object per presentation")
    if related is not None:
        if not isinstance(related, dict) or not isinstance(related.get("title"), str):
            raise ValueError("A related review needs a title and a URL")
        related = dict(title=related["title"], url=_url(related.get("url")))
    photos, records = {}, []
    for deck, files in zip(decks, links):
        if not isinstance(files, dict) or set(files) - set(_LINKS):
            raise ValueError("Supported links are pptx, html and brief")
        direction = deck.decisions.get("direction") or deck.decisions.get("edition") or {}
        guidance = direction.get("pages", [])
        pages = []
        for index, slide in enumerate(deck.slides):
            view = guidance[index] if index < len(guidance) else {}
            intent = view.get("intent", "")
            pages.append(dict(title=slide.title, layout=view.get("layout", ""),
                              intent=intent if intent != slide.title else "",
                              image=view.get("image", ""), warnings=view.get("warnings", [])))
        parts = _PHOTO.split(generate_html_deck(deck))
        for index in range(1, len(parts), 2):
            parts[index] = photos.setdefault(parts[index], len(photos))
        records.append(dict(
            title=deck.title, name=direction.get("name") or deck.title,
            id=direction.get("id", ""), medium=direction.get("medium_name", ""),
            command=_reuse_command(deck, direction),
            description=direction.get("description", ""), warnings=direction.get("warnings", []),
            cover=len(pages) > 1 and deck.slides[0].slide_type == "cover",
            demo=deck.is_demo, pages=pages, parts=parts,
            links={key: _url(files[key]) for key in _LINKS if key in files},
        ))
    bundle = dict(records=records, photos=list(photos), related=related,
                  gallery=_url(gallery_url) if gallery_url is not None else None)
    data = json.dumps(bundle, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    # Emit data last, escaping script boundaries (including those inside decks).
    data = data.replace("<", r"\u003c").replace("\u2028", r"\u2028").replace("\u2029", r"\u2029")
    return _PAGE.replace("@@FIT@@", FIT_SCRIPT).replace("@@DATA@@", data)


_PAGE = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PrettyPPT · 设计选样</title>
<style>
:root{--paper:#f7f7f4;--ink:#20211f;--muted:#64645e;--rule:#d6d6ce;--accent:#be4016;--wash:#e9e9e3;--pad:clamp(16px,3.4vw,64px);color-scheme:light}
*{box-sizing:border-box}
[hidden]{display:none!important}
body,h1,h2,p{margin:0}
body{font:15px/1.65 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;color:var(--ink);background:var(--paper);overflow-wrap:anywhere}
button,a{font:inherit;color:inherit;text-decoration:none;cursor:pointer}
button{border:0;background:none;padding:0}
button:disabled{cursor:default;opacity:.32}
button:not(:disabled):hover,a:hover{color:var(--accent)}
:focus-visible{outline:3px solid var(--accent);outline-offset:-3px}
svg{display:block;flex:none;width:18px;height:18px;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;fill:none}
header,.brand,.line,.tools,.tool,.tabs,.nav,.links,.links a,.step,.bottom,.flags,.rail{display:flex;align-items:center}
header,.line,.step,.bottom{justify-content:space-between;gap:12px}
main{max-width:1770px;padding:0 var(--pad) 36px;margin:auto}
header{min-height:76px;border-bottom:1px solid var(--rule)}
.brand{gap:9px;letter-spacing:-1px;font:800 24px/1.1 Arial,sans-serif}
.brand svg{width:28px;height:28px;stroke:none;fill:var(--accent)}
.brand small{font:500 14px/1.3 "PingFang SC","Microsoft YaHei",sans-serif;color:var(--muted);letter-spacing:.08em;border-left:1px solid var(--rule);padding-left:16px;margin-left:9px}
#gallery{font-weight:550}
#related{color:var(--accent)}
#related:hover{text-decoration:underline}
.line{margin:15px 0 17px;gap:20px}
.tabs,.tools{gap:6px}
.tabs{overflow-x:auto;scrollbar-width:thin;min-width:0;padding-bottom:2px}
.tabs button,.tool,.links a,.nav button{white-space:nowrap;border-radius:5px;min-height:38px}
.tabs button,.tool,.links a{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:6px 12px;font-size:14px;font-weight:550}
.tabs button{font-size:15px;flex:none;white-space:normal;max-width:100%;overflow-wrap:anywhere}
.tabs button b,.index,.folio,.mark{font:500 12px/1.4 "SFMono-Regular",Consolas,monospace;letter-spacing:.04em}
.tabs button b{color:var(--muted)}
.tabs button[aria-pressed=true],.links a.primary{background:var(--ink);color:white}
.tabs button[aria-pressed=true] b{color:#ffb99b}
.tool[aria-pressed=true]{background:#dde0d9;color:var(--ink)}
.tools{flex:none;gap:2px}
.tools .tool{padding:7px 10px}
.tabs button[aria-pressed=false]:hover,.tool:hover,.nav button:not(:disabled):hover{background:var(--wash)}
.tools .tool[aria-pressed=true]:hover{color:var(--accent)}
.content{display:grid;grid-template-columns:minmax(0,1fr) clamp(290px,24vw,380px);align-items:start;gap:clamp(20px,2.5vw,48px)}
#wall{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
#wall.single,#wall:has(.frame:only-child){grid-template-columns:1fr}
.frame{position:relative;display:block;width:100%;aspect-ratio:16/9;overflow:hidden;background:#e9e9e4;cursor:zoom-in;isolation:isolate}
.frame:after{content:"";position:absolute;inset:0;border:1px solid #1517121a;pointer-events:none}
#wall:not(.single) .frame[aria-current=true]:after{border:2px solid var(--accent)}
#wall:not(.single) .frame:hover:after{border:2px solid var(--ink)}
#wall.single .frame{cursor:zoom-out}
.frame:focus-visible{outline-offset:2px}
.frame iframe{border:none;position:absolute;width:1440px;height:810px;top:0;left:0;transform-origin:top left;pointer-events:none}
.mono iframe{filter:grayscale(1)}
.bottom{font-size:13px;color:var(--muted);padding:12px 0;flex-wrap:wrap}
.flags{gap:8px;flex-wrap:wrap}
.flags button{padding:2px 7px;border:1px solid var(--rule);border-radius:4px}
.flags button[aria-pressed=true]{background:var(--wash);color:var(--ink)}
aside{position:sticky;top:18px;padding:3px 0 14px}
.mark{color:var(--accent);display:flex;align-items:center;gap:9px;font-weight:650}
.mark:before{content:"";height:2px;width:20px;background:currentColor}
h1{font:600 clamp(25px,2.15vw,36px)/1.32 "Songti SC",STSong,"Noto Serif CJK SC",serif;letter-spacing:.015em;margin:11px 0 9px;text-wrap:balance}
h1 span{display:inline-block;max-width:100%;vertical-align:top}
#direction{color:#53534f}
#command{font:500 12px/1.5 "SFMono-Regular",Consolas,monospace;color:var(--muted);margin-top:8px;user-select:all}
#source-note{font-size:12px;color:var(--muted);margin-top:8px;grid-column:1/-1}
.links{gap:6px;flex-wrap:wrap;margin-top:17px}
.links a{padding:6px 10px;min-height:35px;border:1px solid var(--rule);font-size:13px;gap:6px}
.links a.primary{border-color:var(--ink)}
.links a:hover{border-color:var(--accent)}
.links a.primary:hover{background:var(--accent)}
.links svg{width:15px;height:15px}
.step{margin:22px 0 8px;padding-top:12px;border-top:1px solid var(--rule)}
.nav{gap:2px;flex:none}
.nav button{display:grid;place-items:center;min-width:36px;min-height:34px;border:1px solid var(--rule)}
.index{font-weight:650;color:var(--accent);white-space:nowrap}
.rail{font-size:13px;line-height:1.4;color:var(--muted);gap:10px}
.rail .name{border-left:1px solid var(--rule);padding-left:10px}
h2{font-size:19px;font-weight:650;line-height:1.45;margin:9px 0}
.copy{font-size:14px;line-height:1.73;white-space:pre-line}
#art,#checks{margin-top:13px;padding-top:12px;border-top:1px solid var(--rule)}
.copy b{font-size:12px;color:var(--muted);letter-spacing:.06em;display:block;margin-bottom:4px}
#checks b{color:var(--accent)}
#checkList{padding-left:1.4em;margin:0}
#flagged{font-size:13px;font-weight:550;color:var(--accent);margin-top:12px;padding:4px 0}
#flagged:hover{text-decoration:underline}
#delivery{margin-top:18px;border-top:1px solid var(--rule);font-size:14px;padding:12px 0}
#delivery summary{cursor:pointer;font-weight:600}
#delivery label{display:block;margin:13px 0 6px}
#delivery select{font:inherit;width:100%;background:transparent;padding:6px;color:inherit;border:1px solid var(--rule)}
#delivery p{color:var(--muted);font-size:12px;line-height:1.6;margin-top:10px}
#delivery button{margin-top:10px;background:var(--ink);color:white;padding:7px 14px}
dialog{border:0;margin:0;max-width:none;max-height:none;width:100vw;height:100%;padding:0;color:white;background:#101110;overflow:hidden}
body:has(dialog[open]){overflow:hidden}
#theatre[open]{display:grid;grid-template-rows:1fr 52px}
#projection{display:flex;min-height:0;align-items:center;justify-content:center}
#projection .frame{cursor:pointer;width:min(100vw,calc((100vh - 52px) * 16 / 9));width:min(100vw,calc((100dvh - 52px) * 16 / 9));background:transparent}
#theatre .nav{justify-content:center;gap:12px}
#theatre button{border-color:#50504d}
#theatre button:hover:not(:disabled){background:#333430;color:white}
#theatre .tool{font-size:13px;padding:0 10px}
@media(max-width:1320px){
  .line{flex-wrap:wrap;row-gap:8px}
  .tabs{max-width:100%;flex-wrap:wrap}
  .tabs button{font-size:14px;padding:6px 10px}
  .tools{margin-left:auto}
}
@media(max-width:940px){
  .content{grid-template-columns:minmax(0,1fr);gap:4px}
  .line{margin:12px 0;justify-content:flex-start}
  .tools{margin-left:0}
  aside{position:static;padding:0}
  .description{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:0 16px}
  .links{grid-column:2;grid-row:1/5;align-self:center;margin:0}
  #wall{gap:7px}
}
@media(max-width:650px){
  :root{--pad:14px}
  header{min-height:58px;flex-wrap:wrap;gap:5px;padding:11px 0}
  header:has(#related:not([hidden])) .nav{gap:10px;flex-wrap:wrap}
  .brand{font-size:21px;gap:6px}
  .brand svg{width:23px;height:23px}
  .brand small,.tabs button b,.hint{display:none}
  .line{gap:4px;margin:8px 0 10px}
  .tabs,.tools{gap:2px}
  .tabs button,.tools .tool,header .tool{padding:5px 9px;font-size:13px;min-height:35px;gap:4px}
  header .tool{padding:4px 0;min-height:27px}
  .tools{width:100%;justify-content:space-between}
  .tools svg{width:16px;height:16px}
  #wall{gap:5px}
  .bottom{padding:8px 0 16px;font-size:12px}
  .description{display:block}
  h1{font-size:24px;margin:7px 0}
  #direction{font-size:14px}
  .links{margin-top:12px}
  .step{margin-top:15px}
  .flags button{padding:3px 7px}
}
@media(max-width:355px){
  .tools .tool{padding:5px;gap:3px}
  .tools svg{width:13px;height:13px}
  .brand{font-size:19px}
}
</style>
</head>
<body>
<svg width="0" height="0" style="display:none" aria-hidden="true">
  <symbol id="back" viewBox="0 0 24 24"><path d="m15 5-7 7 7 7"/></symbol>
  <symbol id="forward" viewBox="0 0 24 24"><path d="m9 5 7 7-7 7"/></symbol>
  <symbol id="download" viewBox="0 0 24 24"><path d="M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5"/></symbol>
</svg>
<main>
  <header>
    <div class="brand"><svg aria-hidden="true" viewBox="0 0 32 32"><path d="M0 0h19v5H5v17H0zM8 8h24v17H8zM8 28h12v4H8z"/></svg>PrettyPPT<small>设计选样</small></div>
    <nav class="nav" aria-label="更多选样">
      <a id="related" class="tool" hidden><span></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h18m-7-7 7 7-7 7"/></svg></a>
      <a id="gallery" class="tool" hidden>新版画廊 · 26 风格<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19 19 5M6 5h13v13"/></svg></a>
    </nav>
  </header>
  <div class="line">
    <nav id="choices" class="tabs" aria-label="设计方向"></nav>
    <div class="tools">
      <button class="tool" id="gray" aria-pressed="false"><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18Z" fill="currentColor"/></svg>黑白构图</button>
      <button class="tool" id="grid" aria-pressed="true"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z"/></svg>总览</button>
      <button class="tool" id="single" aria-pressed="false"><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14"/></svg>单页</button>
      <button class="tool" id="play" title="从当前页放映，按 Home 回到第一页"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6 3l14 9-14 9Z"/></svg>放映</button>
    </div>
  </div>
  <section class="content">
    <div>
      <div id="wall"></div>
      <div class="bottom">
        <div class="flags"><span id="count"></span><button id="cover" aria-pressed="false" hidden>含封面</button><span id="fiction" hidden>虚构示例</span></div>
        <span class="hint" id="hint"></span>
      </div>
    </div>
    <aside>
      <div class="description">
        <span class="mark" id="mark"></span>
        <h1 id="title"></h1>
        <p id="direction" hidden></p>
        <p id="command" hidden></p>
        <div id="links" class="links" hidden></div>
        <p id="source-note" hidden></p>
      </div>
      <div class="step">
        <div class="rail"><span class="index" id="counter"></span><span class="name" id="layout" hidden></span></div>
        <div class="nav">
          <button id="prev" aria-label="上一页"><svg aria-hidden="true"><use href="#back"/></svg></button>
          <button id="next" aria-label="下一页"><svg aria-hidden="true"><use href="#forward"/></svg></button>
        </div>
      </div>
      <section aria-live="polite" aria-atomic="true">
        <h2 id="caption"></h2>
        <p class="copy" id="intent" hidden></p>
        <div class="copy" id="art" hidden><b>配图建议</b><p id="image"></p></div>
        <div class="copy" id="checks" hidden><b>待复核</b><ul id="checkList"></ul></div>
      </section>
      <button id="flagged" hidden></button>
      <details id="delivery" hidden>
        <summary>评价这份成稿</summary>
        <form id="feedback">
          <label for="usability">拿到这份稿，你会怎么用？</label>
          <select id="usability" required>
            <option value="">请选择</option><option value="ready">可以直接用</option>
            <option value="minor">小改后用</option><option value="redo">需要重做</option>
          </select>
          <label for="satisfied">整体上，你满意这份成稿吗？</label>
          <select id="satisfied" required>
            <option value="">请选择</option><option value="yes">满意</option><option value="no">不满意</option>
          </select>
          <p>只导出版本、风格编号和两项选择，不含姓名或稿件内容。下载后可以自行交给制作者，不会自动上传。</p>
          <button type="submit">下载本次评价</button>
        </form>
      </details>
    </aside>
  </section>
  <noscript>选样需要在浏览器中启用 JavaScript。</noscript>
</main>
<dialog id="theatre" aria-label="放映">
  <div id="projection"></div>
  <div class="nav">
    <button id="left" aria-label="前一张"><svg aria-hidden="true"><use href="#back"/></svg></button>
    <span id="position" class="folio"></span>
    <button id="right" aria-label="后一张"><svg aria-hidden="true"><use href="#forward"/></svg></button>
    <button id="close" class="tool">退出放映</button>
  </div>
</dialog>
<script>
'use strict';
const bundle=@@DATA@@;
const {records,photos,gallery,related}=bundle;
const $=id=>document.getElementById(id);
const wall=$('wall'), theatre=$('theatre'), projection=$('projection');
const pad=i=>String(i).padStart(2,'0');
const node=(tag,text='')=>{const n=document.createElement(tag);n.textContent=text;return n};
function label(id,text){$(id).hidden=!text;$(id).textContent=text||''}
function pressed(button,value){button.setAttribute('aria-pressed',String(value))}
let deck, pages, flagged, page=0, single=false, covers=false;
const tabs=records.map((record,i)=>{
  const button=node('button');
  button.append(node('b',pad(i+1)),document.createTextNode(record.name));
  button.onclick=()=>choose(i);
  $('choices').append(button);
  return button;
});
if(gallery){$('gallery').href=gallery;$('gallery').hidden=false}
if(related){
  $('related').href=related.url;
  $('related').firstChild.textContent=related.title;
  $('related').hidden=false;
}

// Parse the active deck in an inert template. Each visible slide gets an isolated
// script-free document. Use the renderer's own text fitting helper from this page.
function standalone(record){return record.parts.map(s=>typeof s==='number'?photos[s]:s).join('')}
function prepare(record){
  const template=node('template');
  template.innerHTML=standalone(record);
  const css=template.content.querySelector('style').textContent;
  const slides=template.content.querySelectorAll('.viewport > section.slide');
  if(slides.length!==record.pages.length)throw Error('Slide count mismatch');
  const head='<!doctype html><html lang="zh-CN"><meta charset="utf-8">'+
    '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'">'+
    '<style>'+css+' body{overflow:hidden} .slide{display:block;box-shadow:none;border-radius:0}</style><body>';
  return Array.from(slides,slide=>head+slide.outerHTML+'</body></html>');
}
function fitFrame(frame){
  const slides=frame.contentDocument.querySelectorAll('section.slide');
  if(!slides.length||!slides[0].querySelector('.pp-fit'))return;
  @@FIT@@
}
const size=new ResizeObserver(entries=>{
  for(const {target,contentRect} of entries){
    if(target.firstElementChild)target.firstElementChild.style.transform='scale('+(contentRect.width/1440)+')';
  }
});
function mount(cell){
  const frame=node('iframe');
  frame.tabIndex=-1;
  frame.title=cell.getAttribute('aria-label');
  frame.setAttribute('sandbox','allow-same-origin');
  frame.setAttribute('aria-hidden','true');
  frame.onload=()=>{if(frame.isConnected)fitFrame(frame)};
  frame.srcdoc=pages[Number(cell.dataset.page)];
  cell.append(frame);
  size.observe(cell);
}
const near=new IntersectionObserver(entries=>{
  for(const {target,isIntersecting} of entries){
    if(!target.isConnected)continue;
    if(isIntersecting&&!target.firstElementChild)mount(target);
    if(!isIntersecting&&target.firstElementChild){
      size.unobserve(target);target.replaceChildren();
    }
  }
},{rootMargin:'500px 0px'});
function clear(parent){
  for(const cell of parent.children){near.unobserve(cell);size.unobserve(cell)}
  parent.replaceChildren();
}
function thumb(i,screen=false){
  const cell=node('button');
  cell.className='frame';cell.dataset.page=i;
  cell.setAttribute('aria-label',(screen?'继续放映':single?'返回总览':'放大')+' · 第 '+(i+1)+' 页 · '+deck.pages[i].title);
  cell.onclick=()=>screen?move(page+1):view(!single,i);
  return cell;
}
function draw(){
  clear(wall);
  wall.classList.toggle('single',single);
  pressed($('grid'),!single);pressed($('single'),single);pressed($('cover'),covers);
  $('cover').hidden=!deck.cover;
  $('count').textContent=pad(deck.pages.length)+' 页';
  $('hint').textContent=(single?'点击画面返回总览':'点击画面放大')+' · 方向键翻页';
  deck.pages.forEach((_,i)=>{
    if(single?i!==page:!i&&deck.cover&&!covers)return;
    const cell=thumb(i);
    wall.append(cell);near.observe(cell);
  });
}
function review(){
  const item=deck.pages[page];
  for(const cell of wall.children)cell.setAttribute('aria-current',String(Number(cell.dataset.page)===page));
  $('counter').textContent=$('position').textContent=pad(page+1)+' / '+pad(deck.pages.length);
  $('prev').disabled=$('left').disabled=page===0;
  $('next').disabled=$('right').disabled=page===deck.pages.length-1;
  label('layout',item.layout);
  label('caption',item.title);
  label('intent',item.intent);
  $('art').hidden=!item.image;
  label('image',item.image);
  const warnings=[...new Set([...item.warnings,...deck.warnings])];
  $('checks').hidden=!warnings.length;
  $('checkList').replaceChildren(...warnings.map(w=>node('li',w)));
  const more=flagged.length>1||flagged.length===1&&!item.warnings.length;
  label('flagged',more?(item.warnings.length?'下一处待复核页':'待复核 '+flagged.length+' 页')+' →':'');
}
function view(zoom,i=page){
  single=zoom;
  page=i;
  if(deck.cover&&!page)covers=true;
  draw();review();
  if(!theatre.open&&single&&wall.getBoundingClientRect().top<0)wall.scrollIntoView();
}
$('feedback').onsubmit=event=>{
  event.preventDefault();
  if(deck.demo || !$('feedback').reportValidity())return;
  const id=/^(?:W[1-8]|C[1-8]|A(?:[1-9]|10)|cinema|editorial|dossier|atlas|spatial|swiss)$/.test(deck.id)?deck.id:'free';
  const result={version:'0.5',kind:'delivery',style:id,usability:$('usability').value,
                satisfied:$('satisfied').value==='yes'};
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([JSON.stringify(result,null,2)],{type:'application/json'}));
  link.download='PrettyPPT-delivery-'+id+'.json';
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(()=>URL.revokeObjectURL(link.href),30000);
};
function choose(i){
  const first=!deck;
  deck=records[i];pages=prepare(deck);
  flagged=deck.pages.map((_,j)=>j).filter(j=>deck.pages[j].warnings.length);
  if(first)page=deck.cover?1:0;
  tabs.forEach((button,j)=>pressed(button,i===j));
  tabs[i].scrollIntoView({block:'nearest',inline:'nearest'});
  const phrases=deck.title.match(/[^，。？！]+[，。？！]*/g);
  if(phrases&&phrases.join('')===deck.title)$('title').replaceChildren(...phrases.map(t=>node('span',t)));
  else $('title').textContent=deck.title;
  $('mark').textContent='方向 '+pad(i+1)+' / '+pad(records.length)+(deck.medium?'  ·  '+deck.medium:'');
  label('direction',deck.description);
  label('command',deck.command);
  $('fiction').hidden=!deck.demo;
  $('delivery').hidden=deck.demo;
  $('delivery').open=false;
  $('feedback').reset();
  $('links').replaceChildren();
  const labels={pptx:'可编辑 PPTX',html:'网页稿',brief:'源文件'};
  const source=(deck.links.brief||'').split(/[?#]/)[0].toLowerCase();
  let note='';
  if(source.endsWith('.deck.json')){
    note='分页源稿 .deck.json 改字后用 render 导出。换资料或重排请用自己的 brief.json 和 generate。';
  }else if(source.endsWith('.zip')){
    note='解压源文件后，用 generate 读取 brief.json。保留相邻的图片文件夹。';
  }else if(source.endsWith('.json')){
    note='输入稿可用 generate 重新排版。';
  }
  label('source-note',note);
  for(const [kind,url] of Object.entries(deck.links)){
    const link=node('a',labels[kind]);
    link.href=url;
    link.setAttribute('download','');
    link.rel='noopener noreferrer';
    if(kind==='pptx'){
      link.className='primary';
      link.insertAdjacentHTML('afterbegin','<svg aria-hidden="true"><use href="#download"/></svg>');
    }
    $('links').append(link);
  }
  if(!deck.links.html){
    const link=node('a','另存网页稿');
    link.href='#';
    link.download='PrettyPPT-'+pad(i+1)+'.html';
    link.onclick=()=>{
      const blob=new Blob([standalone(deck)],{type:'text/html;charset=utf-8'});
      const url=URL.createObjectURL(blob);
      link.href=url;
      setTimeout(()=>URL.revokeObjectURL(url),30000);
    };
    $('links').append(link);
  }
  $('links').hidden=false;
  view(single,Math.min(page,deck.pages.length-1));
}
function project(){
  clear(projection);
  const cell=thumb(page,true);
  projection.append(cell);
  mount(cell);
}
function move(i){
  const next=Math.min(deck.pages.length-1,Math.max(0,i));
  if(page===next)return;
  page=next;
  if(single||deck.cover&&!covers&&!page)view(single);
  else review();
  if(theatre.open)project();
  else if(!single)wall.querySelector('[aria-current=true]').scrollIntoView({block:'nearest'});
}
$('gray').onclick=()=>pressed($('gray'),document.body.classList.toggle('mono'));
$('grid').onclick=()=>view(false);
$('single').onclick=()=>view(true);
$('flagged').onclick=()=>view(true,flagged.find(i=>i>page)??flagged[0]);
$('cover').onclick=()=>{covers=!covers;view(false,covers?page:Math.max(1,page))};
$('prev').onclick=$('left').onclick=()=>move(page-1);
$('next').onclick=$('right').onclick=()=>move(page+1);
$('play').onclick=()=>{theatre.showModal();project()};
$('close').onclick=()=>theatre.close();
theatre.onclose=()=>clear(projection);
document.addEventListener('keydown',e=>{
  if(e.metaKey||e.ctrlKey||e.altKey||e.target.closest?.('#delivery'))return;
  const target={ArrowRight:page+1,PageDown:page+1,ArrowLeft:page-1,PageUp:page-1,Home:0,End:deck.pages.length-1}[e.key];
  if(typeof target==='number'){e.preventDefault();move(target)}
  if(e.key==='Escape'&&!theatre.open&&single)view(false);
});
choose(0);
</script>
</body>
</html>
"""
