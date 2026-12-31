"""KiCad 10 同梱 Python。保存済み BENCH R1 / R2 と上面実装データを照合する。"""
import argparse
import csv
from collections import Counter
from math import ceil
from pathlib import Path
import re
from zipfile import ZipFile

import pcbnew as pcb
from audit_preflight import ROOT, check_reference_plane
from audit_tile_assembly import check_vias
import generate_bench_pcba as gen


def same(actual, expected, *where):
    if actual != expected:
        raise ValueError((*where, actual, expected))


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def rows_by_ref(rows):
    result = {}
    for row in rows:
        for ref in row["Designator"].split(","):
            if not ref or ref in result:
                raise ValueError(("missing or duplicate ref", ref))
            result[ref] = row
    return result


def check_tables(folder, smt, hand, fields):
    bom = rows_by_ref(table(folder/"bom.csv"))
    cpl = rows_by_ref(table(folder/"cpl.csv"))
    manual = rows_by_ref(table(folder/"hand.csv"))
    for name, actual, expected in [("BOM", bom, smt), ("CPL", cpl, smt), ("hand", manual, hand)]:
        same(set(actual), set(expected), folder.name, name)
    for ref, fp in hand.items():
        same(manual[ref]["Footprint"], str(fp.GetFPID().GetLibItemName()), ref)
        same(manual[ref]["Description"], "socket only" if ref == "U1" else fp.GetValue(), ref)
    for ref, fp in smt.items():
        mpn, code = (v for _, v in fields[ref])
        for key, value in fields[ref]:
            same(fp.GetFieldText(key), value, ref, key)
        b, c = bom[ref], cpl[ref]
        same((b["Comment"], b["LCSC Part #"], b["Footprint"]),
             (mpn, code, str(fp.GetFPID().GetLibItemName())), ref, "BOM")
        pos = fp.GetPosition()
        same((float(c["Mid X"]), float(c["Mid Y"]), c["Layer"], float(c["Rotation"])),
             (pos.x/1e6, -pos.y/1e6, "Top", fp.GetOrientationDegrees()%360), ref, "CPL")


def pins(fp):
    return {int(p.GetNumber()): p.GetNetname() for p in fp.Pads() if p.GetNumber().isdigit()}


def circuit(old, new):
    same(set(new), (set(old)-{"D1"}) | {"Q1"}, "R1/R2 refs")
    for ref, fp in new.items():
        if ref == "Q1":
            same(pins(fp), {1: "/GND", 2: "/VM", 3: "/VF"}, ref)
            same(fp.GetValue(), "AO3401A", ref)
            continue
        before = old[ref]
        expected = pins(before)
        if ref.startswith("SW"):
            expected = {1: expected[1], 2: expected[1], 3: expected[2]}
        same(pins(fp), expected, ref, "R1/R2 nets")
        same(fp.GetValue(), {"F1": "PTC 0.5A", "C2": "47u 16V"}.get(ref, before.GetValue()), ref)
        if ref == "U1" or ref.startswith("J"):
            same(str(fp.GetFPID().GetLibItemName()), str(before.GetFPID().GetLibItemName()), ref)
            same(fp.GetOrientationDegrees(), before.GetOrientationDegrees(), ref)
    same(pins(old["D1"]), {1: "/VM", 2: "/VF"}, "R1 D1")


def check_power_and_leds(board, parts):
    """自動解析の LED 電流制限と VM 直下の GND に関する指摘を現物パッド・銅箔で再確認。"""
    for ref, led in parts.items():
        if ref.startswith("D"):
            k = int(ref[1:])-10
            resistor = parts[f"R{k+30}"]
            same(pins(led), {1: f"/K{k}", 2: "/VCC"}, ref)
            same(pins(resistor), {1: pins(parts["U1"])[k], 2: f"/K{k}"}, ref)
            same(resistor.GetValue(), "4k7 1%", ref)
    planes = [z for z in board.Zones() if z.GetLayer() == pcb.B_Cu and z.GetNetname() == "/GND"]
    same(len(planes), 1, "B.Cu GND")
    fill = planes[0].GetFilledPolysList(pcb.B_Cu)
    contact = parts["JP1"].FindPadByNumber("1").GetBoundingBox()
    contact.Inflate(pcb.FromMM(.4))
    traces = [t for t in board.GetTracks() if t.GetNetname() == "/VM"]
    if not traces:
        raise ValueError("VM feed")
    for t in traces:
        delta = t.GetEnd()-t.GetStart()
        steps = max(1, ceil(delta.EuclideanNorm()/pcb.FromMM(.1)))
        for i in range(steps+1):
            point = t.GetStart()+pcb.VECTOR2I(round(i*delta.x/steps), round(i*delta.y/steps))
            if not fill.Contains(point) and not contact.Contains(point):
                raise ValueError(("VM return", point.x, point.y))


def holes(data):
    tools, points = {}, []
    for line in data.splitlines():
        if re.fullmatch(r"T\d+C[.\d]+", line):
            tool, d = line.split("C")
            tools[tool] = round(float(d)*1000)
        elif re.fullmatch(r"T\d+", line):
            diameter = tools[line]
        elif line.startswith("X"):
            x, y = line[1:].split("Y")
            points.append((round(float(x)*1000), round(float(y)*1000), diameter))
    return Counter(points)


