"""3 機種の公開カードと候補資料を読み、試験基板との対応を機械照合する。"""
import argparse
import csv
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "pcb-demo/_preflight"
TILES = ROOT / "pcb-demo/_carrier/tiles"
REPORT = BENCH / "CPU_DIP.md"


def read(path):
    return path.read_text(encoding="utf-8-sig")


@lru_cache(maxsize=None)
def data(path):
    return json.loads(read(path))


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], encoding="utf-8").strip()


def devices(root, pattern):
    out = defaultdict(lambda: defaultdict(set))
    files = sorted((root / "hw/cards").glob(pattern))
    if not files:
        raise ValueError(root)
    for path in files:
        for comp in data(path)["components"]:
            if not comp.get("part", "").startswith("74x") and not comp["ref"].startswith("U"):
                continue
            # 備考を転記しない。公開設計で指定された型番トークンだけを許す。
            name = comp["device"].split("（", 1)[0]
            if not re.fullmatch(r"[0-9A-Z-]+", name):
                raise ValueError((path, comp["ref"]))
            out[comp["part"]][name].add(path.parent.name)
    return out


def pin_types(spec):
    return [spec["pins"][str(k)]["dir"] for k in range(1, len(spec["pins"])+1)]


def tile_match(part, specs, catalog):
    # パネルや混載に依存せず、同じ汎用番号の単体だけを参照する。
    if part not in catalog:
        return "—"
    tile = catalog[part]
    board = ROOT / tile["board"]
    files = [board, ROOT / tile["schematic"], board.parent / (part + "_bom.csv")]
    if not all(f.is_file() for f in files):
        raise ValueError(f"{part} の保存成果物が不足")
    spec = data(ROOT / tile["pinspec"][0])
    with files[2].open(encoding="utf-8-sig") as stream:
        bom = {ref: row["Comment"] for row in csv.DictReader(stream)
               for ref in row["Designator"].split(",")}
    for c in tile["contacts"]:
        if c.get("cell") == "switch" and bom.get(c["series_resistor"]) != "220":
            raise ValueError(part + " 入力抵抗を再評価")
        if c.get("led") and bom.get(c["led"]["resistor"]) != "4.7k":
            raise ValueError(part + " 表示負荷を再評価")
    pins = pin_types(spec)
    contacts = {c["pin"]: c["dir"] for c in tile["contacts"] if c.get("pin")}
    if len(contacts) != len(pins) or pins != [contacts[i+1] for i in range(len(pins))]:
        raise ValueError(f"{part} タイルの端子定義と一覧が不一致")

    def compare(key, s):
        if pin_types(s) != pins:
            return key + "差異"
        names = [s["pins"][k]["name"] for k in spec["pins"]]
        return key + ("名称" if names == [p["name"] for p in spec["pins"].values()] else "方向")

    match = "・".join(compare(key, s) for key, s in specs.items())
    return f"[{match or '未照合'}](../_carrier/tiles/{part}/)"


TESTS = {
    "00 02 04 08 10 11 20 21 27 30 32 86 4002 4075": "各ゲートの全入力、他ゲート保持",
    "17": "出力の開放と電流。別型番の同定が先",
    "05": "6 出力の吸込み・開放",
    "14 132": "両方向のしきい値と波形整形",
    "74 75 109 112 173 174 175 273 374 377 573 574": "初期化・取込み・保持、許可と出力解放の有無",
    "89 189 170 670 218": "全番地の交互パターン・隣接保持・極性",
    "169": "同期ロード・上下計数・保持・桁上がり",
    "93 161 163 193 393 4017 4040 4060": "外部単発・分周・桁境界・リセット",
    "124 221": "専用の外付け定数で周波数・幅を測る",
    "138 139 154 155 156": "全番地と禁止、単独選択と解除",
    "141": "低圧専用。0〜9 と無効入力。高圧禁止",
    "148": "全入力の優先順位・連結信号",
    "151 153 157 251 257": "各入力単独選択・禁止・出力解放の有無",
    "181 182": "全選択と 4・8・12 bit 桁上がり",
    "164 595": "シリアル取込み、リセット、各段出力",
    "259": "各番地書込みと非選択出力の保持",
    "240 241 244 540 541 760": "群ごとの許可・極性・解放と表示負荷",
    "245 299 416": "方向・出力解放・切替中の競合。専用治具",
    "283": "両加数とキャリー全組、桁境界",
    "284 285": "各 256 組と上下の積を結合",
    "582": "BCD 加減算と変換の下位桁。桁出力と一致は別記",
    "385 516 556 1017": "採用・外形確定後に演算列と境界を確定",
    "414": "優先順位と解除。採用まで保留",
    "521 688": "一致、1 bit 差の全位置、禁止、実装後再試験",
}
TEST = {"74x"+n: text for keys, text in TESTS.items() for n in keys.split()}


