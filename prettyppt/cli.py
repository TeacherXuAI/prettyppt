import argparse
import json
import sys
import webbrowser
from pathlib import Path

# Support both direct execution and package module import
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from prettyppt import __version__, generate_visual_pptx
from prettyppt.core.inputs import load_brief, prepare_materials
from prettyppt.core.planner import create_presentation
from prettyppt.core.generator import generate_html_deck, generate_pptx_deck
from prettyppt.core.models import Presentation
from prettyppt.core.direction import DIRECTIONS, MEDIA, recommend
from prettyppt.core.contact import build_contact
from prettyppt.templates.styles import ALL_STYLES
from prettyppt.templates.registry import list_scenarios, list_styles, get_template
from prettyppt.templates.catalog import list_templates, resolve_style, DEFAULT_STYLES
from prettyppt.data.showcase import STYLE_DEFAULT_SCENARIO
from prettyppt.prompts.master_prompt import get_master_prompt


def cmd_list(args):
    for key, (name, description, *_) in DIRECTIONS.items():
        print('%-12s %s  %s' % (key, name, description))
    print()
    for scenario in list_scenarios():
        print('%-18s %s' % (scenario['id'], scenario['name_zh']))
    print('\n26 种演示风格（W1-W8 欧美 / C1-C8 国内职场 / A1-A10 色彩美学实验室，含 8 款核心精选）')
    for style in list_styles(only_core=False):
        core_tag = ' [核心]' if style.get('core') else (f' [{style["tier_zh"]}]' if style.get('tier_zh') else '')
        print('%-4s %-24s %s%s' % (style.get('code', ''), style['id'], style['name_zh'], core_tag))


def cmd_templates(args):
    records = list_templates(args.scenario, only_core=not getattr(args, 'all', False))
    if args.json:
        print(json.dumps(records, ensure_ascii=False, indent=2))
    else:
        for item in records:
            print(item['style_code'] + '  ' + item['id'] + '  ' + item['name'] + '\n  ' + item['principle'])


def cmd_generate(args):
    if args.demo:
        if args.input:
            raise ValueError('--demo and --input cannot be combined')
        scenario = args.scenario
        style = resolve_style(args.style)
        if style == 'auto':
            style = 'apple_titanium' if scenario == 'auto' else DEFAULT_STYLES.get(scenario, 'apple_titanium')
        if scenario == 'auto':
            scenario = STYLE_DEFAULT_SCENARIO.get(style, 'product_launch')
        if args.medium or (args.direction and args.direction != 'classic'):
            from prettyppt.data.showcase import showcase_brief
            brief = showcase_brief(scenario, style)
            if args.style == 'auto' and args.direction not in (None, 'classic'):
                brief.pop('style_id', None)
            deck = create_presentation(brief, direction=args.direction, medium=args.medium, mode=args.mode, pages=args.pages)
        else:
            deck = get_template(scenario, style, mode=args.mode, pages=args.pages)
    else:
        if not args.input:
            raise ValueError('请通过 -i 提供资料或 brief.json。要生成虚构样例，请使用 --demo。')
        brief = load_brief(args.input, args.purpose or '')
        deck = create_presentation(brief, purpose=args.purpose, scenario_id=args.scenario, style_id=args.style, mode=args.mode, pages=args.pages, direction=args.direction, medium=args.medium)
    output = Path(args.output or 'presentation').expanduser()
    if output.suffix.lower() in ('.pptx', '.html'):
        output = output.with_suffix('')
    output.parent.mkdir(parents=True, exist_ok=True)
    # --format controls the extension, preventing a PPTX file named .html.
    formats = ['html', 'pptx'] if args.format == 'both' else [args.format]
    inputs = {Path(path).expanduser().resolve() for path in args.input or []}
    suffixes = ['.' + fmt for fmt in formats] + ['.deck.json']
    if args.review:
        suffixes.append('.review.html')
    if args.visual_pptx:
        suffixes.append('.visual.pptx')
    if any((output.parent / (output.name + ext)).resolve() in inputs for ext in suffixes):
        raise ValueError('输出会覆盖原始资料，请使用不同的 -o 文件名')
    paths = []
    for fmt in formats:
        target = output.parent / (output.name + '.' + fmt)
        if fmt == 'html':
            target.write_text(generate_html_deck(deck), encoding='utf-8')
            paths.append(target.resolve())
            print('已生成：' + str(target.resolve()))
        else:
            if generate_pptx_deck(deck, target):
                paths.append(target.resolve())
                print('已生成：' + str(target.resolve()))
            else:
                raise ValueError('PPTX 导出失败，请检查 python-pptx 与 Pillow')
    # Editable source is part of the handoff; it contains no hidden API keys.
    source = output.parent / (output.name + '.deck.json')
    source.write_text(deck.to_json(), encoding='utf-8')
    print('模板：%s；参考强度：%s；页数：%d' % (deck.template_id, deck.mode, len(deck.slides)))
    print('可编辑源文件：' + str(source.resolve()))
    if args.visual_pptx:
        visual = output.parent / (output.name + '.visual.pptx')
        generate_visual_pptx(deck, visual)
        print('放映版（每页为整图）：' + str(visual.resolve()))
    info = deck.decisions.get('direction') or deck.decisions.get('edition')
    if info:
        print('设计方向 %s  /  %s' % (info['name'], info['medium_name']))
    if args.review:
        report = output.parent / (output.name + '.review.html')
        from urllib.parse import quote
        downloads = {p.suffix[1:]: quote(p.name) for p in paths}
        downloads['brief'] = quote(source.name)
        report.write_text(build_contact([deck], [downloads]), encoding='utf-8')
        print('逐页评审 ' + str(report.resolve()))
        paths.insert(0, report.resolve())
    if args.open:
        webbrowser.open(paths[0].as_uri())


