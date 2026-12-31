"""BENCH SMT R2。手実装版と端子・論理・座標系を共用し、別の空ディレクトリに出力。"""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

import pcbnew as pcb
import generate_preflight as r1
import generate_specimen_tile as tile

CCP8 = ("SN74S181NC", "SN74S182N", "SN74284N", "SN74285N", "SN74ALS05AN",
        "CD74HCT154E", "SN74ALS521N", "SN74ALS760N", "SN74S124N", "SN74141N")
OTHER = tuple(n for n in r1.SPECS if n not in CCP8)
LIB = dict(r1.PARTS)
LIB.update({
    "fuse": ("Device:Polyfuse", "Fuse:Fuse_1206_3216Metric"),
    "pmos": ("Transistor_FET:Q_PMOS_GSD", "Package_TO_SOT_SMD:SOT-23"),
    "bulk": ("Device:C", "Capacitor_SMD:C_1210_3225Metric"),
    "cap": ("Device:C", "Capacitor_SMD:C_0603_1608Metric"),
    "sw": ("Switch:SW_SPDT", "BenchSMT:" + tile.SW_FP),
    "tp": ("Connector:TestPoint", "BenchSMT:TestPoint_Pad_D2.0mm"),
    "led": ("Device:LED", "LED_SMD:LED_0603_1608Metric"),
    "r": ("Device:R", "Resistor_SMD:R_0603_1608Metric"),
})
# 抵抗は UNI-ROYAL 0603 ±1%。同一形状でも容量・定格・温度特性まで固定する。
RES = {
    "3k3": ("3301", "C22978"), "4k7": ("4701", "C23162"),
    "1k5": ("1501", "C22843"), "1k": ("1001", "C21190"),
    "10k": ("1002", "C25804"), "330": ("3300", "C23138"),
    "680": ("6800", "C23228"), "7k5": ("7501", "C23234"),
    "20k": ("2002", "C4184"),
}
ORDER = {
    "fuse": ("500mA/24V", "C2984676"),
    "pmos": ("AO3401A", "C15127"),
    "bulk": ("GRM32ER61C476KE15L", "C77101"),
    "100n": ("CC0603KRX7R9BB104", "C14663"),
    "10n": ("0603B103K500NT", "C57112"),
    "22n": ("CL10B223KB8NNNC", "C21122"),
    "1n": ("0603CG102J500NT", "C1636"),
    "led": ("KT-0603B", "C2288"),
    "sw": ("MSS12C02LS-BB2.0", "C3008585"),
}
ORDER.update({v+" 1%": ("0603WAF"+code+"T5E", lcsc) for v, (code, lcsc) in RES.items()})


def fields_for(parts):
    fields = {}
    for ref, (kind, value, *_) in parts.items():
        if ref == "U1" or kind in ("tp", "power", "link"):
            continue
        mpn, code = ORDER[value if kind in ("r", "cap") else kind]
        fields[ref] = [("MPN", mpn), ("LCSC Part #", code)]
    return fields


