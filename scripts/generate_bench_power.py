"""BENCH R3 電源比較用。既存の R1/R2 や出力ディレクトリには上書きしない。"""
import argparse
from pathlib import Path

import generate_bench_pcba as r2
import generate_preflight as r1
import generate_specimen_tile as tile

PARTS = ("SN74S181NC", "SN74ALS218", "SN74S124N")
DEVICE = "TPS2553DBVR-1"
SYMBOL = "BenchPower:" + DEVICE
DBV = "SOT-23-6_DBV0006A"
LIB = dict(r2.LIB, limiter=(SYMBOL, "BenchSMT:"+DBV),
           reserve=("Device:C", "Capacitor_SMD:C_0805_2012Metric"),
           sense=("Device:R", "Resistor_SMD:R_1206_3216Metric"))
LIMIT = {"SN74S181NC": ("60k4 1%", "0603WAF6042T5E", "C23089"),
         "SN74ALS218": ("120k 1%", "0603WAF1203T5E", "C25808"),
         "SN74S124N": ("82k 1%", "0603WAF8202T5E", "C23254")}
FUSE = "Fuse_1206L075SL"
LIB["fuse"] = "Device:Polyfuse", "BenchSMT:"+FUSE
NEW = {"F1": ("1206L075SLYR", "C315894"), "U2": (DEVICE, "C111738"), "C9": ("CL21A106KAYNNNE", "C15850"),
       "R93": ("1206W4F100LT5E", "C25334")}


def switch_symbol():
    # TI SLVS841G p.4、DBV の上面。DRV とは番号が違う。
    items = [f'(symbol "{DEVICE}" (pin_names (offset 0.762)) (in_bom yes) (on_board yes)']
    for i, (key, text) in enumerate([("Reference", "U"), ("Value", DEVICE),
                                     ("Footprint", LIB["limiter"][1]),
                                     ("Datasheet", "https://www.ti.com/lit/ds/symlink/tps2553.pdf")]):
        hide = " (hide yes)" if i > 1 else ""
        items.append(f'(property "{key}" "{text}" (at 0 {7.62-i*15.24} 0) '
                     f'(effects (font (size 1.27 1.27)){hide}))')
    items.append(f'(symbol "{DEVICE}_0_1" (rectangle (start -7.62 5.08) (end 7.62 -5.08) '
                 '(stroke (width 0.254) (type default)) (fill (type background))))')
    items.append(f'(symbol "{DEVICE}_1_1"')
    for pin, (name, typ, y) in enumerate([("IN", "power_in", 2.54), ("GND", "power_in", 0),
                                          ("EN", "input", -2.54), ("~{FAULT}", "open_collector", -2.54),
                                          ("ILIM", "passive", 0), ("OUT", "power_out", 2.54)], 1):
        x, angle = (-10.16, 0) if pin <= 3 else (10.16, 180)
        items.append(f'(pin {typ} line (at {x} {y} {angle}) (length 2.54) '
                     f'(name "{name}" (effects (font (size 1.27 1.27)))) '
                     f'(number "{pin}" (effects (font (size 1.27 1.27)))))')
    return "\n".join(items)+"\n))"


def libraries(root):
    local = r2.make_library(root)
    # DBV0006A、TI 推奨ランド中心間 2.6、幅 1.1、高さ 0.6、ピッチ 0.95 mm。
    fp = (tile.KICAD_FP/"Package_TO_SOT_SMD.pretty/SOT-23-6.kicad_mod").read_text(encoding="utf-8")
    if fp.count("(size 1.325 0.6)") != 6 or fp.count("1.1375") != 6:
        raise ValueError("Check KiCad SOT-23-6 library revision")
    fp = fp.replace('(footprint "SOT-23-6"', f'(footprint "{DBV}"')
    fp = fp.replace("1.1375", "1.3").replace("(size 1.325 0.6)", "(size 1.1 0.6)")
    fp = fp.replace("2.05 ", "2.10 ")
    (local/(DBV+".kicad_mod")).write_text(fp, encoding="utf-8", newline="\n")
    # Littelfuse Low Rho (GD 05.07.21) pp.4–5。F=1.00、G=1.80、H=1.80 mm。
    fuse = (tile.KICAD_FP/"Fuse.pretty/Fuse_1206_3216Metric.kicad_mod").read_text(encoding="utf-8")
    if fuse.count("(size 1.25 1.75)") != 2:
        raise ValueError("Check KiCad fuse library revision")
    fuse = fuse.replace('(footprint "Fuse_1206_3216Metric"', f'(footprint "{FUSE}"')
    fuse = fuse.replace("(size 1.25 1.75)", "(size 1 1.8)")
    (local/(FUSE+".kicad_mod")).write_text(fuse, encoding="utf-8", newline="\n")
    sym = switch_symbol()
    (root/"BenchPower.kicad_sym").write_text(
        '(kicad_symbol_lib (version 20231120) (generator "bench")\n'+sym+'\n)\n',
        encoding="utf-8", newline="\n")
    return local, {SYMBOL: sym.replace(f'(symbol "{DEVICE}"', f'(symbol "{SYMBOL}"', 1)}


