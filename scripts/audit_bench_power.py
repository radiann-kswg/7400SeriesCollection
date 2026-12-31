"""保存版の BENCH R3 を R1 と独立の電源端子表に照合する。KiCad 同梱 Python 用。"""
import argparse
from pathlib import Path
import pcbnew as pcb

import audit_bench_pcba as r2
from audit_bench_pcba import pins, same
import generate_bench_power as gen

ROOT = r2.ROOT.parent / "_preflight_power"


def circuit(old, new):
    setting = {"SN74S181NC": "60k4 1%", "SN74ALS218": "120k 1%", "SN74S124N": "82k 1%"}[old["U1"].GetValue()]
    rail = {"F1": ("PTC 0.75A", "VIN VF"), "C9": ("10u 25V", "VP GND"), "Q1": ("AO3401A", "GND VP VF"), "U2": ("TPS2553DBVR-1", "VP GND VP nFAULT ILIM VM"),
            "C7": ("100n", "VP GND"), "C8": ("100n", "VM GND"),
            "R91": (setting, "ILIM GND"), "R92": ("10k 1%", "VP nFAULT"),
            "R93": ("0R1 1%", "VCC VIC"), "R94": ("10k 1%", "VCC GND"),
            "TP91": ("nFAULT", "nFAULT"), "TP92": ("S+", "VCC"), "TP93": ("S-", "VIC")}
    same(set(new), (set(old)-{"D1", "F1"}) | set(rail), "power refs")
    for ref, (value, nets) in rail.items():
        same(new[ref].GetValue(), value, ref)
        same(pins(new[ref]), {i: "/"+name for i, name in enumerate(nets.split(), 1)}, ref)
    name = old["U1"].GetValue()
    feeds = {"SN74S181NC": {24}, "SN74ALS218": {20}, "SN74S124N": {15, 16}}[name]
    taps = {"C1", *(f"TP{i}" for i in feeds)}
    if name == "SN74S124N":
        taps.add("C3")
        same({i for i, net in pins(new["U1"]).items() if net == "/GND"}, {8, 9}, "S124 returns")
    for ref in set(old)-{"D1", "F1"}:
        before, fp = old[ref], new[ref]
        expected = pins(before)
        if ref.startswith("SW"):
            expected = {1: expected[1], 2: expected[1], 3: expected[2]}
        for i in (feeds if ref == "U1" else {1} if ref in taps else set()):
            same(expected[i], "/VCC", ref)
            expected[i] = "/VIC"
        same(pins(fp), expected, ref)
        same(fp.GetValue(), "47u 16V" if ref == "C2" else before.GetValue(), ref)
        if ref.startswith("J") or ref == "U1":
            same(str(fp.GetFPID().GetLibItemName()), str(before.GetFPID().GetLibItemName()), ref)
            same(fp.GetOrientationDegrees(), before.GetOrientationDegrees(), ref)
    branch = {ref for ref, fp in new.items() if "/VIC" in pins(fp).values()}
    same(branch, {"R93", "U1", "TP93"} | taps, "DUT rail")
    for i in (1, 2):
        pad = new["F1"].FindPadByNumber(str(i))
        same(pad.GetPosition().x-new["F1"].GetPosition().x, (2*i-3)*1400000, "F1 x", i)
        size = pad.GetSize(pcb.F_Cu)
        same((size.x, size.y), (1000000, 1800000), "F1 size", i)
    for i in range(1, 7):
        pad = new["U2"].FindPadByNumber(str(i))
        delta = pad.GetPosition()-new["U2"].GetPosition()
        same((delta.x, delta.y), ((-1 if i <= 3 else 1)*1300000,
                                  (i-2 if i <= 3 else 5-i)*950000), "DBV pin", i)
        size = pad.GetSize(pcb.F_Cu)
        same((size.x, size.y), (1100000, 600000), "DBV pad", i)


def audit(root, part, zip_root=None):
    r2.audit(root, part, zip_root, model=gen, compare=circuit, revision=3)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--zip-root", type=Path)
    parser.add_argument("parts", nargs="*")
    args = parser.parse_args()
    for name in args.parts or gen.PARTS:
        audit(args.root, name, args.zip_root)
