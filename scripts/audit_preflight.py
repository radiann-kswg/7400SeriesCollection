"""KiCad 同梱 Python。保存済み単体のパッド・表示と手実装 BOM を端子仕様に照合する。"""
import csv
import json
from pathlib import Path
import sys
import pcbnew as pcb

ROOT = Path(__file__).resolve().parents[1] / "pcb-demo/_preflight"


def audit(base, part, spec):
    board = pcb.LoadBoard(str((base / part / (part + ".kicad_pcb")).resolve()))
    components = {}
    for f in board.GetFootprints():
        if f.GetAttributes() & pcb.FP_BOARD_ONLY:
            continue
        ref = f.GetReference()
        if ref in components or f.IsDNP() or f.GetLayer() != pcb.F_Cu:
            raise ValueError((part, ref))
        components[ref] = f
    with (base / part / "bom.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != len(components) or {r["Reference"] for r in rows} != set(components):
        raise ValueError("BOM references")
    for r in rows:
        f = components[r["Reference"]]
        fp = f.GetFPID()
        if (f.GetValue(), f"{fp.GetLibNickname()}:{fp.GetLibItemName()}") != (r["Value"], r["Footprint"]):
            raise ValueError(r["Reference"])
    seen = set()

    def check(ref, *nets, value=None):
        f = components[ref]
        actual = {int(p.GetNumber()): p.GetNetname() for p in f.Pads()}
        if actual != {i+1: "/" + net for i, net in enumerate(nets)}:
            raise ValueError((part, ref, actual, nets))
        if value and value != f.GetValue():
            raise ValueError((part, ref, value))
        seen.add(ref)

    check("J1", "VIN", "GND")
    check("F1", "VIN", "VF", value="T500mA")
    check("D1", "VM", "VF", value="1N5822")
    check("JP1", "VM", "VCC")
    check("J2", "GND", "GND")
    check("C1", "VCC", "GND", value="100n")
    check("C2", "VCC", "GND", value="47u 10V")
    pins = spec["pins"]
    check("U1", *(pins[str(k)]["name"] for k in range(1, len(pins)+1)), value=part)
    labels = {t.GetText() for t in board.GetDrawings()
              if isinstance(t, pcb.PCB_TEXT) and t.GetLayer() == pcb.F_SilkS}
    for key, pin in pins.items():
        k = int(key)
        name, kind = pin["name"], pin["dir"]
        if f"{k:02} {name}" not in labels:
            raise ValueError((part, k, name))
        check(f"TP{k}", name)
        if kind in ("input", "open_collector", "tri_state"):
            check(f"R{k}", name, "VCC", value="3k3 1%")
        if kind == "tri_state":
            check(f"R{k+30}", name, "GND", value="3k3 1%")
        if kind == "input":
            check(f"J{k+10}", name, f"SW{k}")
            check(f"SW{k}", f"SW{k}", "GND")
        if kind in ("open_collector", "output"):
            check(f"R{k+30}", name, f"K{k}", value="4k7 1%")
            check(f"D{k+10}", f"K{k}", "VCC", value="BLUE")
    if set(components) != seen:
        raise ValueError(set(components)-seen)
    supply = components["U1"].FindPadByNumber(str(len(pins))).GetPosition()
    cap = components["C1"].FindPadByNumber("1").GetPosition()
    dist = (supply-cap).EuclideanNorm()/1e6
    if dist > 6.01:
        raise ValueError(f"C1: {dist}")
    print(part, len(seen), "components, C1", dist, "mm, OK")


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    specs = json.loads((ROOT/"pins.json").read_text(encoding="utf-8"))
    for part in sys.argv[2:] or specs:
        audit(folder, part, specs[part])