def design(part):
    h, parts, fan, notes = r1.design(part)
    # R1 のソケットから TP までのファンアウトだけを継承する。
    traces, vias, legends = [], [], []
    def line(net, *pts, width=.35):
        traces.append((net, pts, width))

    def ground(a, b):
        line("GND", a, b, width=.5)
        vias.append(b)

    def place(ref, x, y, angle):
        kind, value, nets, _, sch = parts[ref]
        parts[ref] = kind, value, nets, (x, y, angle), sch

    # J1.1 → PTC → Q1.D → Q1.S → JP1.1。G は GND。逆流・過電圧の遮断はしない。
    del parts["D1"]
    parts["F1"] = ("fuse", "PTC 0.5A", ["VIN", "VF"], (63, 9.27, 0), (47, 25))
    parts["Q1"] = ("pmos", "AO3401A", ["GND", "VM", "VF"], (77, 9.27, 180), (77, 25))
    parts["C2"] = ("bulk", "47u 16V", ["VCC", "GND"], (108, 9, 0), (176, 25))
    line("VIN", (53, 8), (57, 8), (58.27, 9.27), (61.6, 9.27), width=.85)
    line("VF", (64.4, 9.27), (76.0625, 9.27), width=.6)
    line("VM", (77.9375, 8.32), (98.68, 8.32), (99, 8), width=.6)
    ground((77.9375, 10.22), (80, 10.22))
    ground((109.475, 9), (111, 9))
    legends.extend([(part, 26, 8, 1.6), ("BENCH SMT  R2", 26, 12, 1.1),
                    ("-    +", 50.46, 15, 1.2), ("J1", 42, 8, 1),
                    ("F1  0.5A", 63, 13, 1), ("Q1", 77, 13, 1),
                    ("JP1  mA", 100, 15, 1), ("C2", 108, 13, 1), ("J2 GND", 124, 14, 1)])
    legends.extend(t for t in notes if t[2] == h-5 or t[0].startswith("U1 "))
    _, _, socket, (ux, top, _), _ = parts["U1"]
    pins = r1.SPECS[part]["pins"]
    n = len(socket)
    gap = 70-ux
    for net, pts, width in fan:
        if abs(abs(pts[-1][0]-70)-31) < .001 and abs(abs(pts[0][0]-70)-gap) < .001:
            line(net, *pts, width=width)
    for i, pin in enumerate(socket, 1):
        if pin != "VCC":
            continue
        ref = "C3" if part == "SN74S124N" and i == 15 else "C1"
        if i == n:
            x, y, direction = 70+gap, top-4.7, -1
            supply = (70+gap, top)
        else:
            direction = -1 if i <= n//2 else 1
            x = 70+direction*(gap+4.7)
            y = top+2.54*(i-1 if direction == -1 else n-i)
            supply = (70+direction*gap, y)
        place(ref, x+.775*direction, y, 180 if direction < 0 else 0)
        line("VCC", supply, (x, y), width=.7)
        ground((x+1.55*direction, y), (x+2.95*direction, y))
        legends.append((ref, x+3.5 if i == n else x+6*direction, y, 1))

    for k in range(1, n+1):
        side = -1 if k <= n//2 else 1
        row = k-1 if side == -1 else n-k
        y = 27.5+row*9
        a = 0 if side > 0 else 180
        def x(distance):
            return 70+side*distance
        def tag(text, dx, dy=0):
            legends.append((text, x(dx), y+dy, 1.0))
        name = pins[str(k)]["name"]
        kind = pins[str(k)]["dir"]
        rk, rs = f"R{k}", f"R{k+30}"
        j, sw = f"J{k+10}", f"SW{k}"
        if kind == "nc":
            tag(f"{k:02} NC", 24)
            continue
        if kind == "passive":
            first = (5 if side < 0 else 1) if part == "SN74LS221N" else 3
            center = top+(first+.5)*2.54
            offset = -1 if row == first else 1
            y = center+offset*2.5
            if row == first:
                ref = "C4" if side < 0 else "C5"
                place(ref, x(10), center, -90)
                tag(ref, 10, -.8)
            line(name, (x(gap), top+row*2.54), (x(10), center+offset*.775), (x(15), y))
            if rk in parts:
                place(rk, x(35.825), y, a)
                line(name, (x(15), y), (x(35), y))
                tag(rk, 40)
            tag(f"{k:02} {name}", 23)
            continue
        tag(f"{k:02} {name}", 23.5)
        if rk in parts:
            place(rk, x(35.825), y-3.25, a)
            line(name, (x(31), y), (x(35), y), (x(35), y-3.25))
            tag(rk, 31, -3.25)
        if kind == "input" and sw in parts:
            # 1 と共通端子 2 を同じネットにし、3 だけを接地する。
            parts[sw] = "sw", "LOW", [sw, sw, "GND"], (x(55), y, a), parts[sw][-1]
            place(j, x(41.73), y, 90*side)
            line(name, (x(35), y), (x(41.73), y))
            line(sw, (x(44.27), y), (x(47), y),
                 (x(50), y-side*3.15), (x(52.75), y-side*3.15),
                 (x(52.75), y-side*1.8), (x(55.75), y-side*1.8))
            ground((x(57.25), y-side*1.8), (x(57.25), y-side*3.6))
            tag(j, 43, -3.8)
            tag("1", 39, -1.65*side)
            tag("H", 49)
            tag("L", 61)
            tag(sw, 65)
        elif rs in parts:
            place(rs, x(43.825), y, a)
            if rk not in parts:
                line(name, (x(31), y), (x(35), y))
            line(name, (x(35), y), (x(43), y))
            tag(rs, 43.825, -2.25)
            if kind == "bidirectional":
                place(j, x(54.73), y, 90*side)
                line(f"EXT{k}", (x(44.65), y), (x(54.73), y))
                tag(j, 64)
                tag("1", 51, -1.65*side)
            elif parts[rs][2][1] == "GND":
                ground((x(44.65), y), (x(46.25), y))
            else:
                ref = f"D{k+10}"
                place(ref, x(55), y, a)
                line(f"K{k}", (x(44.65), y), (x(54.2125), y))
                tag(ref, 61)
    return h, parts, traces, legends, vias


