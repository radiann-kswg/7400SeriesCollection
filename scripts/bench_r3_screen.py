"""残る BENCH R2 の電圧余裕を保存配線から比較する。KiCad Python + SciPy 用。"""
import argparse
import csv
import sys

import pcbnew as pcb

import bench_voltage_drop as dc
import bench_supply_limits as current

# R3 第一期の比較済み 2 枚は dc.csv に残す。CCP8 の単体板を優先。
PRIOR = {"SN74S181NC", "SN74ALS218"}
CCP8 = "SN74S182N SN74284N SN74285N SN74ALS05AN CD74HCT154E SN74ALS521N SN74ALS760N SN74S124N SN74141N".split()
OTHERS = sorted(set(dc.SPECS) - PRIOR - set(CCP8) - {"TC74HC173AP"}) + ["TC74HC173AP"]


def pairs(name):
    if name == "SN74S124N":
        return ((16, 9), (15, 8))
    pins = dc.SPECS[name]["pins"]
    v, = [int(k) for k, p in pins.items() if p["dir"] == "power"]
    g, = [int(k) for k, p in pins.items() if p["dir"] == "ground"]
    return ((v, g),)


def margins(icc, aux, squares):
    normal, hot = [dc.estimate(2, icc, aux, squares, hot=x) for x in (False, True)]
    # 30 mV は JP1 で直列計を使った場合の感度例。接点抵抗は両方とも往復 100 mΩ。
    return (normal[0], normal[2], normal[3], hot[3], hot[3]-30,
            hot[3]-4750-30, 170/(.7+.12+.1+hot[0]/1000))


def rows(name, step):
    board = pcb.LoadBoard(str(current.ROOT/name/(name+".kicad_pcb")))
    parts = {fp.GetReference(): fp for fp in board.GetFootprints()}
    dc.check_parts(parts, name, 2)
    aux, ext = current.load_counts(board)
    icc = dc.SPECS[name]["icc_max_test_mA"]
    paths = pairs(name)
    for net, expected in (("/VCC", {p for p, _ in paths}), ("/GND", {g for _, g in paths})):
        actual = {int(p.GetNumber()) for p in parts["U1"].Pads() if p.GetNetname() == net}
        if actual != expected:
            raise ValueError((name, net, expected, actual))
    for v, g in paths:
        pos = dc.plane(board, "VCC", parts["JP1"].FindPadByNumber("2"),
                       parts["U1"].FindPadByNumber(str(v)), step)
        neg = dc.plane(board, "GND", parts["J1"].FindPadByNumber("2"),
                       parts["U1"].FindPadByNumber(str(g)), step)
        squares = pos + neg + dc.tracks(board, 2)
        yield (name, v, g, step, icc, round(aux, 3), ext, current.candidate(icc, aux),
               *(round(x, 3) for x in margins(icc, aux, squares)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--step", type=float, choices=[.25, .5], default=.5)
    ap.add_argument("names", nargs="*")
    args = ap.parse_args()
    names = args.names or CCP8 + OTHERS
    if not set(names) <= set(CCP8 + OTHERS) or len(set(names)) != len(names):
        ap.error("Select distinct R2 boards outside the initial pair.")
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow("R2,Vpin,Gpin,grid_mm,ICC_test_mA,aux_mA,EXT_lines,CC_review_mA,Cu_mOhm,"
                    "U1_5000_mV,U1_4950_mV,hot_4950_mV,hot_meter_mV,margin_mV,model_boundary_mA".split(","))
    for part in names:
        for row in rows(part, args.step):
            output.writerow(row)
            sys.stdout.flush()
