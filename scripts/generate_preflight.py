"""手はんだ用の単体試験基板。KiCad 同梱 Python、既存版は上書きしない。"""
import argparse
import csv
import json
import re
from pathlib import Path

import pcbnew as pcb
import generate_specimen_tile as tile
import kicad_sch_gen as sg

HOME = Path(__file__).resolve().parents[1] / "pcb-demo" / "_preflight"
SPECS = json.loads((HOME / "pins.json").read_text(encoding="utf-8"))
W = 140
PARTS = {
    "power": ("Connector_Generic:Conn_01x02", "TerminalBlock_CUI:TerminalBlock_CUI_TB007-508-02_1x02_P5.08mm_Horizontal"),
    "fuse": ("Device:Fuse", "Fuse:Fuse_Littelfuse_372_D8.50mm"),
    "diode": ("Device:D_Schottky", "Diode_THT:D_DO-201AD_P12.70mm_Horizontal"),
    "link": ("Connector_Generic:Conn_01x02", "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical"),
    "cap": ("Device:C", "Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm"),
    "bulk": ("Device:C_Polarized", "Capacitor_THT:CP_Radial_D6.3mm_P2.50mm"),
    "sw": ("Switch:SW_SPST", "Button_Switch_THT:SW_DIP_SPSTx01_Slide_9.78x4.72mm_W7.62mm_P2.54mm"),
    "led": ("Device:LED", "Bench:LED_D5.0mm_Outline"),
    "r": ("Device:R", "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal"),
    "tp": ("Connector:TestPoint", "Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical"),
    "14": ("Connector_Generic:Conn_02x07_Counter_Clockwise", "Package_DIP:DIP-14_W7.62mm_Socket"),
    "20": ("Connector_Generic:Conn_02x10_Counter_Clockwise", "Package_DIP:DIP-20_W7.62mm_Socket"),
    "16": ("Connector_Generic:Conn_02x08_Counter_Clockwise", "Package_DIP:DIP-16_W7.62mm_Socket"),
    "24S": ("Connector_Generic:Conn_02x12_Counter_Clockwise", "Package_DIP:DIP-24_W7.62mm_Socket"),
    "24": ("Connector_Generic:Conn_02x12_Counter_Clockwise", "Package_DIP:DIP-24_W15.24mm_Socket"),
}