def make_library(root):
    lib = root / "BenchSMT.pretty"
    lib.mkdir(exist_ok=True)
    for source in [tile.ROOT / "pcb-demo/_carrier/Specimen.pretty" / (tile.SW_FP+".kicad_mod"),
                   tile.KICAD_FP / "TestPoint.pretty/TestPoint_Pad_D2.0mm.kicad_mod",
                   tile.KICAD_FP / "MountingHole.pretty/ToolingHole_1.152mm.kicad_mod"]:
        text = source.read_text(encoding="utf-8").replace(
            "/../../Specimen.3dshapes/", "/../../_carrier/Specimen.3dshapes/")
        if source.name.startswith("ToolingHole"):
            text = text.replace("solder_mask_margin 0.074", "solder_mask_margin 0.148")
            text = text.replace("1.3mm solder mask", "1.448mm solder mask")
        if source.name.startswith("TestPoint"):
            text = text.replace("(end 0 1.2)", "(end 0 1.3)")
        target = lib/source.name
        if target.exists():
            if target.read_text(encoding="utf-8") != text:
                raise ValueError(target)
        else:
            target.write_text(text, encoding="utf-8", newline="\n")
    return lib


def layout(part, h, parts, traces, legends, vias, path, fields, local, *, library=LIB, keepouts=(), bank=None):
    board = pcb.NewBoard(str(path))
    nets = {}
    def point(x, y):
        return tile.V(x, y)

    for ref, (kind, value, labels, (x, y, angle), _) in parts.items():
        lib, name = library[kind][1].split(":")
        fp = tile.load_fp(local if lib == "BenchSMT" else tile.KICAD_FP/(lib+".pretty"), name)
        fp.SetFPID(pcb.LIB_ID(lib, name))
        fp.SetReference(ref)
        fp.SetValue(value)
        fp.Reference().SetVisible(False)
        fp.SetPath(pcb.KIID_PATH("/"+tile.uid(part, ref)))
        fp.SetSheetname("/")
        fp.SetSheetfile(path.with_suffix(".kicad_sch").name)
        fp.SetPosition(point(x, y))
        fp.SetOrientationDegrees(angle)
        for key, text in fields.get(ref, []):
            fp.SetField(key, text)
            fp.GetField(key).SetVisible(False)
        if ref not in fields:
            fp.SetAttributes(fp.GetAttributes() | pcb.FP_EXCLUDE_FROM_POS_FILES)
        board.Add(fp)
        numbers = set()
        for pad in fp.Pads():
            num = pad.GetNumber()
            if kind == "sw" and num in ("", "SH"):
                continue
            numbers.add(int(num))
            label = labels[int(num)-1]
            if label not in nets:
                net_name = f"unconnected-(U1-Pin_{num}-Pad{num})" if label.startswith("NC") else "/"+label
                nets[label] = pcb.NETINFO_ITEM(board, net_name)
                board.Add(nets[label])
            pad.SetNet(nets[label])
        if numbers != set(range(1, len(labels)+1)):
            raise ValueError((part, ref, numbers))
    for site, (x, y) in (vias if bank else (("GND", xy) for xy in vias)):
        v = pcb.PCB_VIA(board)
        v.SetPosition(point(x, y))
        v.SetWidth(pcb.FromMM(.7))
        v.SetDrill(pcb.FromMM(.3))
        v.SetNet(nets[site])
        board.Add(v)
    tooling = bank.tooling if bank else ((13, 5), (127, h-5))
    for i, xy in enumerate(tooling, 1):
        name = "ToolingHole_1.152mm"
        hole = tile.load_fp(local, name)
        hole.SetFPID(pcb.LIB_ID("BenchSMT", name))
        hole.SetReference(f"TH{i}")
        hole.Reference().SetVisible(False)
        hole.SetAttributes(pcb.FP_EXCLUDE_FROM_BOM | pcb.FP_EXCLUDE_FROM_POS_FILES | pcb.FP_BOARD_ONLY)
        hole.SetPosition(point(*xy))
        board.Add(hole)
        for layer in (pcb.F_Cu, pcb.B_Cu):
            area = pcb.ZONE(board)
            area.SetIsRuleArea(True)
            area.SetLayer(layer)
            area.SetDoNotAllowZoneFills(True)
            area.SetDoNotAllowPads(False)
            area.SetDoNotAllowFootprints(False)
            poly = area.Outline()
            poly.NewOutline()
            for dx, dy in ((-1,-1), (1,-1), (1,1), (-1,1)):
                p = hole.GetPosition()+tile.V(dx, dy)
                poly.Append(p.x, p.y)
            board.Add(area)
    for x0, y0, x1, y1 in keepouts:
        area = pcb.ZONE(board)
        area.SetIsRuleArea(True)
        area.SetLayer(pcb.F_Cu)
        area.SetDoNotAllowZoneFills(True)
        area.SetDoNotAllowFootprints(False)
        area.SetDoNotAllowTracks(False)
        area.SetDoNotAllowPads(False)
        poly = area.Outline()
        poly.NewOutline()
        for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
            p = point(x, y)
            poly.Append(p.x, p.y)
        board.Add(area)
    if bank:
        bank.finish(board, nets, traces, legends, path)
    else:
        r1.finish_board(board, nets, h, traces, legends, point, path, smt=True)


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def assembly(folder, part):
    board = pcb.LoadBoard(str((folder/(part+".kicad_pcb")).resolve()))
    hand = [["Designator", "Description", "Footprint"]]
    groups = defaultdict(list)
    cpl = [["Designator", "Mid X", "Mid Y", "Layer", "Rotation"]]
    for fp in sorted(board.GetFootprints(), key=lambda f: f.GetReference()):
        if fp.GetAttributes() & pcb.FP_EXCLUDE_FROM_POS_FILES:
            ref = fp.GetReference()
            if ref == "U1" or ref.startswith("J"):
                hand.append([ref, "socket only" if ref == "U1" else fp.GetValue(),
                             str(fp.GetFPID().GetLibItemName())])
            continue
        code = fp.GetFieldText("LCSC Part #")
        if fp.GetLayer() != pcb.F_Cu or fp.IsDNP() or not fp.GetAttributes() & pcb.FP_SMD:
            raise ValueError(fp.GetReference())
        ref = fp.GetReference()
        groups[fp.GetFieldText("MPN"), str(fp.GetFPID().GetLibItemName()), code].append(ref)
        pos = fp.GetPosition()
        cpl.append([ref, f"{pcb.ToMM(pos.x):.6f}", f"{-pcb.ToMM(pos.y):.6f}",
                    "Top", f"{fp.GetOrientationDegrees()%360:.6f}"])
    bom = [["Comment", "Designator", "Footprint", "LCSC Part #"]]
    for (mpn, footprint, code), refs in sorted(groups.items()):
        bom.append([mpn, ",".join(refs), str(footprint), code])
    write_csv(folder/"hand.csv", hand)
    write_csv(folder/"bom.csv", bom)
    write_csv(folder/"cpl.csv", cpl)


