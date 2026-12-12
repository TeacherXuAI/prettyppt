"""Audit the entire editable gallery against the original showcase briefs.

    python scripts/audit_editions.py --report audit.json [--pptx-dir gallery/templates]

Requires Playwright with local Chrome or Chromium. Only the report persists.
An existing gallery directory is strictly an input, including when files are missing.
"""
import argparse
from collections import Counter, defaultdict
from contextlib import nullcontext
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pptx import Presentation

from prettyppt import generate_html_deck, generate_pptx_deck, get_template, list_templates
from prettyppt.core.visual import slide_browser
from prettyppt.data.showcase import showcase_brief


# Render the real HTML at slide size. Use ink ranges rather than textbox bounds:
# the latter frequently overlap intentionally around right- or centre-aligned text.
_BROWSER = r"""async () => {
  const slides = [...document.querySelectorAll('.viewport > section.slide')];
  for (const slide of slides) slide.classList.add('active');
  await document.fonts.ready;
  return slides.map(slide => {
    const bounds = slide.getBoundingClientRect();
    const issues = [], texts = [], ranges = [], geometry = [];
    const rounded = x => Math.round(x * 10) / 10;
    if (bounds.width !== 1440 || bounds.height !== 810)
      issues.push({kind:'page_size', width:bounds.width, height:bounds.height});
    for (const img of slide.querySelectorAll('img'))
      if (!img.complete || !img.naturalWidth) issues.push({kind:'missing_image', alt:img.alt});
    const walker = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
    const seen = new Set();
    while (walker.nextNode()) {
      const node = walker.currentNode;
      const text = node.data;
      if (!text.trim() || node.parentElement.closest('script,style,title,desc')) continue;
      const box = node.parentElement.closest('.text, th, td') || node.parentElement;
      if (getComputedStyle(node.parentElement).visibility !== 'visible') continue;
      let hidden = false;
      for (let e=node.parentElement; e && e!==slide; e=e.parentElement)
        if (+getComputedStyle(e).opacity === 0) {hidden = true; break;}
      if (hidden) continue;
      const range = document.createRange();
      range.selectNodeContents(node);
      const lines = [...range.getClientRects()].filter(r => r.width && r.height);
      if (!lines.length) continue;
      texts.push(text);
      if (!seen.has(box)) {
        seen.add(box);
        const r = box.getBoundingClientRect();
        const grid = n => Math.round(n / 24);
        geometry.push([box.dataset.role || box.tagName, grid(r.left-bounds.left),
                       grid(r.top-bounds.top), grid(r.width), grid(r.height)]);
        if (box.clientWidth && box.scrollWidth > box.clientWidth + 2)
          issues.push({kind:'overflow', text, px:box.scrollWidth-box.clientWidth});
        // PingFang's font metrics extend beyond even a correctly fitted
        // 1.21-em line. For unclipped boxes check line allocation, not ascent.
        const style = getComputedStyle(box);
        const height = style.overflowY !== 'visible' ? box.scrollHeight :
          style.whiteSpace === 'pre' ? parseFloat(style.lineHeight)*box.textContent.split('\n').length : 0;
        if (box.clientHeight && height > box.clientHeight + 2)
          issues.push({kind:'overflow_y', text, px:rounded(height-box.clientHeight)});
      }
      for (const r of lines) {
        const excess = Math.max(bounds.left-r.left, bounds.top-r.top,
                                r.right-bounds.right, r.bottom-bounds.bottom);
        if (excess > 1) issues.push({kind:'outside_page', text, px:rounded(excess)});
        for (const [s, other] of ranges) {
          const w = Math.min(r.right,s.right) - Math.max(r.left,s.left);
          const h = Math.min(r.bottom,s.bottom) - Math.max(r.top,s.top);
          if (w > 4 && h > 3)
            issues.push({kind:'collision', text, other, width:rounded(w), height:rounded(h)});
        }
      }
      for (const r of lines) ranges.push([r,text]);
    }
    if (!texts.length) issues.push({kind:'no_visible_text'});
    return {issues,texts,geometry};
  });
}"""