def proposals(cpu):
    """候補は設計上の型番・原資料の場所だけを使い、採用や互換を示さない。"""
    records = defaultdict(lambda: defaultdict(set))
    drafts = git(cpu, "ls-files", "work-in-progress/*/card*.json").splitlines()
    for rel in drafts:
        path = cpu / rel
        if not re.fullmatch(r"card\d*\.json", path.name):
            continue
        for item in data(path)["components"]:
            if not item.get("part", "").startswith("74x"):
                continue
            part = item["part"].removesuffix("-ISO")
            dev = item["device"].split("（")[0]
            if not re.fullmatch(r"[0-9A-Z-]+(?: 級)?|型番未定", dev):
                raise ValueError((path, item["ref"]))
            label = re.sub(r"^\d{4}-\d{2}-\d{2}_", "", path.parent.name)
            records[part][dev].add(label)
    # 机上試験、対照案の文中に現れる番号を別途収録。購入情報は読まない。
    for rel, parts in [
        ("23_pmem_sdp/compare_1228.md", "00 08 10 21 32 541 573 688 74"),
        ("24_loader_mark16/README.md", "20 259 4075 540"),
        ("24_side_check/README.md", "4017"),
        ("25_sram_seq/README.md", "04 164"),
        ("28_resume_hold/README.md", "377 4040"),
        ("23_pmem_sdp/README.md", "112"),
        ("24_entry3_dr/README.md", "75"),
    ]:
        text = read(cpu / ("work-in-progress/2026-12-" + rel))
        for number in parts.split():
            key = "74x" + number
            if not re.search(rf"{key}(?!\d)", text):
                raise ValueError((key, rel))
            records[key]["番号のみ"].add(rel.split("/")[0][3:])
    return records


def report(workspace):
    cpu, dec, base = [workspace / name for name in (
        "7400SeriesProcessor", "7400SeriesDecimalistProcessor", "BiQuinaryDecimalistStructure")]
    if git(dec, "rev-parse", "HEAD:structure") != git(base, "rev-parse", "HEAD"):
        raise ValueError("X5Y2DP と基底の参照版が異なる")
    c8 = devices(cpu, "*/card.json")
    for slot in data(cpu / "hw/builds/default.json")["assignments"]:
        if not slot["card"]:
            continue
        for device in slot["device"].split(" / "):
            if not any(slot["card"] in c8.get(part, {}).get(device, set()) for part in slot["parts"]):
                raise ValueError(slot["slot"])
    system = defaultdict(set)
    for block in data(cpu / "hw/system.json")["blocks"]:
        for part in block.get("parts", []) + [block.get("part")]:
            if part and part.startswith("74x"):
                system[part].add(block["card"])
    for entry in data(cpu / "hw/parts_non74.json")["parts"]:
        if entry["PartNumber"] in {"6264", "MAX691A"}:
            if not set(entry["Candidates"]).intersection(c8[entry["PartNumber"]]):
                raise ValueError(entry["PartNumber"])
    x = devices(base, "*/card.json")
    for key, group in devices(dec, "out/card.json").items():
        for device, locations in group.items():
            x[key][device].update(locations)
    c16 = {}
    inherit = read(cpu / "docs/design/INHERIT16.md")
    for label, part in re.findall(r"^\| ([^|]+?) \| (74x\d+) ×", inherit, re.M):
        c16.setdefault(part, set()).add(label)
    # 16-D16 (5) と REQUIREMENTS16 の 16-A23 がローダの古い 245 案に優先する。
    if "16-D16" not in inherit or "16-A23" not in read(cpu / "docs/design/REQUIREMENTS16.md"):
        raise ValueError("ローダ転送方向を再確認")
    c16["74x245"] = {"CPU 側への移設案"}
    c16["74x541"].add("ローダ")
    for num in ("414", "416"):
        if "74x"+num not in inherit:
            raise ValueError(num)
        c16["74x"+num] = {"I/O 換装案"}
    for part in re.findall(r"^.*?\| (?:LU|UR) (74x\d+) ×", read(cpu / "docs/design/7400sCCP16.md"), re.M):
        c16[part] = {"非 DIP 案" if part=="74x556" else "演算比較案"}
    # カードより新しい案・未実装の番号。詳細は同梱の出典別メモに残す。
    supplement = {"74x170": "表示案 D35", "74x670": "表示案 D35", "74x174": "パネル案"}
    drafts = proposals(cpu)
    for part, names in {"74x00": ["SN74HCT00N"], "74x174": ["SN74HC174N"],
                        "74x541": ["SN74HCT541N", "SN74AHCT541N"]}.items():
        for name in names:
            if not any(name in read(cpu / f"docs/design/{f}.md") for f in ("PANEL_OK","LOADER")):
                raise ValueError(name)
            drafts[part][name].add("操作・転送案")
    drafts["74x688"]["CD74HCT688E"].add("pmem_sdp")
    if set(c8) - set(TEST) - {"MAX691A", "6264"}:
        raise ValueError("新規の 74 系以外のカード部品を確認")
    numbers = sorted({k for k in set(c8)|set(system)|set(c16)|set(x)|set(supplement)|set(drafts)
                      if k.startswith("74x")}, key=lambda k: int(k[3:]))
    bench = {}
    designs = data(BENCH / "pins.json")
    for name, spec in designs.items():
        part = re.search(r"74[A-Z]*(\d+)", name)
        key = "74x" + part[1]
        if key not in numbers or not all((BENCH/name/f).is_file()
                                         for f in (name+".kicad_pcb", name+".kicad_sch", "bom.csv")):
            raise ValueError(name)
        if key in bench:
            raise ValueError(key)
        bench[key] = name
    catalog = {t["tile"]: t for t in data(TILES/"index.json")["tiles"]}
    rows = []
    counts = [0, 0, 0]
    for part in numbers:
        name = bench.get(part)
        specs = {}
        for code, repo in [("8",cpu),("X",base)]:
            path = repo/"hw/pinspec"/(part+".json")
            if path.is_file():
                specs[code] = data(path)
        if name:
            device = designs[name]
            candidate = device.get("candidate_for")
            if candidate and (candidate != part or part not in c16 or device["source"]["device"] != name):
                raise ValueError(part + " 候補の指定")
            check = pin_types(device)
            if (not specs and not candidate) or any(check != pin_types(s) for s in specs.values()):
                raise ValueError(part + " 端子方向")
        tile = tile_match(part, specs, catalog)
        board = f"[{name}]({name}/)" if name else "—"
        if name and designs[name].get("candidate_for"):
            board += "（試験候補）"
        counts[0 if name else 1 if tile != "—" else 2] += 1

        def printed(group):
            return "<br>".join(f"{key} ({', '.join(sorted(value))})" for key,value in sorted(group.items()))

        a = printed(c8.get(part, {})) or supplement.get(part) or "・".join(sorted(system.get(part, [])))
        if part in system and "loader" in system[part] and "loader" not in a:
            a += "<br>loader 案"
        d = printed(x.get(part, {})) or ("表示候補" if part=="74x141" else "")
        rows.append("|" + "|".join([part, a or "—", "・".join(sorted(c16.get(part, []))) or "—",
                                     d or "—", printed(drafts.get(part, {})) or "—", board, tile, TEST[part]]) + "|")
    metrics = (len(numbers), *counts, sum(k.startswith("74x") for k in c8), len(c16), len(x))
    print("番号・専用・既存のみ・未設計等・8カード・16候補・Xカード", metrics)
    return header(cpu, dec, base, metrics) + "\n".join(rows) + "\n"


