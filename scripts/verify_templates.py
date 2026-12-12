"""Validate and export every gallery example. Run with an installed checkout."""
import argparse
import json
from contextlib import nullcontext
from pathlib import Path

from prettyppt import (generate_html_deck, generate_pptx_deck, generate_visual_pptx,
                       get_template, list_templates)
from prettyppt.core.visual import slide_browser
from prettyppt.data.showcase import STYLE_DEFAULT_SCENARIO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    parser.add_argument('--pptx', action='store_true', help='Also verify native PPTX exports')
    parser.add_argument('--visual', action='store_true', help='Also render full-slide PNGs into PPTX')
    parser.add_argument('--recommended', action='store_true', help='One example per style')
    parser.add_argument('--core', action='store_true', help='Only the eight core styles')
    args = parser.parse_args()
    target = Path(args.output)
    target.mkdir(parents=True, exist_ok=True)
    count = pages = 0
    with slide_browser() if args.visual else nullcontext() as page:
        for spec in list_templates(only_core=args.core):
            sc, sid = spec["scenario_id"], spec["style_id"]
            if args.recommended and STYLE_DEFAULT_SCENARIO[sid] != sc:
                continue
            deck = get_template(sc, sid)
            name = deck.template_id.replace('/', '--')
            if not deck.is_demo or len(deck.slides) != 8:
                raise ValueError("Incomplete sample: " + name)
            html = generate_html_deck(deck)
            (target / (name + '.html')).write_text(html, encoding='utf-8')
            if args.pptx:
                from pptx import Presentation
                path = target / (name + '.pptx')
                if not generate_pptx_deck(deck, path) or len(Presentation(str(path)).slides) != len(deck.slides):
                    raise ValueError("Incomplete editable export: " + name)
            if args.visual:
                from pptx import Presentation
                path = target / (spec["style_code"] + '--' + name + '.visual.pptx')
                generate_visual_pptx(deck, path, page=page)
                images = [s.shapes[0].image for s in Presentation(str(path)).slides]
                if len({i.sha1 for i in images}) != 8 or any(i.size != (1920, 1080) for i in images):
                    raise ValueError("Missing or repeated page: " + name)
            pages += len(deck.slides)
            count += 1
    print(json.dumps({'templates': count, 'pages': pages, 'output': str(target.resolve())}))


if __name__ == "__main__":
    main()
