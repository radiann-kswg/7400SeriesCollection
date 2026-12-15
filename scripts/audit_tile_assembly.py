"""KiCad 同梱 Python で実装 BOM・接点一覧と保存済み PCB のパッドを照合する。"""
import csv
import json
import sys
from pathlib import Path

import pcbnew


def audit(tile):
    name = tile["tile"]
    path = Path(tile["board"])
    board = pcbnew.LoadBoard(str(path.resolve()))
    components = {fp.GetReference(): fp for fp in board.GetFootprints()}
    bom = {}
    with (path.parent / f"{name}_bom.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            for ref in row["Designator"].split(","):
                if ref in bom:
                    raise ValueError(f"{name}: duplicate {ref}")
                bom[ref] = row["Comment"], row["LCSC Part #"]
    actual = {r: (fp.GetValue(), fp.GetFieldText("LCSC Part #")) for r, fp in components.items()
              if not fp.IsDNP() and fp.GetAttributes() & pcbnew.FP_SMD}
    if actual != bom or sorted(actual) != sorted(tile["assembled_refs"]):
        raise ValueError(f"{name}: PCB/BOM/index mismatch {actual.items() ^ bom.items()}")
    if any(components[r].GetLayer() != pcbnew.F_Cu for r in actual):
        raise ValueError(f"{name}: bottom SMD")

    def net(ref, pad, expected):
        got = [p.GetNetname() for p in components[ref].Pads() if p.GetNumber() == str(pad)]
        if not got or set(got) != {expected}:
            raise ValueError(f"{name}: {ref}.{pad} {got} != {expected}")

    for ref in ("J1", "C1"):
        net(ref, 1, "+5V")
        net(ref, 2, "GND")
    for c in tile["contacts"]:
        k = c["contact"]
        signal = f"/P{k}"
        net("U1", k, {"power": "+5V", "ground": "GND"}.get(c["cell"], signal))
        if c["cell"] == "switch":
            net(c["switch"], 1, "+5V")
            net(c["switch"], 2, f"/SWC{k}")
            net(c["switch"], 3, "GND")
            net(c["series_resistor"], 1, f"/SWC{k}")
            net(c["series_resistor"], 2, signal)
            if "pulldown_resistor" in c:
                net(c["pulldown_resistor"], 1, "GND")
                net(c["pulldown_resistor"], 2, signal)
        if c["cell"] == "clock":
            for pad, dest in enumerate((f"/CLKR{k}", "GND", signal, "+5V"), 2):
                net(c["schmitt_inverter"], pad, dest)
        if "led" in c:
            led = c["led"]
            low = led["lit_when"] == "L"
            net(led["ref"], 1, f"/LA{k}" if low else "GND")
            net(led["ref"], 2, "+5V" if low else f"/LA{k}")
            signal_pad = 1 if c["cell"] == "clock" else 2
            net(led["resistor"], signal_pad, signal)
            net(led["resistor"], 3 - signal_pad, f"/LA{k}")
    return len(actual)


if __name__ == "__main__":
    tiles = json.loads(Path("pcb-demo/_carrier/tiles/index.json").read_text(encoding="utf-8"))["tiles"]
    by_name = {tile["tile"]: tile for tile in tiles}
    names = sys.argv[1:] or list(by_name)
    count = sum(audit(by_name[n]) for n in names)
    print(f"{len(names)} boards, {count} assembled SMDs: OK")