def header(cpu, dec, base, metrics):
    total, dedicated, existing, gap, board8, plan16, boardx = metrics
    versions = "、".join(f"`{p.name} {git(p,'rev-parse','--short=8','HEAD')}`" for p in (cpu, dec, base))
    return f"""# 3 機種の DIP IC と試験基板の対応

[試験基板](README.md)・[対象の読み方と別治具](CPU_SCOPE.md)・[高度 IC の要件](PLAN.md)

設計元は {versions}。`python scripts/preflight_coverage.py --check` で照合する。生成元の設計判断を確認した後で `--write` を使う。

- 調査対象 **{total} 番号**の内訳は専用基板あり {dedicated}、既存タイルのみ {existing}、いずれもなし {gap}。機種をまたぐ同じ番号は一度だけ数える。比較・非 DIP・未確定も含む。個体の合否や、使用可能な実型番数を示す集計ではない。
- **8** は 7400sCCP8 のカード {board8} 番号に加えて未実装の役割・表示案を記載。**16** は 7400sCCP16 の継承・換装・比較 {plan16} 番号。**X** は X5Y2DP の out と基底 5 カードで {boardx} 番号、ほかに表示候補がある。括弧内はカード名。周辺案は採用の有無を表さない。
- 専用基板はリンクの実型番だけが対象。「試験候補」は CPU 採用品や既存カードとの適合未確認。タイル列はリンク先に保存基板・回路図・BOM があり、一覧と端子方向が対応したもの。8 と X の後の「名称」は CPU 側の端子名・方向が一致、「方向」は方向のみ一致。「未照合」は比較元がない。「差異」は使用保留。CPU 側の採用メーカーと同じか、負荷・速度が合うかは別に確認する。

|汎用番号|8 カード・役割|16 候補|X カード・役割|8 周辺案・比較|専用基板|タイル照合|試験項目案|
|---|---|---|---|---|---|---|---|
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, default=ROOT.parent)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = report(args.workspace)
    if args.write:
        REPORT.write_text(result, encoding="utf-8", newline="\n")
    elif read(REPORT) != result:
        raise SystemExit("CPU_DIP.md と設計元に差分あり。参照版と未確定事項を照合する")