def order_sheet(folder, part):
    """初回の未承認チェックリストだけを生成。既存の承認記録には触れない。"""
    spec = r1.SPECS[part]
    height, parts, *_ = r1.design(part)
    source = spec["source"]
    vcc = [str(i) for i, net in enumerate(parts["U1"][2], 1) if net == "VCC"]
    gnd = [str(i) for i, net in enumerate(parts["U1"][2], 1) if net == "GND"]
    notes = "CLOCK_DISPLAY.md" if part in ("SN74S124N", "SN74141N") else (
        "CCP16.md" if part in OTHER and part not in ("TC74HC173AP", "SN74HC193N") else "README.md")
    caution = {
        "SN74141N": "5 V 模擬負荷のみ。管・高電圧は接続禁止。",
        "SN74S124N": "出力側と発振側を別々に測定。FC・RNG は外部駆動禁止。CX は測定禁止。",
        "SN74LS221N": "外部の単一エッジで試験。通電中は C・RC 端子に触れない。",
        "SN74ALS218": "ICC 未確定。S1・S2 と書込み禁止を確認し、電源評価まで保留。",
    }.get(part, "")
    if any(pin["dir"] == "bidirectional" for pin in spec["pins"].values()):
        caution += " EXT に短絡片を付けない。外部治具と DUT の駆動を排他制御する。"
    if any(pin["dir"] == "tri_state" for pin in spec["pins"].values()):
        caution += " Z は分圧点と解放時の応答を計測。論理入力にはつながない。"
    manual = ", ".join(sorted(ref for ref in parts if ref.startswith("J") or ref == "U1"))
    text = f"""# {part}　BENCH R2 の確認票

**発注・通電保留**　140 × {height} mm・単体・上面実装案。[共通手順](../README.md) と [発注チェックリスト](../../ORDER_CHECKLIST.md) を併用する。

- [ ] [原本]({source['url']}) pp. {source['pages']} と刻印、ピン 1、列間、変換ソケットの可動域を照合。U1 の VCC は {', '.join(vcc)}、GND は {', '.join(gnd)}。
- [ ] 電源案を所有者が確認。電流制限、上限電圧、負荷、計器の降下と逆給電対策を記録。
- [ ] 同じ版の [基板]({part}.kicad_pcb) と [回路図]({part}.kicad_sch) を再検査。除外・未確認事項を審査。
- [ ] [製造 ZIP]({part}-R2.zip) の外形、穴、銅箔とマスクを確認。[BOM](bom.csv)・[CPL](cpl.csv) と上面プレビューで部品番号、極性、回転、欠品を照合。
- [ ] [手実装](hand.csv) への分離を確認。{manual}。DUT と ZIF アダプタは実装対象外。
- [ ] [動作手順](../../_preflight/{notes}) の外部治具・負荷を確認。{caution.strip()}
- [ ] 所有者が最終見積もりと発注可否を確認。受領後は無通電検査から始め、通電承認を別に記録。
"""
    with (folder/"ORDER.md").open("x", encoding="utf-8", newline="\n") as f:
        f.write(text)


def generate(part, root):
    root.mkdir(parents=True, exist_ok=True)
    local = make_library(root)
    directory = root/part
    directory.mkdir()
    (directory/"fp-lib-table").write_text(
        '(fp_lib_table (version 7)\n  (lib (name "BenchSMT")(type "KiCad")'
        '(uri "'+"$"+'{KIPRJMOD}/../BenchSMT.pretty")(options "")(descr "SMT R2")))\n', encoding="utf-8")
    h, parts, traces, legends, vias = design(part)
    fields = fields_for(parts)
    path = directory/part
    r1.schematic(part, parts, path.with_suffix(".kicad_sch"), library=LIB, fields=fields)
    tile.write_pro(path.with_suffix(".kicad_pro"))
    layout(part, h, parts, traces, legends, vias, path.with_suffix(".kicad_pcb"), fields, local)
    assembly(directory, part)
    order_sheet(directory, part)
    print(part, len(fields), "SMT", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("parts", nargs="+", choices=[*r1.SPECS, "ccp8", "others", "all"])
    options = parser.parse_args()
    for arg in options.parts:
        for part in {"ccp8": CCP8, "others": OTHER, "all": CCP8+OTHER}.get(arg, (arg,)):
            generate(part, options.out)