def cmd_explore(args):
    brief = load_brief(args.input, args.purpose or '')
    if args.purpose:
        brief['purpose'] = args.purpose
    if brief.get("mode", "moderate") not in ("moderate", "适度", "中度"):
        raise ValueError("explore 适用于 moderate 稿。已有独立方案时请用 prettyppt compare -i A.json B.json")
    if args.styles:
        choices = [ALL_STYLES[resolve_style(key)]["code"] for key in args.styles]
        if len(set(choices)) != len(choices):
            raise ValueError("请选不同的模板风格")
        decks = [create_presentation(brief, direction="classic", style_id=choice, medium=args.medium)
                 for choice in choices]
        return _save_choices(args, decks, choices)
    choices = args.directions or recommend(brief)
    if len(set(choices)) != len(choices):
        raise ValueError('请选不同的设计方向')
    decks = [create_presentation(brief, direction=choice, medium=args.medium) for choice in choices]
    _save_choices(args, decks, choices)


def cmd_compare(args):
    decks = [create_presentation(load_brief([p])) for p in args.input]
    _save_choices(args, decks, ['option-%02d' % (i+1) for i in range(len(decks))])


def _save_choices(args, decks, choices):
    root = Path(args.output).expanduser().resolve()
    protected = {Path(p).expanduser().resolve() for p in args.input}
    targets = ['index.html'] + [name+ext for name in choices for ext in ('.html', '.pptx', '.deck.json')]
    if any((root/name).resolve() in protected for name in targets):
        raise ValueError('输出会覆盖原始资料，请使用不同的 -o 目录')
    root.mkdir(parents=True, exist_ok=True)
    links = []
    for key, deck in zip(choices, decks):
        files = {'pptx': key + '.pptx', 'html': key + '.html', 'brief': key + '.deck.json'}
        links.append(files)
        (root / files['html']).write_text(generate_html_deck(deck), encoding='utf-8')
        generate_pptx_deck(deck, root / files['pptx'])
        (root / files['brief']).write_text(deck.to_json(), encoding='utf-8')
        info = deck.decisions.get('direction') or deck.decisions.get('edition', {})
        print('%s  %s  %d 页' % (key, info.get('name', deck.title), len(deck.slides)))
    target = root / 'index.html'
    target.write_text(build_contact(decks, links), encoding='utf-8')
    print(str(target))
    if args.open:
        webbrowser.open(target.as_uri())



def cmd_prepare(args):
    data = prepare_materials(args.input, args.purpose)
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print('资料包：' + str(target.resolve()))


