"""Build portable direction comparisons from the same inputs shipped in examples/."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from prettyppt import build_contact, create_presentation, generate_html_deck, generate_pptx_deck
from prettyppt.core.inputs import load_brief

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
STUDIES = {"E": "空间追踪", "A": "电影叙事", "B": "小票推演", "C": "收支测算", "D": "品牌视觉"}


def write_examples(folder, decks, inputs):
    """Zip each source with its relative images. Do not serialize local paths."""
    folder.mkdir(parents=True, exist_ok=True)
    links = []
    for deck, (name, src, direction) in zip(decks, inputs):
        files = dict(pptx=name+".pptx", html=name+".html", brief=name+".zip")
        generate_pptx_deck(deck, folder / files["pptx"])
        (folder / files["html"]).write_text(generate_html_deck(deck), encoding="utf-8")
        data = json.loads(src.read_text(encoding="utf-8"))
        if direction:
            data["direction"] = direction
        with ZipFile(folder / files["brief"], "w", ZIP_DEFLATED) as z:
            z.writestr("brief.json", json.dumps(data, ensure_ascii=False, indent=2))
            z.write(ROOT / "LICENSE", "LICENSE")
            z.writestr("使用说明.txt", "解压后可编辑 brief.json 和 assets 目录中的图片。\n"
                       "安装 PrettyPPT 0.4 后运行 python -m prettyppt generate -i brief.json -o result\n"
                       "情境、产品和数据均为虚构，摄影感画面与插画为 AI 概念图。\n"
                       "https://github.com/TeacherXuAI/prettyppt\n")
            images = set()
            for section in data["sections"]:
                if section.get("image_url"):
                    images.add(section["image_url"])
                images.update(n["path"] for n in section.get("elements", []) if n["kind"] == "image")
            for img in sorted(images):
                z.write(src.parent / img, img)
        links.append({key: "decks/"+v for key, v in files.items()})
    return links


def build_studio(target, downloads=False):
    target = Path(target)
    target.mkdir(parents=True, exist_ok=True)
    market = EXAMPLES / "market"
    guide = json.loads((market / "guide.json").read_text(encoding="utf-8"))
    groups = []
    inputs = []
    for code, name in STUDIES.items():
        src = market / (code + ".json")
        deck = create_presentation(load_brief([src]))
        metadata = guide[code]
        metadata["name"] += " · " + name
        metadata["medium_name"] = "自由布局"
        for p, s in zip(metadata["pages"], deck.slides):
            p["layout"] = name
        deck.decisions["direction"] = metadata
        groups.append(deck)
        inputs.append(("market-"+code, src, None))
    source = EXAMPLES / "recorder" / "brief.json"
    brief = load_brief([source])
    trials, sources = [], []
    for key in ("atlas", "dossier", "cinema", "editorial", "spatial", "swiss"):
        deck = create_presentation(brief, direction=key)
        trials.append(deck)
        sources.append(("recorder-"+key, source, key))
    for filename, decks, specs, link, title in [
        ("index.html", groups, inputs, "directions.html", "同稿六种排版"),
        ("directions.html", trials, sources, "index.html", "菜场五种讲法"),
    ]:
        links = write_examples(target / "decks", decks, specs) if downloads else None
        html = build_contact(decks, links, gallery_url="gallery.html", related=dict(title=title, url=link))
        (target / filename).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成五组自由布局和六种自动方向。经典画廊另用 gallery 命令生成。")
    parser.add_argument("target")
    parser.add_argument("--downloads", action="store_true")
    args = parser.parse_args()
    build_studio(args.target, args.downloads)