def fields(section):
    """Only authored, visible fields. Preserve duplicates and punctuation."""
    for key in ("title", "eyebrow", "subtitle", "body", "footer"):
        if section.get(key):
            yield key, section[key]
    for i, text in enumerate(section.get("bullets", [])):
        yield "bullets[%d]" % i, text
    for group in ("cards", "metrics"):
        for i, item in enumerate(section.get(group, [])):
            for key, value in item.items():
                if value:
                    yield "%s[%d].%s" % (group, i, key), value
    table = section.get("table")
    if table:
        for i, row in enumerate([table["headers"]] + table["rows"]):
            for j, value in enumerate(row):
                yield "table[%d,%d]" % (i, j), str(value)


def compact(text):
    return "".join(text.split())


def missing(expected, strings):
    # A headline can be split across multiple shapes. Reserve longer phrases
    # first, so a figure embedded in a heading cannot also satisfy a KPI field.
    remaining = "".join(compact(t) for t in strings)
    for field, value in sorted(expected, key=lambda kv: -len(compact(kv[1]))):
        key = compact(value)
        if key and key not in remaining:
            yield dict(kind="missing_text", field=field, text=value)
        elif key:
            remaining = remaining.replace(key, "\0", 1)


def pptx_text(slide):
    for shape in slide.shapes:
        if shape.has_table:
            for row in shape.table.rows:
                for cell in row.cells:
                    yield cell.text
        elif shape.has_text_frame:
            yield shape.text


def audit_one(page, spec, folder, existing):
    sid, style = spec["scenario_id"], spec["style_id"]
    record = dict(id=spec["id"], scenario=sid, style=spec["style_code"], issues=[],
                  source_fields=0, pages=0, html_pages=0, pptx_pages=0)
    issues = record["issues"]
    layouts, geometries = [], []

    def check_count(stage, count):
        if count != 8:
            issues.append(dict(stage=stage, kind="page_count", expected=8, actual=count))

    def check_text(stage, number, expected, strings):
        for issue in missing(expected, strings):
            issues.append(dict(stage=stage, page=number, **issue))

    try:
        brief = showcase_brief(sid, style)
        sections = [dict(title=brief["title"], subtitle=brief.get("subtitle"),
                         eyebrow=brief.get("audience"))] + brief["sections"]
        expected = [list(fields(s)) for s in sections]
        record["source_fields"] = sum(map(len, expected))
        check_count("source", len(expected))
        deck = get_template(sid, style)
        record["pages"] = len(deck.slides)
        check_count("planner", len(deck.slides))
        layouts = [s.art.get("composition") or s.layout for s in deck.slides]
        record["layouts"] = layouts
        record["roles"] = [s.slide_type for s in deck.slides]
    except Exception as exc:
        issues.append(dict(stage="planner", kind="error", message=str(exc)))
        return record, geometries

    try:
        doc = generate_html_deck(deck).replace("<body>", '<body class="embed">', 1)
        page.set_content(doc, wait_until="load")
        rendered = page.evaluate(_BROWSER)
        record["html_pages"] = len(rendered)
        check_count("html", len(rendered))
        for i, result in enumerate(rendered):
            geometries.append(tuple(sorted(map(tuple, result["geometry"]))))
            for issue in result["issues"]:
                issues.append(dict(stage="html", page=i+1, **issue))
            if i < len(expected):
                check_text("html", i+1, expected[i], result["texts"])
    except Exception as exc:
        issues.append(dict(stage="html", kind="error", message=str(exc)))

    try:
        path = folder / (spec["id"].replace("/", "--") + ".pptx")
        if not existing and not generate_pptx_deck(deck, path):
            raise ValueError("PPTX export failed")
        if not path.is_file():
            raise FileNotFoundError(path.name)
        native = Presentation(str(path))
        record["pptx_pages"] = len(native.slides)
        check_count("pptx", len(native.slides))
        for i, slide in enumerate(native.slides):
            if i < len(expected):
                check_text("pptx", i+1, expected[i], pptx_text(slide))
                notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
                extra = [("sources", s) for s in sections[i].get("sources", [])]
                if sections[i].get("notes"):
                    extra.append(("notes", sections[i]["notes"]))
                check_text("pptx_notes", i+1, extra, [notes])
    except Exception as exc:
        issues.append(dict(stage="pptx", kind="error", message=str(exc)))
    return record, geometries