def fields_for(parts):
    extra = dict(NEW, R91=LIMIT[parts["U1"][1]][1:])
    fields = r2.fields_for({ref: p for ref, p in parts.items() if ref not in extra})
    for ref, (mpn, code) in extra.items():
        fields[ref] = [("MPN", mpn), ("LCSC Part #", code)]
    return fields


def design(part):
    if part not in PARTS:
        raise ValueError(part)
    h, parts, old, notes, vias = r2.design(part)
    traces = [("VIC" if net == "VCC" else net, pts, w) for net, pts, w in old
              if net not in ("VIN", "VF", "VM") and not (net == "GND" and pts[-1] == (80, 10.22))]
    vias.remove((80, 10.22))
    labels = [t for t in notes if t[2] >= 20 and not t[0].startswith("U1 ")]

    def put(ref, kind, value, nets, xy, sch, angle=0):
        parts[ref] = kind, value, nets.split(), (*xy, angle), sch

    def wire(net, width, *points):
        traces.append((net, points, width))

    def ground(start, end):
        wire("GND", .45, start, end)
        vias.append(end)

    # J1 → F1 → Q1 (D→S) → U2.1 → U2.6 → JP1 → VCC。/FAULT は遮断しても VP にプルアップ。
    put("F1", "fuse", "PTC 0.75A", "VIN VF", (58.6, 8.95), (32, 25))
    put("Q1", "pmos", "AO3401A", "GND VP VF", (63, 8.95), (49, 25), 180)
    put("U2", "limiter", DEVICE, "VP GND VP nFAULT ILIM VM", (79, 8.95), (76, 25))
    put("C7", "cap", "100n", "VP GND", (74.6, 8.775), (237, 25), -90)
    put("C8", "cap", "100n", "VM GND", (88.225, 6.5), (257, 25))
    put("C9", "reserve", "10u 25V", "VP GND", (68.3, 7.05), (125, 25), 90)
    put("R91", "r", LIMIT[part][0], "ILIM GND", (83.825, 8.95), (277, 25))
    put("R92", "r", "10k 1%", "VP nFAULT", (80.825, 14.5), (299, 25))
    put("TP91", "tp", "nFAULT", "nFAULT", (86, 14.5), (153, 46))
    put("R94", "r", "10k 1%", "VCC GND", (115, 9), (177, 46))
    wire("VIN", 1, (53, 8), (55, 8), (55.95, 8.95), (57.2, 8.95))
    wire("VF", 1, (60, 8.95), (62.0625, 8.95))
    wire("VP", .7, (63.9375, 8), (68.3, 8), (71.5, 8), (74.6, 8), (77.7, 8))
    wire("VP", .35, (71.5, 8), (71.5, 11.9), (77.7, 11.9), (77.7, 9.9))
    wire("VP", .35, (77.7, 11.9), (77.7, 14.5), (80, 14.5))
    ground((63.9375, 9.9), (66, 9.9))
    ground((68.3, 6.1), (68.3, 4.6))
    ground((74.6, 9.55), (76, 9.55))
    wire("GND", .45, (76, 9.55), (76.6, 8.95), (77.7, 8.95))
    wire("VM", .7, (80.3, 8), (81.3, 8), (82.8, 6.5), (87.45, 6.5))
    wire("VM", .8, (87.45, 6.5), (87.45, 4.5), (95.5, 4.5), (99, 8))
    ground((89, 6.5), (90.4, 6.5))
    wire("ILIM", .3, (80.3, 8.95), (83, 8.95))
    ground((84.65, 8.95), (86, 8.95))
    wire("nFAULT", .3, (80.3, 9.9), (80.3, 11.35), (81.65, 12.7), (81.65, 14.5), (86, 14.5))
    ground((115.825, 9), (117.3, 9))
    labels += [(part, 26, 8, 1.6), ("BENCH SMT  R3", 26, 12, 1.1),
               ("-    +", 50.46, 15, 1.2), ("J1", 42, 8, 1), ("F1", 58.6, 13, 1), ("Q1", 63, 13, 1),
               ("C9", 68.3, 11.3, 1), ("C7", 74, 5.3, 1), ("U2", 79, 5.3, 1), ("C8", 90, 9, 1),
               ("R91", 84, 11.4, 1), ("R92", 80.8, 17, 1), ("nFAULT", 91, 14.5, 1),
               ("JP1  mA", 100, 15, 1), ("C2", 108, 13, 1), ("R94", 115, 13, 1),
               ("J2 GND", 124, 14, 1), ("LIMIT LATCH   EXT OVP", 65, 17, 1)]

    # R93 は DUT 分岐だけに挿入。C1 と元の TP は負荷側。S+ の縁まで面を切る。
    _, _, socket, (ux, top, _), _ = parts["U1"]
    n = len(socket)
    vco = part == "SN74S124N"
    feeds = [15, 16] if vco else [n]
    if [i for i, v in enumerate(socket, 1) if v == "VCC"] != feeds:
        raise ValueError("Check supply pins")
    for ref in ["U1", "C1", *(f"TP{i}" for i in feeds)] + (["C3"] if vco else []):
        kind, value, nets, pos, sheet = parts[ref]
        parts[ref] = (kind, value, ["VIC" if net == "VCC" else net for net in nets],
                      pos, (329, 25) if ref == "C3" else sheet)
    x, y = 140-ux, top-10.5
    left = x-2.925
    put("R93", "sense", "0R1 1%", "VCC VIC", (x-1.4625, y), (165, 62))
    put("TP92", "tp", "S+", "VCC", (left-1, y-6), (149, 62))
    put("TP93", "tp", "S-", "VIC", (x+1, y-6), (181, 62))
    wire("VIC", .85, (x, y), (x, top-4.7))
    if vco:
        # TI SDLS201A p.1 単電源。C1 と C3 は各端子直近、両給電とも R93 の後。
        # TP15 は R2 で面接続。面から切り離したので測定パッドまで明示配線する。
        wire("VIC", .85, (x, top), (x, top+2.54))
        wire("VIC", .35, (x, top+2.54), (x+1.6, top+2.54),
             (x+1.6+top+2.54-36.5, 36.5), (101, 36.5))
    wire("VCC", .3, (left, y), (left, y-5), (left-1, y-6))
    wire("VIC", .3, (x, y), (x, y-5), (x+1, y-6))
    labels += [("U1  PIN 1", ux-2, top-6.5, 1), ("S+", left-1, y-9, 1),
               ("S-", x+1, y-9, 1), ("R93", x+5, y, 1)]
    return h, parts, traces, labels, vias, [(left-3, y-8, x+3, y)]


