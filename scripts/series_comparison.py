"""3 コレクションとの照合。既定はサブモジュールを読み、比較表と動作例を検査する。"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = [
    ("seriesK1", "K155SeriesCollection", "K1"),
    ("seriesTeslaMH", "TeslaMHSeriesCollection", "tesla_mh"),
    ("seriesVariousDIP", "VariousDIPSeriesCollection", "various_dip"),
]
TITLE = "他系列との機能比較"
BLOCK = re.compile(r"\n<!-- series-comparison -->\n.*?\n<!-- /series-comparison -->\n", re.S)


def match(rows, children, leads):
    """空の番号も保持。4000 系の逆向きの照合は専用検査で行う。"""
    groups = {n: [[], [], [], []] for n in rows}

    def append(n, i, part):
        if n not in rows or part in groups[n][i]:
            raise ValueError(f"{part} → {n} が未収録または重複")
        groups[n][i].append(part)

    for i, items in enumerate(children):
        for item in items:
            for n in item.get("CompatiblePartNumbers", []):
                if i != 1 or n.startswith("74x"):
                    append(n, i, item["PartNumber"])
    for lead in leads:
        append(lead["GenericPartNumber"], 3, lead["PartNumber"])
    for n, (cyrillic, _, dip, _) in groups.items():
        actual = [p for p in rows[n].get("CompatiblePartNumbers", []) if not re.fullmatch(r"4[0-9]{3,4}", p)]
        if sorted(actual) != sorted(cyrillic + dip):
            raise ValueError(f"{n} の双方向参照を確認")
    return groups


def guide(rows, groups):
    covered = sum(any(lists) for lists in groups.values())
    totals = [sum(bool(group[i]) for group in groups.values()) for i in range(4)]
    lines = [
        "# 74 系の番号から他系列を探す", "",
        f"全 {len(rows)} 番号のうち、調査候補を含めて **{covered} 番号**に対応が見つかりました。"
        f"残る {len(rows)-covered} 番号は今回の資料で未確認です。", "",
        f"[キリル](../seriesK1/usage/checklist.md) {totals[0]} 番号、"
        f"[TESLA MH](../seriesTeslaMH/usage/checklist.md) {totals[1]} 番号、"
        f"[汎用 DIP](../seriesVariousDIP/usage/compatible.md) は登録品 {totals[2]} 番号、"
        f"外形未確認の候補 {totals[3]} 番号です。系列間に重なりがあります。", "",
        "左端の番号を開き「他系列との機能比較」を展開すると個別資料へ移れます。"
        "キリル型番には対照表による参考情報、TESLA には生産予定品・調査候補を含みます。"
        "同一行の品種の相互交換、端子、電圧、タイミングの一致を保証しません。", "",
        "— は対応未確認を示します。候補欄の表記は所持数や独立した製品数には数えません。"
        " [照合・再生成方法](../README.md#互換番号)", "",
        "| 74 系 | キリル型番 | TESLA MH | 汎用 DIP 登録品 | 汎用 DIP 調査候補 |",
        "|---|---|---|---|---|",
    ]
    for n, row in rows.items():
        link = f"[{n}](../usage/{row['Category']}/{n}/{n}.md)"
        lines.append("| " + " | ".join([link] + ["、".join(g) or "—" for g in groups[n]]) + " |")
    return "\n".join(lines) + "\n"


def block(n, lists, latin):
    if not any(lists):
        return ""
    lines = ["", "<!-- series-comparison -->", "<details>", f"<summary>{TITLE}</summary>", "",
             "機能や番号を比較するための候補です。外形・端子・定格は実型番ごとに照合してください。", ""]
    for i, (title, parts) in enumerate(zip(("キリル型番", "TESLA MH", "汎用 DIP"), lists[:3])):
        if not parts:
            continue
        base = f"../../../{MODULES[i][0]}/usage"
        links = []
        for p in parts:
            label = f"{p} / {latin[p]}" if i == 0 else p
            slug = p.replace("/", "_")
            links.append(f"[{label}]({base}/parts/{slug}/{slug}.md)")
        if i == 0:
            title = f"[{title}]({base}/checklist.md#{n.lower()})"
        lines.extend([f"- **{title}**　" + "、".join(links)])
    if lists[3]:
        lines.append("- **[外形未確認の候補](../../../seriesVariousDIP/usage/compatible.md)**　" + "、".join(lists[3]))
    lines += ["", "[全番号の比較表](../../../docs/series-comparison.md)", "", "</details>",
              "<!-- /series-comparison -->", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--siblings", action="store_true")
    args = parser.parse_args()
    roots = [ROOT.parent / name if args.siblings else ROOT / module for module, name, _ in MODULES]
    children = []
    for folder, (_, _, stem) in zip(roots, MODULES):
        path = folder / "overview" / f"{stem}_series_ic_overview.json"
        if not path.is_file():
            parser.error(f"{path} がありません。サブモジュールを初期化するか --siblings を指定してください")
        children.append(json.loads(path.read_bytes()))
    leads = json.loads((roots[2] / "overview/compatible_part_numbers.json").read_bytes())
    items = json.loads((ROOT / "overview/7400_series_ic_overview.json").read_bytes())
    rows = {r["PartNumber"]: r for r in items}
    categories = [dict(r, Category=p.stem) for p in (ROOT / "overview/categories").glob("*.json")
                  for r in json.loads(p.read_bytes())]
    if (len(rows) != len(items) or len(categories) != len(rows)
            or {r["PartNumber"]: r for r in categories} != rows):
        raise ValueError("74 系の分類別データがマスターと一致しません")
    groups = match(rows, children, leads)
    latin = {r["PartNumber"]: r["LatinPartNumber"] for r in children[0]}
    outputs = {ROOT / "docs/series-comparison.md": guide(rows, groups)}
    for n, lists in groups.items():
        for folder, parts in zip(roots, lists[:3]):
            for part in parts:
                slug = part.replace("/", "_")
                page = folder / "usage/parts" / slug / f"{slug}.md"
                if not page.is_file():
                    raise FileNotFoundError(page)
        path = ROOT / "usage" / rows[n]["Category"] / n / f"{n}.md"
        old = path.read_text(encoding="utf-8")
        if not any(lists) and "<!-- series-comparison -->" not in old:
            continue
        clean = BLOCK.sub("", old)
        if "<!-- series-comparison -->" in clean or "<!-- /series-comparison -->" in clean:
            raise ValueError(f"{n} の比較欄が壊れています")
        heading = re.search(r"^- \*\*レア度\*\*.*\n", clean, re.M)
        if not heading:
            raise ValueError(f"{n} の概要を確認")
        pos = heading.end()
        body = clean[:pos] + block(n, lists, latin) + clean[pos:]
        if body != old:
            outputs[path] = body
    changed = [p for p, data in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != data]
    if args.apply:
        for p in changed:
            p.write_text(outputs[p], encoding="utf-8")
    elif changed:
        raise SystemExit(f"比較表・動作例に差分 {len(changed)} 件。先頭 {changed[0]}")
    print(f"{len(rows)} 番号中 {sum(any(g) for g in groups.values())} 番号に対応。差分 {len(changed)} 件")


if __name__ == "__main__":
    main()
