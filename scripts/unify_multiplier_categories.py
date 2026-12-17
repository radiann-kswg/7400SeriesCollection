"""乗算器カテゴリ統一パッチ。既定は変更予定の表示、--apply で反映する。"""

import argparse
import json
from pathlib import Path

from split_overview_by_logic_category import pn_sort_key
from sync_category_fields import build_category_map

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "overview/7400_series_ic_overview.json"
CATEGORIES = MASTER.parent / "categories"
FF, COUNT, ALU = "05_flipflops_latches", "08_counters", "10_arithmetic"
OLD = {"74x274": FF, "74x508": COUNT, "74x516": COUNT, "74x559": COUNT}
STUB_LABELS = [
    ("Octal D-type flip-flop", "SN74LS274N: unverified"),
    ("8ビットD型フリップフロップ", "LS表記品は照合保留"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    master = json.loads(MASTER.read_text(encoding="utf-8"))
    parts = {r["PartNumber"]: r for r in master}
    mapping = build_category_map(CATEGORIES)
    if len(master) != len(parts) or mapping != {p: r["Category"] for p, r in parts.items()}:
        raise ValueError("マスターと分類の対応を確認してください")
    applied = all(mapping[p] == ALU for p in OLD)
    moves = {}
    for pn, cat in OLD.items():
        for base in (["usage", "pcb-demo"] if pn == "74x274" else ["usage"]):
            src, dst = ROOT / base / cat / pn, ROOT / base / ALU / pn
            existing, absent = (dst, src) if applied else (src, dst)
            if not existing.is_dir() or absent.exists() or any(
                not p.resolve().is_relative_to(ROOT) for p in (src, dst)
            ):
                raise ValueError(f"{base}/{pn} の移動元または移動先を確認してください")
            moves[src] = dst
    if applied:
        print("4 型番とも適用済み")
        return
    if any(mapping[p] != cat for p, cat in OLD.items()):
        raise ValueError("移動元の分類が想定と異なります")

    # 書き込み前に移動先・既存の記述と分類別 JSON を照合する。
    edits = {}

    def replace(path, before, after):
        path = ROOT / path
        text = edits.get(path)
        if text is None:
            text = path.read_text(encoding="utf-8")
        if before not in text:
            raise ValueError(f"{path.relative_to(ROOT)} に {before!r} がありません")
        edits[path] = text.replace(before, after)

    for pn, cat in OLD.items():
        replace(f"usage/{cat}/{pn}/{pn}.md", cat, ALU)
        if pn in ("74x516", "74x559"):
            replace("usage/datasheets.md", f"{cat}/{pn}/", f"{ALU}/{pn}/")
        else:
            link = f"[{pn}](./{cat}/{pn}/{pn}.md) · "
            replace("usage/index.md", link, "")
            following = "74x281" if pn == "74x274" else "74x681"
            anchor = f"[{following}](./{ALU}/{following}/"
            replace("usage/index.md", anchor, link.replace(cat, ALU) + anchor)
        line = f'- [{pn}](./{pn}/{pn}.md) — {parts[pn]["Description"]}'
        source = ROOT / "usage" / cat / "index.md"
        replace(source, line + "\n", "")
        following = {"74x274": "74x281", "74x559": "74x582"}.get(pn, "74x556")
        dest = ROOT / "usage" / ALU / "index.md"
        anchor = f"- [{following}]"
        replace(dest, anchor, line + "\n" + anchor)

    for old, new in [("100 / 118", "99 / 117"), ("32 / 35", "31 / 32"), ("29 / 36", "31 / 40")]:
        replace("usage/index.md", f"| {old} |", f"| {new} |")

    # 未設計一覧では 559 だけが外形未確認。DIP の有無を変更しない。
    remaining = "pcb-demo/_carrier/remaining.md"
    for old, new in [(f"`{FF}`（100）", f"`{FF}`（99）"), (f"`{COUNT}`（33）", f"`{COUNT}`（31）"),
                     (f"`{ALU}`（26）", f"`{ALU}`（29）"), ("74x274、", ""), ("74x508、74x516、", ""),
                     ("74x261、74x281", "74x261、74x274、74x281"), ("74x485、74x557", "74x485、74x508、74x516、74x557")]:
        replace(remaining, old, new)
    unknown = f"- `{COUNT}`（1） 74x559"
    other = "- `09_registers`（1） 74x388"
    replace(remaining, unknown + "\n" + other, other + "\n" + unknown.replace(COUNT, ALU))

    # 旧 LS 表記品のスタブに S274 の仕様や配線を流用しない。
    stub = ROOT / "pcb-demo" / FF / "74x274"
    for name in ("README.md", "74x274.kicad_sch", "74x274.kicad_pcb", "74x274.kicad_sym"):
        if not name.endswith(".kicad_sym"):
            replace(stub / name, FF, ALU)
        for before, after in STUB_LABELS:
            replace(stub / name, before, after)
    replace(stub / "74x274.kicad_sch", "フリップフロップ/ラッチ 基本動作デモ", "旧デモ（照合保留・配線不可）")
    replace(stub / "README.md", "## IC 情報",
            "> **照合保留**　乗算器の動作例は SN74S274N 用です。この雛形の SN74LS274N には適用できません。\n\n## IC 情報")
    demo = f"usage/{FF}/74x274/01_basic_function_demo.md"
    replace(demo, "# 74x274 フリップフロップ/ラッチ 基本動作デモ", "# 74x274 旧デモ（SN74LS274N、照合保留）")
    replace(demo, "クロック信号とデータ入力でフリップフロップの記憶動作を確認します。",
            "この旧デモの記憶動作は未確認で、配線には使えません。乗算器 SN74S274N の動作例は型番ページを参照してください。")
    for path in ("pcb-demo/index.md", f"pcb-demo/{FF}/index.md"):
        original = (ROOT / path).read_text(encoding="utf-8")
        line = next(line for line in original.splitlines() if line.startswith("| [74x274]"))
        replace(path, line + "\n", "")
        dest = ROOT / path.replace(FF, ALU)
        line = line.replace(FF, ALU)
        for before, after in STUB_LABELS:
            line = line.replace(before, after)
        replace(dest, "| [74x283]", line + "\n" + "| [74x283]")
    for cat, old, new in [(FF, 30, 29), (ALU, 8, 9)]:
        prefix = f"[{cat}]({cat}/index.md)"
        replace("pcb-demo/index.md", f"{prefix} | {old} |", f"{prefix} | {new} |")
        replace("pcb-demo/index.md", f"{prefix}  ({old} 件)", f"{prefix}  ({new} 件)")

    for cat in (FF, COUNT, ALU):
        file = CATEGORIES / f"{cat}.json"
        rows = json.loads(file.read_text(encoding="utf-8"))
        if any(dict(row, Category=cat) != parts[row["PartNumber"]] for row in rows):
            raise ValueError(f"{file.name} の内容がマスターと異なります")
        rows = [r for r in rows if r["PartNumber"] not in OLD]
        if cat == ALU:
            for pn in OLD:
                rows.append({k: v for k, v in parts[pn].items() if k != "Category"})
            rows.sort(key=lambda r: pn_sort_key(r["PartNumber"]))
        edits[file] = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    for pn, cat in OLD.items():
        old = f'"PartNumber": "{pn}",\n    "Category": "{cat}"'
        replace(MASTER, old, old.replace(cat, ALU))

    for src, dst in moves.items():
        print(f"{src.relative_to(ROOT)} -> {dst.relative_to(ROOT)}")
    print(f"{len(edits)} ファイルを更新" + ("" if args.apply else "（確認のみ）"))
    if args.apply:
        for path, text in edits.items():
            if b"\r\n" in path.read_bytes():
                text = text.replace("\n", "\r\n")
            path.write_bytes(text.encode("utf-8"))
        for src, dst in moves.items():
            src.rename(dst)


if __name__ == "__main__":
    main()