def generate(root, names):
    root.mkdir(parents=True)
    local, symbols = libraries(root)
    for part in names:
        folder = root/part
        folder.mkdir()
        stem = folder/part
        for tag, lib, ext in (("fp", "BenchSMT", "pretty"), ("sym", "BenchPower", "kicad_sym")):
            (folder/(tag+"-lib-table")).write_text(
                f'({tag}_lib_table (version 7)\n  (lib (name "{lib}")(type "KiCad")'
                f'(uri "$'+'{KIPRJMOD}/../'+lib+'.'+ext+'")(options "")(descr "BENCH R3")))\n',
                encoding="utf-8")
        h, parts, traces, labels, vias, keepouts = design(part)
        fields = fields_for(parts)
        r1.schematic(part, parts, stem.with_suffix(".kicad_sch"), library=LIB,
                     fields=fields, revision=3, embeds=symbols, flags=(("VP", 190.50, 187.96),
                                                                      ("GND", 227.33, 187.96)))
        tile.write_pro(stem.with_suffix(".kicad_pro"))
        r2.layout(part, h, parts, traces, labels, vias, stem.with_suffix(".kicad_pcb"),
                  fields, local, library=LIB, keepouts=keepouts)
        r2.assembly(folder, part)
        print(part, len(fields), "SMT", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("parts", choices=PARTS, nargs="+")
    args = ap.parse_args()
    generate(args.out, args.parts)
