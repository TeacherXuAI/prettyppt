"""本地汇总 PrettyPPT 0.5 评价。每份交付请只提供一份最终评价文件。"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import stat
import sys


ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
PREFERENCES = {"会直接用": "ready", "小改后用": "minor", "需重做": "redo"}


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("JSON 中有重复字段")
    return result


def parse_review(data):
    if not isinstance(data, dict) or data.get("version") != "0.5":
        raise ValueError("需要 0.5 版评价 JSON 对象")
    kind = data.get("kind")
    if kind == "delivery":
        style, vote, satisfied = (data.get(k) for k in ("style", "usability", "satisfied"))
        if not isinstance(style, str) or not ID.fullmatch(style):
            raise ValueError("style 应为有效的风格 ID")
        if vote not in PREFERENCES.values():
            raise ValueError("usability 应为 ready、minor 或 redo")
        if not isinstance(satisfied, bool):
            raise ValueError("satisfied 应为布尔值 true 或 false")
        return [(style, vote, satisfied)]
    if kind not in ("gallery", "showcase", "aesthetic"):
        raise ValueError("无法识别评价类别 kind")
    rows = data.get("ratings")
    if not isinstance(rows, list) or not rows:
        raise ValueError("画廊 ratings 应为非空数组")
    votes, seen = [], set()
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            raise ValueError("画廊样稿缺少 id")
        parts = row["id"].split("/")
        if len(parts) != 2 or not all(ID.fullmatch(p) for p in parts) or row["id"] in seen:
            raise ValueError("画廊样稿 id 错误或重复")
        if not isinstance(row.get("rating"), str) or row["rating"] not in PREFERENCES:
            raise ValueError("画廊 rating 选项无效")
        seen.add(row["id"])
        votes.append((parts[1], PREFERENCES[row["rating"]], None))
    return votes


def display(name, counts, delivery):
    n = counts["total"]
    if delivery:
        rate = f"{counts['satisfied'] / n:.1%}" if n else "暂无"
        label = f"满意数 {counts['satisfied']}，有效评价数 {n}，满意率 {rate}"
    else:
        label = f"样稿选择 {n} 条"
    print(f"{name}　{label}，可直接用 {counts['ready']}，小改后可用 {counts['minor']}，需重做 {counts['redo']}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="本地评价 JSON 文件")
    parser.add_argument("--invited", type=int, help="交付评价总邀请数，不含画廊")
    args = parser.parse_args(argv)
    delivered, gallery = defaultdict(Counter), defaultdict(Counter)
    gallery_files = 0
    seen, invalid = set(), False
    for path in args.files:
        try:
            info = path.stat()
            if not stat.S_ISREG(info.st_mode):
                raise ValueError("需要普通文件")
            identity = (info.st_dev, info.st_ino) if info.st_ino else path.resolve()
            if identity in seen:
                print(f"跳过重复文件 {path}", file=sys.stderr)
                continue
            seen.add(identity)
            data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
            votes = parse_review(data)
        except (OSError, ValueError) as exc:
            print(f"无法读取评价 {path}，{exc}", file=sys.stderr)
            invalid = True
            continue
        if data["kind"] != "delivery":
            gallery_files += 1
        for style, vote, satisfied in votes:
            counts = (gallery if satisfied is None else delivered)[style]
            counts["total"] += 1
            counts[vote] += 1
            if satisfied is True:
                counts["satisfied"] += 1
    if invalid:
        print("请修正无效文件后重新汇总，避免误计未回复人数。", file=sys.stderr)
        return 1
    total = sum(delivered.values(), Counter())
    if args.invited is not None and args.invited < total["total"]:
        print("总邀请数应为非负整数且不能少于有效交付评价数。", file=sys.stderr)
        return 1
    if delivered or args.invited is not None:
        print("交付评价（每个文件计一份，仅按明确的满意选择统计）")
        display("合计", total, True)
        if args.invited is not None:
            print(f"总邀请数 {args.invited}，未回复数 {args.invited - total['total']}")
        for style in sorted(delivered):
            display(style, delivered[style], True)
    if gallery:
        print(f"画廊样稿偏好（{gallery_files} 个文件，按样稿计，不计入交付评价）")
        display("合计", sum(gallery.values(), Counter()), False)
        for style in sorted(gallery):
            display(style, gallery[style], False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