def cmd_render(args):
    data = json.loads(Path(args.input).read_text(encoding='utf-8'))
    if not isinstance(data, dict) or not data.get('slides') or not data.get('theme'):
        raise ValueError('render 需要 .deck.json。对 brief.json 请使用 generate -i。')
    if not isinstance(data['slides'], list) or not isinstance(data['theme'], dict):
        raise ValueError('请检查 .deck.json 的 slides 数组和 theme 对象')
    for index, slide in enumerate(data['slides'], start=1):
        if not isinstance(slide, dict):
            raise ValueError('第 %d 页需要一个 JSON 对象' % index)
        # An already paginated source cannot safely repaginate mixed evidence.
        payloads = [k for k in ('cards', 'metrics', 'table', 'chart', 'image_url', 'elements') if slide.get(k)]
        has_text = any(slide.get(k) for k in ('body', 'subtitle', 'bullets'))
        if len(payloads) > 1 or (payloads and has_text and payloads != ['image_url']):
            raise ValueError('第 %d 页混用了多种内容。请在 brief.json 中编辑后用 generate 重新分页。' % index)
    deck = Presentation.from_dict(data)
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    if args.visual_pptx:
        if target.suffix.lower() != '.pptx':
            raise ValueError('放映版输出文件名须以 .pptx 结尾')
        generate_visual_pptx(deck, target)
    elif target.suffix.lower() == '.pptx':
        if not generate_pptx_deck(deck, target):
            raise ValueError('PPTX 导出失败')
    elif target.suffix.lower() == '.html':
        target.write_text(generate_html_deck(deck), encoding='utf-8')
    else:
        raise ValueError('Render output must end with .pptx or .html')
    print(str(target.resolve()))


def cmd_preview(args):
    viewer_path = Path(__file__).parent / 'viewers' / ('index.html' if args.studio else 'gallery.html')
    if not viewer_path.is_file():
        raise ValueError('Bundled gallery is missing; run prettyppt gallery --output gallery.html')
    webbrowser.open(viewer_path.resolve().as_uri())


def cmd_gallery(args):
    from prettyppt.core.gallery import build_gallery
    pptx_dir = str(Path(args.output).parent / 'templates') if args.pptx else None
    path = build_gallery(args.output, pptx_dir=pptx_dir)
    print('模板画廊：' + path)
    if args.open:
        webbrowser.open(Path(path).as_uri())


def cmd_showcase(args):
    from prettyppt.core.gallery import build_showcase_16
    path = build_showcase_16(args.output)
    print('26 风格完整多页大赏：' + path)
    if args.open:
        webbrowser.open(Path(path).as_uri())


def cmd_aesthetics(args):
    from prettyppt.core.gallery import build_aesthetic_showcase
    path = build_aesthetic_showcase(args.output)
    print('色彩美学实验室 10 款风格大赏 (A1-A10)：' + path)
    if args.open:
        webbrowser.open(Path(path).as_uri())