def design(part):
    pins = SPECS[part]["pins"]
    n = len(pins)
    assert n in (14, 16, 20, 24) and set(pins) == set(map(str, range(1, n + 1)))
    vco = part == "SN74S124N"
    decimal = part == "SN74141N"
    mono = part == "SN74LS221N"
    bus = any(pin["dir"] == "bidirectional" for pin in pins.values())
    assert {pin["name"] for pin in pins.values() if pin["dir"] in ("power", "ground")} == (
        {"VCC", "GND", "OSCVCC", "OSCGND"} if vco else {"VCC", "GND"})
    socket = [pin["name"] if pin["dir"] not in ("power","ground")
              else ("VCC" if pin["dir"] == "power" else "GND")
              for pin in (pins[str(k)] for k in range(1, n+1))]
    center_feed = socket[-1] != "VCC"
    assert len({pin["name"] for pin in pins.values()}) == n
    h = max(104, 32 + 9 * (n // 2))
    tristate = any(pin["dir"] == "tri_state" for pin in pins.values())
    socket_kind = "24S" if part == "74F582" else str(n)
    gap = 7.62 if socket_kind == "24" else 3.81
    cy = h / 2 + 7
    top = cy - (n/2 - 1) * 1.27
    parts, traces, legend = {}, [], []

    def add(ref, kind, value, nets, x, y, angle, sx, sy):
        assert ref not in parts
        parts[ref] = kind, value, nets.split(), (x, y, angle), (sx, sy)

    def trace(net, *pts, width=0.35):
        traces.append((net, pts, width))

    # 入力 1 は正極。保護ダイオードは 2=A から 1=K に向く。
    add("J1", "power", "DC IN", "VIN GND", 53, 8, 180, 20, 25)
    add("F1", "fuse", "T500mA", "VIN VF", 64, 8, 0, 47, 25)
    add("D1", "diode", "1N5822", "VM VF", 90, 8, 180, 77, 25)
    add("JP1", "link", "I LINK", "VM VCC", 99, 8, 90, 108, 25)
    c1x, c1y = (70-gap-6, top+socket.index("VCC")*2.54) if center_feed else (70+gap, top-6)
    add("C1", "cap", "100n", "VCC GND", c1x, c1y, 180, 142, 25)
    if vco:
        add("C3", "cap", "100n", "VCC GND", 70+gap+6, top+2.54, 0, 239, 25)
        legend.append(("C3", 88, top+2.54, 1))
    add("C2", "bulk", "47u 10V", "VCC GND", 113, 8, 0, 176, 25)
    add("J2", "link", "GND", "GND GND", 123, 8, 90, 208, 25)
    trace("VIN", (53, 8), (64, 8), width=1.2)
    trace("VF", (69.08, 8), (77.3, 8), width=1.2)
    trace("VM", (90, 8), (99, 8), width=1.2)
    if not center_feed:
        trace("VCC", (c1x, c1y), (70+gap, top), width=0.8)
    add("U1", socket_kind, part, " ".join(socket),
        70-gap, top, 0, 165, 109)
    legend.extend([(part, 24, 8, 1.65), ("BENCH  /  R1", 24, 12, 1.05),
                   ("-    +", 50.46, 15, 1.2), ("F1  T0.5A", 66.54, 15, 1),
                   ("D1   K >", 83.65, 15, 1), ("JP1  mA", 100, 14, 1),
                   ("C2", 114, 14, 1), ("GND", 124, 14, 1),
                   ("U1   PIN 1", 69-gap, top-10, 1.12),
                   ("C1", 52 if center_feed else 74+gap, c1y, 1), ("BUS J = EXT   NO LINK" if bus else "SW ON = L    OPEN = H", 30, h-5, 1.1),
                   ("S1 S2 HIGH TO ISOLATE" if part == "SN74ALS218" else
                    "OE OFF BEFORE DRIVE" if bus else "Q   SCOPE" if mono else "5V ONLY   NO HV" if decimal else "Y1 Y2   SCOPE" if vco else
                    "Z = VCC/2" if tristate else "LED ON = L", 110, h-5, 1.1), ("4.75-5.25V AT U1", 70, h-5, 1.05)])
    for k in range(1, n+1):
        pin = pins[str(k)]
        name, kind = pin["name"], pin["dir"]
        side = -1 if k <= n/2 else 1
        row = k-1 if side == -1 else n-k
        y = 27.5 + row*9
        sy = 46 + row*12
        a = 0 if side == 1 else 180
        link_a = 90 if side == 1 else -90

        def x(distance):
            return 70 + side * distance

        def sx(col):
            return 165 + side*(38+col*29)

        # 同じ列の測定パッドへ扇状に出す。信号は全て表面、裏面は GND。
        yp = top + row*2.54
        net = socket[k-1]
        if kind == "nc":
            legend.append((f"{k:02} NC", x(24), y, 1.05))
            continue
        if kind == "passive":
            # CX はソケット脇で閉じる。測定ポストを延長配線しない。
            assert (vco and k in (4,5,12,13)) or (mono and k in (6,7,14,15))
            first = (5 if side < 0 else 1) if mono else 3
            center = top + (first+.5)*2.54
            ycap = center - 2.5
            ypad = ycap if row == first else ycap+5
            if row == first:
                cv = "1n" if mono else ("10n" if side < 0 else "22n")
                add(f"C{4 if side < 0 else 5}", "cap", cv,
                    net+" "+socket[k-1-side], x(10), ycap, -90, sx(1), sy+6)
                legend.append(("C4" if side < 0 else "C5", x(14.5), center, 1))
            if mono and name.startswith("RC"):
                rv = "7k5 1%" if k == 15 else "20k 1%"
                add(f"R{k}", "r", rv, net+" VCC", x(36), ypad, a, sx(2), sy)
                trace(net, (x(15), ypad), (x(36), ypad))
                legend.append((f"R{k}", x(50), ypad, 1))
            add(f"TP{k}", "tp", name, net, x(15), ypad, 0, sx(0), sy)
            trace(net, (x(gap), yp), (x(10), ypad), (x(15), ypad))
            legend.append((f"{k:02} {name}", x(23), ypad, 1.05))
            continue
        add(f"TP{k}", "tp", name, net, x(31), y, 0, sx(0), sy)
        if kind == "power" and (center_feed or name == "OSCVCC"):
            trace(net, (x(gap), yp), (x(gap+6), yp), width=0.8)
        elif mono and k in (5,13):
            trace(net, (x(gap), yp), (x(9), yp+side*.35), (x(17), yp+side*.35), (x(28), y), (x(31), y))
        else:
            trace(net, (x(gap), yp), (x(14 if name == "RNG2" else gap+1.6), yp), (x(28), y), (x(31), y))
        legend.append((f"{k:02} {name}", x(24), y, 1.05))
        if kind == "bidirectional":
            # 受動プルアップと直列抵抗。駆動・方向制御は外部治具で連動させる。
            up, series = ("3k3", "680") if part == "SN74HC245N" else ("10k", "330")
            add(f"R{k}", "r", up+" 1%", name+" VCC", x(36), y-4.25, a, sx(1), sy)
            add(f"R{k+30}", "r", series+" 1%", f"{name} EXT{k}", x(43), y, a, sx(2), sy)
            add(f"J{k+10}", "link", "EXT", f"EXT{k} GND", x(59), y, link_a, sx(3), sy)
            trace(name, (x(31), y), (x(36), y), (x(43), y))
            trace(name, (x(36), y), (x(36), y-4.25))
            trace(f"EXT{k}", (x(53.16), y), (x(59), y))
            legend.extend([(f"R{k}", x(50), y-4.25, 1), (f"R{k+30}", x(39), y, 1),
                           (f"J{k+10}", x(65.5), y, 1)])
            continue
        if (vco or mono) and kind == "output":
            continue
        if vco and name.startswith(("FC","RNG")):
            add(f"R{k}", "r", "1k5 1%", name+" VCC", x(36), y-4.25, a, sx(1), sy)
            add(f"R{k+30}", "r", "1k 1%", name+" GND", x(43), y, a, sx(2), sy)
            trace(name, (x(31), y), (x(36), y), (x(43), y))
            trace(name, (x(36), y), (x(36), y-4.25))
            legend.extend([(f"R{k}", x(50), y-4.25, 1), (f"R{k+30}", x(39), y, 1)])
            continue
        if kind in ("input", "open_collector", "tri_state"):
            add(f"R{k}", "r", "3k3 1%", name+" VCC", x(36), y-4.25, a, sx(1), sy)
            trace(name, (x(36), y), (x(36), y-4.25))
            legend.append((f"R{k}", x(50), y-4.25, 1))
        if decimal and kind == "open_collector":
            trace(name, (x(31), y), (x(36), y))
            continue
        if kind == "input":
            add(f"J{k+10}", "link", "MAN", f"{name} SW{k}", x(36), y, link_a, sx(2), sy)
            add(f"SW{k}", "sw", "LOW", f"SW{k} GND", x(50), y, a, sx(3), sy)
            trace(name, (x(31), y), (x(36), y))
            trace(f"SW{k}", (x(38.54), y), (x(50), y))
            legend.extend([(f"J{k+10}", x(43), y, 1), (f"SW{k}", x(63), y, 1.1)])
        elif kind == "tri_state":
            # 同値の上下抵抗で開放時だけ中間電位。LED は接続しない。
            add(f"R{k+30}", "r", "3k3 1%", name+" GND", x(43), y, a, sx(2), sy)
            trace(name, (x(31), y), (x(36), y), (x(43), y))
            legend.append((f"R{k+30}", x(39), y, 1))
        elif kind in ("output", "open_collector"):
            add(f"R{k+30}", "r", "4k7 1%", f"{name} K{k}", x(43), y, a, sx(2), sy)
            add(f"D{k+10}", "led", "BLUE", f"K{k} VCC", x(59), y, a, sx(3), sy)
            trace(name, (x(31), y), (x(36), y), (x(43), y))
            trace(f"K{k}", (x(53.16), y), (x(59), y))
            legend.extend([(f"R{k+30}", x(39), y, 1), (f"D{k+10}", x(65), y-2.4, 1)])
        else:
            assert kind in ("power", "ground")
    return h, parts, traces, legend


def schematic(part, parts, path, *, library=PARTS, fields=None, revision=None, embeds=None, flags=()):
    smt = fields is not None
    rev = revision or (2 if smt else 1)
    sheet = tile.uid(part, "sheet")
    symbols, body = dict(embeds or {}), []
    for flag, (net, gx, gy) in enumerate(flags, 1):
        key = "power:PWR_FLAG"
        symbols[key] = sg.extract_sym_for_embed("power", "PWR_FLAG")
        ref = f"#FLG{flag:03d}"
        flag_text = tile.sym_text(key, gx, gy, ref, "PWR_FLAG", "", tile.uid(part, ref),
                                  sheet, path.stem, ["1"], in_bom=False)
        body.append("\n".join(line.replace("(effects (font", "(effects (hide yes) (font")
                              if 'property "Reference"' in line or 'property "Value"' in line else line
                              for line in flag_text.splitlines())+"\n")
        body.append(sg._wire(gx, gy, gx, gy+3.81))
        body.append(sg._net_label(net, gx, gy+3.81))
    for ref, (kind, value, nets, _, (gx, gy)) in parts.items():
        lib_id, fp = library[kind]
        lib, name = lib_id.split(":")
        if lib_id not in symbols:
            symbols[lib_id] = sg.extract_sym_for_embed(lib, name)
        pins = sg.parse_pins_by_unit(symbols[lib_id], name)[1]
        assert {int(p["num"]) for p in pins} == set(range(1, len(nets)+1))
        x, y = gx*1.27, gy*1.27
        comp = tile.sym_text(lib_id, x, y, ref, value, fp, tile.uid(part, ref),
                             sheet, path.stem, [p["num"] for p in pins],
                             extra=fields.get(ref, ()) if smt else (),
                             in_bom=not (smt and kind == "tp"))
        # ソケットと縦型受動部品の参照番号・値をネット名から離す。
        props = comp.splitlines()
        for i, line in enumerate(props):
            if 'property "Reference"' in line or 'property "Value"' in line:
                sign = -1 if '"Reference"' in line else 1
                dx, dy = (0, sign*4.5)
                if ref == "U1":
                    dx, dy = 0, sign*21
                if kind in ("r", "cap", "bulk", "fuse", "pmos"):
                    dx, dy = 6, sign*1.5
                if smt and kind in ("pmos", "fuse", "bulk", "reserve"):
                    dx, dy = 10, sign*1.7
                if kind == "limiter":
                    dx, dy = 0, sign*7.62
                if kind == "sense":
                    dx, dy = 8, sign*1.6
                if smt and kind == "sw":
                    dx, dy = 0, sign*5.5
                if kind == "tp":
                    dx, dy = 3.81, -3.81 if sign < 0 else 1.27
                if kind in ("link", "power"):
                    dx, dy = 0, -3.81 if sign < 0 else 6
                props[i] = line.split("(at ")[0]+f"(at {x+dx:.3f} {y+dy:.3f} 0) (effects (font (size 1.27 1.27))))"
        body.append("\n".join(props)+"\n")
        for pin in pins:
            px, py = sg.pin_abs(x, y, pin["x"], pin["y"])
            label = nets[int(pin["num"])-1]
            if label.startswith("NC"):
                body.append(f'(no_connect (at {px:.3f} {py:.3f}) (uuid "{tile.uid(part, label)}"))\n')
            else:
                if smt and kind in ("r", "pmos", "fuse", "bulk", "cap", "sense", "reserve") and py > y:
                    # 下側のネット名を部品本体やピン番号から離す。
                    body.append(sg._wire(px, py, px, py+2.54))
                    py += 2.54
                body.append(sg._net_label(label, px, py, 180 if pin["x"] > 0 else 0))
    indicator = ("Z is biased to VCC/2. Check Q with a high impedance probe."
                 if any(pin["dir"] == "tri_state" for pin in SPECS[part]["pins"].values())
                 else "LED indicates LOW. Verify voltage with a probe.")
    if part == "SN74S124N":
        indicator = "Scope Y1/Y2 only. Fixed FC/RNG bias. Do not drive or probe CX."
    if part == "SN74LS221N":
        indicator = "Scope Q and nQ. External clean triggers. Leave timing nodes alone."
    if part == "SN74141N":
        indicator = "5 V pull-ups only. No high voltage or tubes. Measure sink and release."
    manual = "MANUAL     Fit J(k+10). Close SWk for L, open for H.   |   EXTERNAL     Remove link first. Use pin 1 and GND."
    if any(pin["dir"] == "bidirectional" for pin in SPECS[part]["pins"].values()):
        manual = "EXT headers: no links. Pin 1 via resistor, pin 2 GND. Release fixture outputs before enabling DUT."
        indicator = "Use interlocked fixture. TP is sense only. No hot plugging."
    for text, x, y, sz in [
            (part+"   /   SINGLE DEVICE CHECK     "+(f"SMT R{rev}" if smt else "R1"), 15, 16, 2.5),
            ("POWER   |   J1.1 positive   /   JP1 link or series ammeter   /   measure VCC at socket", 15, 22, 1.5),
            ("U1   /   TOP VIEW", 192, 100, 1.8),
            (manual, 15, 250, 1.65),
            ("TPk = U1.k   /   n prefix = active low   /   " + indicator, 15, 259, 1.65),
            (("Top SMT / U1 and J by hand" if smt else "Hand assembly") +
             "   |   Check socket and current limit before inserting a device. No live insertion.", 15, 268, 1.5)]:
        body.append(sg._sch_text(text, x, y, sz))
    path.write_text(f'(kicad_sch (version 20231120) (generator "preflight") (uuid "{sheet}") (paper "A3")\n'
                    f'(title_block (title "{part} electrical preflight") (rev "{rev}") (company "7400 Series Collection"))\n'
                    '(lib_symbols\n' + "\n".join(symbols.values()) + ')\n' + "".join(body) +
                    '(sheet_instances (path "/" (page "1"))))\n', encoding="utf-8")


def led_library(directory):
    """標準品のパッドと極性付きの外周を維持。近すぎる内円のみ省く。"""
    name = PARTS["led"][1].split(":")[1]
    source = tile.KICAD_FP / "LED_THT.pretty" / "LED_D5.0mm.kicad_mod"
    data = source.read_text(encoding="utf-8")
    rings = [s for s in re.findall(r'(?ms)^\t\(fp_circle\n.*?^\t\)\n', data)
             if '(layer "F.SilkS")' in s]
    if len(rings) != 1:
        raise ValueError("LED の標準ライブラリを再確認する")
    lib = directory / "Bench.pretty"
    lib.mkdir()
    (lib / (name + ".kicad_mod")).write_text(
        data.replace(rings[0], "").replace('(footprint "LED_D5.0mm"', f'(footprint "{name}"'),
        encoding="utf-8")
    (directory / "fp-lib-table").write_text(
        '(fp_lib_table (version 7)\n  (lib (name "Bench")(type "KiCad")'
        '(uri "'+"$"+'{KIPRJMOD}/Bench.pretty")(options "")(descr "Bench LED")))\n', encoding="utf-8")
    return lib


def layout(part, h, parts, traces, legend, path):
    local = led_library(path.parent) if any(row[0]=="led" for row in parts.values()) else None
    board = pcb.NewBoard(str(path))
    nets = {}
    mm = pcb.FromMM

    def point(x, y):
        return tile.V(40+x, 25+y)

    for ref, (kind, value, labels, (x, y, angle), _) in parts.items():
        lib, name = PARTS[kind][1].split(":")
        fp = tile.load_fp(local if lib == "Bench" else tile.KICAD_FP / (lib+".pretty"), name)
        fp.SetFPID(pcb.LIB_ID(lib, name))
        fp.SetReference(ref)
        fp.SetValue(value)
        fp.Reference().SetVisible(False)
        fp.SetPath(pcb.KIID_PATH("/"+tile.uid(part, ref)))
        fp.SetSheetname("/")
        fp.SetSheetfile(path.with_suffix(".kicad_sch").name)
        fp.SetPosition(point(x, y))
        fp.SetOrientationDegrees(angle)
        board.Add(fp)
        assert len(list(fp.Pads())) == len(labels)
        for pad in fp.Pads():
            label = labels[int(pad.GetNumber())-1]
            if label not in nets:
                net_name = (f"unconnected-(U1-Pin_{pad.GetNumber()}-Pad{pad.GetNumber()})"
                            if label.startswith("NC") else "/"+label)
                nets[label] = pcb.NETINFO_ITEM(board, net_name)
                board.Add(nets[label])
            pad.SetNet(nets[label])
    finish_board(board, nets, h, traces, legend, point, path)


def finish_board(board, nets, h, traces, legend, point, path, *, smt=False):
    mm = pcb.FromMM
    for label, pts, width in traces:
        for a, b in zip(pts, pts[1:]):
            track = pcb.PCB_TRACK(board)
            track.SetStart(point(*a))
            track.SetEnd(point(*b))
            track.SetWidth(mm(width))
            track.SetLayer(pcb.F_Cu)
            track.SetNet(nets[label])
            board.Add(track)
    for label, x, y, size in legend:
        t = pcb.PCB_TEXT(board)
        t.SetText(label)
        t.SetLayer(pcb.F_SilkS)
        t.SetTextSize(tile.V(size, size))
        t.SetTextThickness(mm(0.16))
        t.SetPosition(point(x, y))
        board.Add(t)
    corners = [(0, 0), (W, 0), (W, h), (0, h)]
    for i, (x, y) in enumerate(corners):
        edge = pcb.PCB_SHAPE(board)
        edge.SetShape(pcb.SHAPE_T_SEGMENT)
        edge.SetLayer(pcb.Edge_Cuts)
        edge.SetStart(point(x, y))
        edge.SetEnd(point(*corners[(i+1) % 4]))
        edge.SetWidth(mm(0.05))
        board.Add(edge)
        hole = tile.load_fp(tile.KICAD_FP / "MountingHole.pretty", "MountingHole_3.2mm_M3")
        hole.SetReference(f"H{i+1}")
        hole.Reference().SetVisible(False)
        hole.SetAttributes(hole.GetAttributes() | pcb.FP_EXCLUDE_FROM_BOM | pcb.FP_EXCLUDE_FROM_POS_FILES | pcb.FP_BOARD_ONLY)
        hole.SetPosition(point(5 if not x else W-5, 5 if not y else h-5))
        board.Add(hole)
        for layer in (pcb.F_Cu, pcb.B_Cu):
            clear = pcb.ZONE(board)
            clear.SetIsRuleArea(True)
            clear.SetLayer(layer)
            clear.SetDoNotAllowZoneFills(True)
            clear.SetDoNotAllowPads(False)
            clear.SetDoNotAllowFootprints(False)
            clear.SetDoNotAllowTracks(False)
            outline = clear.Outline()
            outline.NewOutline()
            for dx, dy in ((-4,-4), (4,-4), (4,4), (-4,4)):
                v = hole.GetPosition() + tile.V(dx, dy)
                outline.Append(v.x, v.y)
            board.Add(clear)
    for layer, name in [(pcb.B_Cu, "GND"), (pcb.F_Cu, "VCC")]:
        zone = pcb.ZONE(board)
        zone.SetLayer(layer)
        zone.SetNet(nets[name])
        if smt:
            zone.SetPadConnection(pcb.ZONE_CONNECTION_FULL)
        zone.SetLocalClearance(mm(0.3))
        zone.SetMinThickness(mm(0.35))
        zone.SetThermalReliefGap(mm(0.35))
        zone.SetThermalReliefSpokeWidth(mm(0.45))
        outline = zone.Outline()
        outline.NewOutline()
        for x, y in corners:
            v = point(0.6 if not x else W-0.6, 0.6 if not y else h-0.6)
            outline.Append(v.x, v.y)
        board.Add(zone)
    pcb.ZONE_FILLER(board).Fill(board.Zones())
    if not pcb.SaveBoard(str(path), board):
        raise RuntimeError(path)


def generate(part, root):
    directory = root / part
    directory.mkdir(parents=True, exist_ok=False)
    stem = directory / part
    h, parts, traces, legend = design(part)
    schematic(part, parts, stem.with_suffix(".kicad_sch"))
    tile.write_pro(stem.with_suffix(".kicad_pro"))
    layout(part, h, parts, traces, legend, stem.with_suffix(".kicad_pcb"))
    with (directory / "bom.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["Reference", "Value", "Footprint", "Assembly"])
        for ref, (kind, value, *_) in parts.items():
            method = "socket only" if ref == "U1" else ("probe post" if kind == "tp" else "hand")
            writer.writerow([ref, value, PARTS[kind][1], method])
    print(part, len(parts), "schematic components", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("parts", nargs="+", choices=list(SPECS))
    options = parser.parse_args()
    for name in options.parts:
        generate(name, options.out)
