"""D45 の室温審査用。R2 の保存版の全抵抗を集計する。電源を制御しない。"""
import argparse
import csv
import io
import math
from pathlib import Path

import pcbnew

from generate_preflight import SPECS

ROOT = Path(__file__).resolve().parents[1]/"pcb-demo"/"_preflight_pcba"
OHMS = {"3k3": 3300, "10k": 10000, "4k7": 4700, "1k5": 1500, "1k": 1000,
        "7k5": 7500, "20k": 20000, "330": 330, "680": 680}


def load_counts(board):
    total, ext = [], []
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        if not ref.startswith("R"):
            continue
        value, tol = fp.GetValue().split()
        nets = {pad.GetNetname() for pad in fp.Pads()}
        if tol != "1%" or len(nets) != 2:
            raise ValueError((ref, nets, tol))
        if any(n.startswith("/EXT") for n in nets) and value in ("680", "330"):
            ext.append(value)  # 治具の入力・出力負荷は別途。直列抵抗は対地負荷でない。
        elif "/VCC" in nets or (value == "4k7" and any(n.startswith("/K") for n in nets)):
            total.append(OHMS[value])
        elif "/GND" in nets and value == "3k3":
            total.append(OHMS[value])  # 三態出力が H を駆動する場合も上側と重ねて計上
        elif not ("/GND" in nets and value == "1k"):
            raise ValueError((ref, nets, value))
        # VCO の下側 1 kΩ には上側の 1.5 kΩ から給電。
    if not total:
        raise ValueError("no loads")
    return math.fsum(5250/(.99*r) for r in total), len(ext)


def candidate(icc, aux):
    if icc is None:
        return "HOLD"
    if not all(math.isfinite(x) and x >= 0 for x in (icc, aux)):
        raise ValueError("current")
    setting = 50*math.ceil((icc+aux)*1.25/50)
    return setting if 0 < setting < 500 else "HOLD"


def report():
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(("R2", "ICC_test_mA", "aux_mA", "EXT_lines", "sum_mA", "x1.25_mA", "review_only_mA"))
    for name, spec in SPECS.items():
        path = ROOT/name/(name+".kicad_pcb")
        board = pcbnew.LoadBoard(str(path))
        if board.FindFootprintByReference("F1").GetFieldText("LCSC Part #") != "C2984676":
            raise ValueError((name, "F1"))
        aux, ext = load_counts(board)
        icc = spec["icc_max_test_mA"]
        total = (None, None) if icc is None else (round(icc+aux, 3), round((icc+aux)*1.25, 3))
        writer.writerow((name, icc, round(aux, 3), ext, *total, candidate(icc, aux)))
    return out.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = report()
    if args.check:
        if rows != (ROOT/"limits.csv").read_text(encoding="utf-8"):
            raise SystemExit("limits.csv differs")
        print("R2 current scenarios OK", len(SPECS))
    else:
        print(rows, end="")