def fabrication(path, part, board):
    paste = Counter()
    drills = {"PTH": Counter(), "NPTH": Counter()}
    for pad in board.GetPads():
        pos = pad.GetPosition()
        if pad.IsOnLayer(pcb.F_Paste):
            paste[pos.x, -pos.y] += 1
        if pad.IsOnLayer(pcb.B_Paste):
            raise ValueError("bottom paste")
        drill = pad.GetDrillSize()
        if drill.x:
            same(drill.x, drill.y, "round drill")
            plated = pad.GetAttribute() != pcb.PAD_ATTRIB_NPTH
            drills["PTH" if plated else "NPTH"][round(pos.x/1000), round(-pos.y/1000), drill.x//1000] += 1
    for via in board.GetTracks():
        if isinstance(via, pcb.PCB_VIA):
            pos = via.GetPosition()
            drills["PTH"][round(pos.x/1000), round(-pos.y/1000), via.GetDrillValue()//1000] += 1
    with ZipFile(path) as z:
        layers = ["F_Cu", "B_Cu", "F_Mask", "B_Mask", "F_Paste", "B_Paste",
                  "F_Silkscreen", "B_Silkscreen", "Edge_Cuts"]
        same(sorted(z.namelist()), sorted([f"{part}-{l}.gbr" for l in layers]+
             [f"{part}-{l}.drl" for l in drills]), part, "ZIP")
        for side in ("F", "B"):
            data = z.read(f"{part}-{side}_Paste.gbr").decode()
            flashes = Counter((int(x), int(y)) for x, y in re.findall(r"X(-?\d+)Y(-?\d+)D03\*", data))
            same(flashes, paste if side == "F" else Counter(), part, side, "paste")
        for file, points in drills.items():
            same(holes(z.read(f"{part}-{file}.drl").decode()), points, part, file)
    return sum(paste.values())


def audit(root, part, zip_root, *, model=gen, compare=circuit, revision=2):
    folder = root/part
    board = pcb.LoadBoard(str((folder/f"{part}.kicad_pcb").resolve()))
    previous = pcb.LoadBoard(str((ROOT/part/f"{part}.kicad_pcb").resolve()))
    old = {f.GetReference(): f for f in previous.GetFootprints() if not f.GetAttributes() & pcb.FP_BOARD_ONLY}
    new, smt, hand, holes_only = {}, {}, {}, set()
    design = model.design(part)[1]
    fields = model.fields_for(design)
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        if ref in new or ref in holes_only or fp.IsDNP() or fp.GetLayer() != pcb.F_Cu:
            raise ValueError((part, ref))
        flags = fp.GetAttributes()
        same(bool(flags & pcb.FP_EXCLUDE_FROM_POS_FILES), ref not in fields, ref, "pos")
        if flags & pcb.FP_BOARD_ONLY:
            holes_only.add(ref)
            continue
        new[ref] = fp
        lib_id = fp.GetFPID()
        same(f"{lib_id.GetLibNickname()}:{lib_id.GetLibItemName()}", model.LIB[design[ref][0]][1], ref)
        pads = list(fp.Pads())
        paste = [p for p in pads if p.IsOnLayer(pcb.F_Paste)]
        if ref in fields:
            same(bool(flags & pcb.FP_SMD), True, ref)
            same(bool(flags & pcb.FP_EXCLUDE_FROM_BOM), False, ref)
            same(len(paste), 7 if ref.startswith("SW") else {"Q1": 3, "U2": 6}.get(ref, 2), ref, "paste")
            smt[ref] = fp
        else:
            same(len(paste), 0, ref)
            if ref.startswith("TP"):
                same(len(pads), 1, ref)
                same(pads[0].GetDrillSize().x, 0, ref)
            else:
                same(all(p.GetDrillSize().x > 0 for p in pads), True, ref, "THT")
                hand[ref] = fp
    same(holes_only, {"H1", "H2", "H3", "H4", "TH1", "TH2"}, part)
    same(set(smt), set(fields), part)
    compare(old, new)
    check_power_and_leds(board, new)
    check_tables(folder, smt, hand, fields)
    for pin, net in pins(new["U1"]).items():
        if net == ("/VIC" if revision == 3 else "/VCC"):
            cap = new["C3" if part == "SN74S124N" and pin == 15 else "C1"]
            d = cap.FindPadByNumber("1").GetPosition()-new["U1"].FindPadByNumber(str(pin)).GetPosition()
            if d.EuclideanNorm() > pcb.FromMM(4.71):
                raise ValueError((part, "bypass", pin))
    labels = [t for t in board.GetDrawings() if isinstance(t, pcb.PCB_TEXT) and t.GetLayer() == pcb.F_SilkS]
    for t in labels:
        if t.GetTextHeight() < pcb.FromMM(1) or t.GetTextThickness() < pcb.FromMM(.15):
            raise ValueError((part, "legend", t.GetText()))
    names = {t.GetText() for t in labels}
    same({part, f"BENCH SMT  R{revision}"}.issubset(names), True, part)
    if part == "SN74141N":
        same("5V ONLY   NO HV" in names, True, part)
    check_vias(board, part, smt.values())
    samples = check_reference_plane(board, part)
    paste = fabrication((zip_root or folder)/(part+f"-R{revision}.zip"), part, board)
    print(part, len(smt), len(hand), paste, samples, "OK", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=ROOT.parent/"_preflight_pcba")
    ap.add_argument("--zip-root", type=Path)
    ap.add_argument("parts", nargs="*")
    args = ap.parse_args()
    for name in args.parts or gen.CCP8+gen.OTHER:
        audit(args.root, name, args.zip_root)