def main(argv=None):
    parser = argparse.ArgumentParser(prog='prettyppt', description='资料 + 用途，自动选择模板并按内容生成演示文稿')
    parser.add_argument('--version', action='version', version='PrettyPPT ' + __version__)
    sub = parser.add_subparsers(dest='command')
    sub.add_parser('list', help='查看 10 大场景与 26 款设计风格（W1-W8 / C1-C8 / A1-A10）').set_defaults(func=cmd_list)
    template = sub.add_parser('templates', help='查看模板矩阵的设计与结构（默认 80 款核心，--all 查看全部 260 款）')
    template.add_argument('-s', '--scenario'); template.add_argument('--all', action='store_true', help='包含全部 26 款风格共 260 套模板'); template.add_argument('--json', action='store_true'); template.set_defaults(func=cmd_templates)
    gen = sub.add_parser('generate', help='从资料或 Agent brief 生成演示文稿')
    gen.add_argument('-i', '--input', nargs='+'); gen.add_argument('--purpose'); gen.add_argument('-s', '--scenario', default='auto')
    gen.add_argument('--visual-pptx', action='store_true', help='另存为全页图片放映版 .visual.pptx，需 Playwright 和 Chrome 或 Chromium')
    gen.add_argument('-t', '--style', default='auto', help='完整风格 ID 或编号，例如 W1、C8、A10'); gen.add_argument('--mode', choices=['conservative', 'moderate', 'free', '保守', '适度', '自由'])
    gen.add_argument('--pages', type=int); gen.add_argument('-f', '--format', choices=['html', 'pptx', 'both'], default='both')
    gen.add_argument('-o', '--output'); gen.add_argument('--demo', action='store_true'); gen.add_argument('--open', action='store_true'); gen.set_defaults(func=cmd_generate)
    gen.add_argument('--direction', choices=['auto', 'classic', *DIRECTIONS], help='自动选方向、经典模板或指定构图')
    gen.add_argument('--medium', choices=MEDIA, help='演讲、视频、自读或会议')
    gen.add_argument('--review', action='store_true', help='另存离线逐页评审与缩略图墙')
    explore = sub.add_parser('explore', help='同一份资料试排多套方案，默认推荐三个方向')
    explore.add_argument('-i', '--input', nargs='+', required=True)
    explore.add_argument('-o', '--output', default='directions')
    options = explore.add_mutually_exclusive_group()
    options.add_argument('--directions', nargs='+', choices=DIRECTIONS)
    options.add_argument('--styles', nargs='+', choices=[s["code"] for s in ALL_STYLES.values()],
                         type=str.upper, help="用同一份材料对比新版模板，例如 W1 C4 A6")
    explore.add_argument('--purpose')
    explore.add_argument('--medium', choices=MEDIA)
    explore.add_argument('--open', action='store_true')
    explore.set_defaults(func=cmd_explore)
    compare = sub.add_parser('compare', help='把多份独立输入稿排进同一面选样墙，支持自由布局')
    compare.add_argument('-i', '--input', nargs='+', required=True)
    compare.add_argument('-o', '--output', default='comparison')
    compare.add_argument('--open', action='store_true')
    compare.set_defaults(func=cmd_compare)
    prepare = sub.add_parser('prepare', help='提取资料，供 Agent 阅读与编排')
    prepare.add_argument('-i', '--input', nargs='+', required=True); prepare.add_argument('--purpose', default=''); prepare.add_argument('-o', '--output', default='materials.json'); prepare.set_defaults(func=cmd_prepare)
    render = sub.add_parser('render', help='重新渲染已修改的 .deck.json')
    render.add_argument('--visual-pptx', action='store_true', help='以全页图片形式渲染放映版 PPTX')
    render.add_argument('-i', '--input', required=True); render.add_argument('-o', '--output', required=True); render.set_defaults(func=cmd_render)
    preview = sub.add_parser('preview', help='打开离线选样器或经典画廊')
    destination = preview.add_mutually_exclusive_group()
    destination.add_argument('--classic', action='store_true', help='打开 26 套新版模板画廊（默认）')
    destination.add_argument('--studio', action='store_true', help='打开菜市场和录音机案例')
    preview.set_defaults(func=cmd_preview)
    gallery = sub.add_parser('gallery', help='导出 260 款全矩阵模板的离线画廊，可附可编辑 PPTX')
    gallery.add_argument('-o', '--output', default='gallery.html'); gallery.add_argument('--pptx', action='store_true'); gallery.add_argument('--open', action='store_true'); gallery.set_defaults(func=cmd_gallery)
    showcase = sub.add_parser('showcase', help='导出 26 款风格（W1-W8 / C1-C8 / A1-A10）完整 8 页延续页对照大赏')
    showcase.add_argument('-o', '--output', default='showcase.html'); showcase.add_argument('--open', action='store_true'); showcase.set_defaults(func=cmd_showcase)
    aesthetics = sub.add_parser('aesthetics', help='导出色彩美学实验室 10 款风格（A1-A10 · 60-30-10 三色破局）专题大赏')
    aesthetics.add_argument('-o', '--output', default='aesthetics.html'); aesthetics.add_argument('--open', action='store_true'); aesthetics.set_defaults(func=cmd_aesthetics)
    sub.add_parser('prompt', help='查看 Agent 执行说明').set_defaults(func=lambda args: print(get_master_prompt()))
    args = parser.parse_args(argv)
    if not hasattr(args, 'func'):
        parser.print_help(); return 0
    try:
        args.func(args)
        return 0
    except (ValueError, OSError, ImportError, KeyError, TypeError) as exc:
        parser.exit(2, 'prettyppt: ' + str(exc) + '\n')

if __name__ == '__main__':
    raise SystemExit(main())