def diversity(group):
    """Count named compositions and independent position signatures per page."""
    rows = [(r, g) for r, g in group if len(r.get("layouts", [])) == len(g) == 8]
    pages = []
    for i in range(8):
        names = Counter(r["layouts"][i] for r, _ in rows)
        pages.append(dict(page=i+1, role=rows[0][0]["roles"][i] if rows else None,
                          layouts=dict(names), unique_layouts=len(names),
                          unique_text_geometry=len({g[i] for _, g in rows})))
    return dict(decks=len(rows), pages=pages,
                unique_layout_sequences=len({tuple(r["layouts"]) for r, _ in rows}),
                unique_geometry_sequences=len({tuple(g) for _, g in rows}))


def audit(pptx_dir):
    groups = defaultdict(list)
    records, errors = [], []
    specs = list_templates(only_core=False)
    existing = pptx_dir is not None
    try:
        if existing and not pptx_dir.is_dir():
            raise ValueError("Missing PPTX directory: %s" % pptx_dir)
        with (nullcontext(pptx_dir) if existing else TemporaryDirectory()) as folder, slide_browser() as page:
            for i, spec in enumerate(specs, 1):
                record, geometry = audit_one(page, spec, Path(folder), existing)
                records.append(record)
                groups[record["scenario"]].append((record, geometry))
                if i % 10 == 0 or record["issues"]:
                    print("%d/%d %s (%d issues)" % (i, len(specs), spec["id"], len(record["issues"])),
                          file=sys.stderr, flush=True)
    except Exception as exc:
        errors.append(str(exc))
    if len(groups) != 10 or any(len({r["style"] for r, _ in rows}) != 26 for rows in groups.values()):
        errors.append("Expected 26 distinct styles in each of the 10 scenarios")
    totals = {key: sum(r[key] for r in records) for key in ("pages", "html_pages", "pptx_pages", "source_fields")}
    if len(records) != 260 or any(totals[k] != 2080 for k in ("pages", "html_pages", "pptx_pages")):
        errors.append("Expected 260 decks and 2080 pages in each output format")
    totals.update(decks=len(records), failed_decks=sum(bool(r["issues"]) for r in records),
                  issues=sum(len(r["issues"]) for r in records))
    return dict(passed=not errors and not totals["issues"], totals=totals, errors=errors,
                pptx_source="gallery" if existing else "temporary_export",
                method=dict(browser="offline Chromium or Chrome, 1440x810 CSS pixels",
                            collision="text ranges intersecting by >4 px horizontally and >3 px vertically",
                            geometry="visible text roles and box positions/sizes on a 24 px grid",
                            text="case and punctuation preserved, whitespace ignored, by source page",
                            pptx="python-pptx reopen and text, table and notes extraction"),
                scenarios={sid: diversity(rows) for sid, rows in groups.items()}, decks=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True, help="Output JSON report")
    parser.add_argument("--pptx-dir", type=Path, help="Check existing editable gallery files in place")
    args = parser.parse_args()
    if args.report.suffix.lower() == ".pptx":
        parser.error("The report path must not overwrite a presentation")
    result = audit(args.pptx_dir)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(dict(passed=result["passed"], **result["totals"], errors=result["errors"])))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
