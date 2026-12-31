"""KiCad 同梱 Python。保存済み単体のパッド・表示と手実装 BOM を端子仕様に照合する。"""
import csv
import json
from math import ceil
from pathlib import Path
import sys
import pcbnew as pcb

ROOT = Path(__file__).resolve().parents[1] / "pcb-demo/_preflight"


def check_reference_plane(board, part):
    """2 層 BENCH 用。表面信号の中心線直下を保存済みの裏面 GND 面と比較する。"""
    planes = [z for z in board.Zones() if z.GetLayer() == pcb.B_Cu and z.GetNetname() == "/GND"]
    if len(planes) != 1:
        raise ValueError((part, "B.Cu GND plane count", len(planes)))
    fill = planes[0].GetFilledPolysList(pcb.B_Cu)
    # 同じネットの挿入部品のパッド周辺だけは、表裏の銅箔の間に離隔が必要。
    boxes = {}
    for pad in board.GetPads():
        box = pad.GetBoundingBox()
        box.Inflate(pcb.FromMM(0.4))
        boxes.setdefault(pad.GetNetname(), []).append(box)
    count = 0
    for track in board.GetTracks():
        name = track.GetNetname()
        if name in ("/VIN", "/VF", "/VM", "/VCC", "/GND"):
            continue
        if track.GetLayer() != pcb.F_Cu or not isinstance(track, pcb.PCB_TRACK):
            raise ValueError((part, name, "expected F.Cu segment"))
        start = track.GetStart()
        delta = track.GetEnd() - start
        steps = max(1, ceil(delta.EuclideanNorm() / pcb.FromMM(0.1)))
        for i in range(steps+1):
            pos = pcb.VECTOR2I(round(start.x + delta.x*i/steps), round(start.y + delta.y*i/steps))
            count += 1
            if not fill.Contains(pos) and not any(box.Contains(pos) for box in boxes.get(name, [])):
                raise ValueError((part, name, "inspect B.Cu below", pos.x/1e6, pos.y/1e6))
    if not count:
        raise ValueError((part, "no signal traces"))
    return count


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
        target = {i: f"unconnected-(U1-Pin_{i}-Pad{i})" if net.startswith("NC") else "/"+net
                  for i, net in enumerate(nets, 1)}
        if actual != target:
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
    vco = part == "SN74S124N"
    socket = [pins[str(k)]["name"] for k in range(1, len(pins)+1)]
    if vco:
        socket[7], socket[14] = "GND", "VCC"
        check("C3", "VCC", "GND", value="100n")
        check("C4", "CX1A", "CX1B", value="10n")
        check("C5", "CX2B", "CX2A", value="22n")
    if part == "SN74LS221N":
        check("C4", "C2X", "RC2", value="1n")
        check("C5", "RC1", "C1X", value="1n")
        check("R7", "RC2", "VCC", value="20k 1%")
        check("R15", "RC1", "VCC", value="7k5 1%")
    check("U1", *socket, value=part)
    width = "15.24" if len(pins)==24 and part!="74F582" else "7.62"
    fp = components["U1"]
    span = fp.FindPadByNumber("1").GetPosition() - fp.FindPadByNumber(str(len(pins))).GetPosition()
    if (str(fp.GetFPID().GetLibItemName()) != f"DIP-{len(pins)}_W{width}mm_Socket"
            or abs(span.EuclideanNorm()/1e6 - float(width)) > 0.001):
        raise ValueError((part, "socket", str(fp.GetFPID().GetLibItemName()), span.EuclideanNorm()/1e6))
    labels = {t.GetText() for t in board.GetDrawings()
              if isinstance(t, pcb.PCB_TEXT) and t.GetLayer() == pcb.F_SilkS}
    for key, pin in pins.items():
        k = int(key)
        name, kind = pin["name"], pin["dir"]
        if kind == "nc":
            if f"{k:02} NC" not in labels:
                raise ValueError((part, k))
            continue
        if f"{k:02} {name}" not in labels:
            raise ValueError((part, k, name))
        check(f"TP{k}", socket[k-1])
        if kind == "bidirectional":
            hc = part == "SN74HC245N"
            check(f"R{k}", name, "VCC", value="3k3 1%" if hc else "10k 1%")
            check(f"R{k+30}", name, f"EXT{k}", value="680 1%" if hc else "330 1%")
            check(f"J{k+10}", f"EXT{k}", "GND", value="EXT")
            if "BUS J = EXT   NO LINK" not in labels:
                raise ValueError((part, k))
        if vco and k in (1,2,3,14):
            check(f"R{k}", name, "VCC", value="1k5 1%")
            check(f"R{k+30}", name, "GND", value="1k 1%")
            continue
        if kind in ("input", "open_collector", "tri_state"):
            check(f"R{k}", name, "VCC", value="3k3 1%")
        if kind == "tri_state":
            check(f"R{k+30}", name, "GND", value="3k3 1%")
        if kind == "input":
            check(f"J{k+10}", name, f"SW{k}")
            check(f"SW{k}", f"SW{k}", "GND")
        if kind in ("open_collector", "output") and part not in ("SN74141N","SN74S124N","SN74LS221N"):
            check(f"R{k+30}", name, f"K{k}", value="4k7 1%")
            check(f"D{k+10}", f"K{k}", "VCC", value="BLUE")
    if set(components) != seen:
        raise ValueError(set(components)-seen)
    if part == "SN74141N" and "5V ONLY   NO HV" not in labels:
        raise ValueError("missing warning")
    feeds = [i+1 for i, net in enumerate(socket) if net == "VCC"]
    for k in feeds:
        supply = components["U1"].FindPadByNumber(str(k)).GetPosition()
        cap = components["C3" if vco and k == 15 else "C1"].FindPadByNumber("1").GetPosition()
        dist = (supply-cap).EuclideanNorm()/1e6
        if dist > 6.01:
            raise ValueError((part, k, dist))
    samples = check_reference_plane(board, part)
    print(part, len(seen), "components, VCC pins", feeds, "samples", samples, "OK")


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    specs = json.loads((ROOT/"pins.json").read_text(encoding="utf-8"))
    for part in sys.argv[2:] or specs:
        audit(folder, part, specs[part])
