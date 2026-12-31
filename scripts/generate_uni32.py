"""Generate UNI32 in a new output folder with KiCad's Python. No writes to R1-R5."""
import json
from pathlib import Path
import sys
import pcbnew as pcb

import bank_silk
import generate_bank as bank
import generate_bench_pcba as smt
import generate_bench_power as power
import generate_specimen_tile as tile
import kicad_sch_gen as sg

NAME = "UNI32"
BASE = Path(__file__).resolve().parents[1] / "pcb-demo/_uni"
LIB = dict(bank.LIB)
LIB["io"] = ("BenchPower:PCA9535CPW", "Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm")
for n in [3, 8, 12, 16]:
    LIB[f"socket{n}"] = (f"Connector_Generic:Conn_01x{n:02}",
                         f"Connector_PinSocket_2.54mm:PinSocket_1x{n:02}_P2.54mm_Vertical")
LIB["bank"] = ("Connector_Generic:Conn_02x16_Odd_Even",
               "Connector_PinHeader_2.54mm:PinHeader_2x16_P2.54mm_Vertical")
import uni32_protection as protection
LIB["steer"]=("Device:D_Schottky","Diode_SMD:D_SOD-323")
protection.register(LIB)
W, H = 120, protection.HEIGHT


class Design:
    def __init__(self):
        self.parts, self.lines, self.vias, self.labels = {}, [], [], []
        self.fields = {}
        self.tooling = [(4, 35), (116, 4), (116, 104)]
        self.top()
        self.side(0)
        self.side(1)
        self.control()
        self.added=set()
        first=set(self.parts)-{"J1","F1"}
        self.matrix={}
        protection.extra(self)
        self.added=[ref for ref in self.parts if ref not in first and not ref.startswith("D")
                    and not (ref.startswith("C") and int(ref[1:])>=100)]

    def put(self, ref, kind, val, nets, x, y, angle=0):
        assert ref not in self.parts
        self.parts[ref] = kind, val, nets.split(), (x, y, angle), None
        if kind in protection.CUSTOM:
            mpn,_,_,code=protection.CUSTOM[kind]
        elif kind=="r" and val.endswith(" 0.1%"):
            mpn,code=protection.PRECISION[val.split()[0]]
        elif kind=="rail_io":
            mpn,code="TCA9539PWR","C131972"
        elif kind=="power_n":
            mpn,code="AO3400A","C20917"
        elif kind=="nmos":
            mpn, code="2N7002","C8545"
        elif kind=="r" and val.split()[0] in protection.R:
            r,code=protection.R[val.split()[0]]
            mpn="0603WAF"+r+"T5E"
        elif kind == "io":
            mpn, code = "PCA9535CPW,118", "C2652292"
        elif kind=="steer":
            mpn,code="BAS70WS","C77312"
        elif val == "220k 1%":
            mpn, code = "0603WAF2203T5E", "C22961"
        elif kind.startswith("socket") or kind == "bank":
            return
        else:
            self.fields.update(bank.fields_for({ref: self.parts[ref]}))
            return
        self.fields[ref] = [("MPN", mpn), ("LCSC Part #", code)]

    def line(self, net, *pts, width=.25, back=False):
        self.lines.append((net, pts, width, back))

    def tag(self, text, x, y, font=bank_silk.TYPE, pitch=.16):
        self.labels.append((text, x, y, font, pitch))

    def top(self):
        # Adafruit 5691, display up, USB left. JP1 and JP3 numbered from USB.
        put, line, tag = self.put, self.line, self.tag
        put("J2","socket16","5691 LONG",
            "RST V33 V33 GND A0 A1 A2 A3 A4 A5 SCK MOSI MISO RX TX TXD0", 6.35,5,90)
        put("J3","socket12","5691 SHORT",
            "BAT FEN USB D13 D12 D11 D10 nFAULT RGB BEAT SCL SDA", 16.51,25.32,90)
        # The reference orientation is viewed from the display side.
        tag("USB",5,29)
        tag("RST",6.35,1.8)
        tag("SDA",44.45,28.6)
        tag("ESP32 S3   TFT   5691",24,15)
        tag("UNI32",67,30, pitch=.29)
        tag("R2   HOLD",67,35)
        tag("POWER OFF TO SET",28,36,bank_silk.BODY)
        # Reuse R3 protection. EN is NOT tied to VP. Physical link in series with D5.
        _, old, traces, _, holes, _ = power.design("SN74S124N")
        for ref in ("J1","F1","Q1","U2","C7","C8","C9","R91","TP91"):
            k,v,nets,(x,y,ang),_ = old[ref]
            if ref=="U2":
                nets = ["VP","GND","EN","nFAULT","ILIM","VIC"]
            put(ref,k,"220k 1%" if ref=="R91" else v," ".join(nets).replace("VM","VIC"),x+8,y,ang)
        for net, pts, w in traces:
            if net in ("VIN","VF","VP","ILIM","nFAULT","VM","GND") and max(x for x,y in pts)<99 and max(y for x,y in pts)<16:
                if net=="VP" and len(pts)<5:
                    continue
                line("VIC" if net=="VM" else net,*[(x+8,y) for x,y in pts],width=w)
        self.vias += [("GND",(x+8,y)) for x,y in holes if 60<x<100 and y<11]
        put("J4","link","ARM KEY","REQ EN",80,16)
        put("R1","r","1k 1%","ARM DRIVE",71.5,17)
        put("R2","r","10k 1%","EN GND",85,16)
        put("R3","r","10k 1%","V33 nFAULT",96,19)
        put("R4","r","1k 1%","VIC GND",103,20)
        put("C1",*self.parts["C9"][:2],"VIC GND",102.475,10)
        put("TP1","tp","DUT","VIC",74,41)
        put("TP2","tp","0V","GND",74,44)
        put("C2","cap","100n","VIC GND",47,44)
        put("C3","cap","100n","VIC GND",73,48)
        put("J7","h4","RGB AUX","RGB GND V33 nFAULT",91,31,90)
        put("R5","r","4k7 1%","V33 SCL",53,21)
        put("R6","r","4k7 1%","V33 SDA",53,24)
        tag("-   +",58.46,15)
        tag("DUT",56,19)
        tag("5V",62,19,bank_silk.VALUE,.16)
        tag("KEY",81,22)
        tag("FAULT",95,11)


        tag("V",77,41)
        tag("G",77,44)
        tag("AUX   DATA G 3V FLT",95,27)
        tag("NO LED POWER",95,35)
        tag("P1",52.38,47.6)
        tag("300",60,47.6)
        tag("600",67.62,47.6)
        tag("ONE DUT ONLY",69,94,bank_silk.BODY)

        tag("5V MAX NOMINAL   EXT CC OVP",83,104)
        # Strips allow one 300 or 600 mil part, aligned to the top end.
        put("J8","socket16","TOP PIN 1"," ".join(f"P{i}" for i in range(1,17)),52.38,50.95)
        for j,x in enumerate((60,67.62)):
            put(f"J{9+j}","socket16",["300","600"][j]," ".join(f"P{i}" for i in range(32,16,-1)),x,50.95)

    def side(self, side):
        # Rotational symmetry. Pin bit 7..0 then 15..8 in physical order.
        def xy(x,y):
            return (W-x,140-y) if side else (x,y)
        def put(ref,k,v,n,x,y,r=0):
            self.put(ref,k,v,n,*xy(x,y),(r+side*180)%360)
        def line(net,*pts,w=.25,back=False):
            self.line(net,*[xy(*p) for p in pts],width=w,back=back)
        start = side*16 + 1
        channels = [start + (i^7) for i in range(16)]
        io = [f"S{p}" for p in channels]
        addr = "V33" if side else "GND"
        put(f"U{3+side}","io","PCA9535CPW",
            " ".join([f"IRQ{side}","GND","GND",*io[:8],"GND",*io[8:],addr,"SCL","SDA","V33"]),17,70,-90)
        put(f"C{4+side}","cap","100n","V33 GND",23,74.5)
        put(f"R{7+side}","r","10k 1%",f"IRQ{side} V33",23.5,65.5)
        put(f"J{11+side}","bank","H P"," ".join(f"H{p} P{p}" for p in range(start,start+16)),41.46,50.95)
        for i in range(16):
            p = start+i
            y = 50.95+2.54*i
            sign = -1 if i<8 else 1
            yy = y+sign*4.73
            put(f"R{100+p}","r","330 1%",f"S{p} P{p}",25.6,yy)
            put(f"R{200+p}","r","20k 1%",f"HP{p} H{p}",38,y)
            put(f"D{32+p}","steer","BAS70WS",f"HP{p} VIC",34.5,y,180)
            line(f"P{p}",(26.425,yy),(27.05,yy),(30.51,y+sign*1.27),
                 (42.73,y+sign*1.27),(44,y))
            line(f"H{p}",(38.825,y),(41.46,y))
            line(f"HP{p}",(37.175,y),(35.55,y),w=.35)
            line("VIC",(33.45,y),(31.65,y),w=.35)
            self.vias.append(("VIC",xy(31.65,y)))
            if i:
                line("VIC",(31.65,y-2.54),(31.65,y),w=.65,back=True)
            line(f"P{p}",(44,y),(60 if side else 52.38,y),w=.5)
            # TSSOP fan-out. Ports 0/1 are in opposing directions.
            x = 17 + (1.625 if i<8 else .975) - .65*(7-i if i<8 else i-8)
            line(f"S{p}",(x,70+sign*2.8625),(x,yy-sign*.75),(x+.75,yy),(24.775,yy))
            self.tag(str(p),*xy(48,y))
        for x,name in [(41.46,"H"),(44,"P")]:
            self.tag(name,*xy(x,47.6))
            self.tag(name,*xy(x,92.4))
        self.tag(f"0x2{side}",*xy(8,70))
        self.tag("330",*xy(25.6,70))
        self.tag("20k",*xy(38,46))

        line(f"IRQ{side}",(20.575,67.1375),(21.5,67.1375),(22.675,65.9625),(22.675,65.5))
        line("V33",(20.575,72.8625),(20.575,73.6),(21.475,74.5),(22.225,74.5),w=.3)
        line("V33",(22.225,74.5),(22.225,72.2),(23,71.425),(23,68.4),(24.325,67.075),(24.325,65.5))
        line("V33",(23,70),(24,70),w=.3)
        self.vias.append(("V33",xy(24,70)))
        line("SCL",(19.275,72.8625),(19.275,71.5),(18.775,71),(18.775,70))
        line("SDA",(19.925,72.8625),(19.925,71.5),(20.6,70.825),(20.6,70))
        self.vias.extend([(net,xy(x,70)) for net,x in [("SCL",18.775),("SDA",20.6)]])
        if side:
            line("V33",(18.625,72.8625),(18.625,74),(19.125,74.5),(21.475,74.5))

    def control(self):
        a = self.line
        def b(n,*p,w=.25):
            a(n,*p,width=w,back=True)
        def via(n,x,y):
            self.vias.append((n,(x,y)))
        a("EN",(80,18.54),(81.635,18.54),(84.175,16),(84.175,11.425),(85.7,9.9))
        a("VIC",(95.45,6.5),(95.45,4.5),(99.5,4.5),(101.525,6.525),(101.525,10),
          (101.525,19.35),(102.175,20),(102.175,21.5),(106,25.325),(106,38),(104,40),(51.11,40),width=1.10)
        a("VIC",(74,40),(74,41),width=.65)
        a("VIC",(46.225,44),(46.225,42),(48.225,40),(51.11,40),width=.6)
        a("VIC",(72.225,48),(72.225,40),width=.45)
        for x in (36,84):
            via("VIC",x,40)
            xx=31.65 if x==36 else 88.35
            b("VIC",(x,40),(x,44),(xx,48.35),(xx,50.95),w=.65)
        a("VIC",(36,40),(48.225,40),width=.5)
        # D9 sees the open-drain fault only. Three logic lines run along the back.
        a("nFAULT",(94,14.5),(96.825,17.325),(96.825,19),(98.62,20.795),(98.62,31))
        a("nFAULT",(34.29,25.32),(34.29,30.5),(37.79,34),(96.62,34),(98.62,32),(98.62,31))
        a("RGB",(36.83,25.32),(36.83,29),(38.83,31),(91,31))
        a("V33",(8.89,5),(11.43,5),(11.43,33),(15.43,37),(24,37),width=.4)
        via("V33",24,37)
        b("V33",(24,70),(24,37),(96,37),(96,70),w=.4)
        a("V33",(96.08,31),(96.08,32.5),(84.5,32.5),(84,32))
        via("V33",84,32)
        b("V33",(84,32),(84,12),(49,12))
        a("V33",(96.08,31),(96.08,28),(95.175,27.095),(95.175,19),width=.4)
        a("SCL",(41.91,25.32),(41.91,23),(46.91,18),(53.825,18),(53.825,21))
        a("SDA",(44.45,25.32),(44.45,24.5),(46.95,22),(55.5,22),(55.5,24),(53.825,24))
        a("V33",(52.175,21),(51,21),(50,20),(49,20))
        via("V33",49,20)
        b("V33",(49,25.5),(49,12),(15,12),(11.43,8.43),(11.43,5))
        a("V33",(52.175,24),(52.175,25.5))
        via("V33",52.175,25.5)
        b("V33",(52.175,25.5),(49,25.5))
        b("SCL",(41.91,25.32),(41.91,33))
        b("SDA",(44.45,25.32),(44.45,34.5))
        b("SCL",(18.775,70),(18.775,33),(43,33))
        via("SCL",43,33)
        a("SCL",(43,33),(46,33))
        via("SCL",46,33)
        b("SCL",(46,33),(101.225,33),(101.225,70))
        b("SDA",(20.6,70),(20.6,34.5),(99.4,34.5),(99.4,70))

    def finish(self, board, nets, traces, notes, path):
        mm = pcb.FromMM
        board.SetCopperLayerCount(4)
        for ref in ("J2","J3"):
            for i,n in enumerate(self.parts[ref][2],1):
                if sum(ns.count(n) for _,_,ns,_,_ in self.parts.values())==1:
                    nets[n].SetNetname(f"unconnected-({ref}-Pin_{i}-Pad{i})")
        for ref in ("U8","U9","U10","U11"):
            if ref not in self.parts: continue
            name=self.parts[ref][2][0]
            nets[name].SetNetname("unconnected-(%s-~{INT}-Pad1)"%ref)
        for ref in ("U5","U6","D32"):
            for n in self.parts[ref][2]:
                if sum(ns.count(n) for _,_,ns,_,_ in self.parts.values())==1:
                    num=self.parts[ref][2].index(n)+1
                    nets[n].SetNetname("unconnected-(%s-%s-Pad%s)"%(ref,protection.CUSTOM[self.parts[ref][0]][2].split()[num-1] if ref!="U6" else "~{FAULT}",num))
        for net,points,w,back in traces:
            for a,b in zip(points,points[1:]):
                t=pcb.PCB_TRACK(board)
                t.SetStart(tile.V(*a))
                t.SetEnd(tile.V(*b))
                t.SetWidth(mm(w))
                t.SetLayer(pcb.In2_Cu if back==2 else pcb.B_Cu if back else pcb.F_Cu)
                t.SetNet(nets[net])
                board.Add(t)
        for text,x,y,font,pitch in notes:
            for a,b,c,d in bank_silk.blocks(font,text):
                s=pcb.PCB_SHAPE(board)
                s.SetLayer(pcb.F_SilkS)
                s.SetShape(pcb.SHAPE_T_RECT)
                s.SetStart(tile.V(x+a*pitch,y+b*pitch))
                s.SetEnd(tile.V(x+c*pitch,y+d*pitch))
                s.SetFilled(True)
                s.SetWidth(0)
                board.Add(s)
        corners=[(0,0),(184,0),(184,H),(0,H)]
        for p,q in zip(corners,corners[1:]+corners[:1]):
            e=pcb.PCB_SHAPE(board)
            e.SetShape(pcb.SHAPE_T_SEGMENT)
            e.SetLayer(pcb.Edge_Cuts)
            e.SetWidth(mm(.05))
            e.SetStart(tile.V(*p))
            e.SetEnd(tile.V(*q))
            board.Add(e)
        for layer in [pcb.B_Cu,pcb.F_Cu,pcb.In1_Cu]:
            z=pcb.ZONE(board)
            z.SetLayer(layer)
            z.SetNet(nets["GND"])
            z.SetPadConnection(pcb.ZONE_CONNECTION_FULL)
            z.SetLocalClearance(mm(.3))
            z.SetMinThickness(mm(.25))
            poly=z.Outline()
            poly.NewOutline()
            for x,y in ([(11,0),(173,0),(184,11),(184,H-11),(173,H),(11,H),(0,H-11),(0,11)] if layer==pcb.In1_Cu else corners):
                poly.Append(mm(x+.6 if not x else x-.6),mm(y+.6 if not y else y-.6))
            board.Add(z)
        pcb.ZONE_FILLER(board).Fill(board.Zones())
        if not pcb.SaveBoard(str(path),board):
            raise RuntimeError(path)

    def schematic(self, path, embedded):
        sheet = tile.uid(NAME,"sheet")
        body, symbols, pins = [], dict(embedded), {}
        for key in sorted({LIB[k][0] for k,*_ in self.parts.values()} | {"power:PWR_FLAG"}):
            lib,item = key.split(":")
            if key not in symbols:
                symbols[key] = sg.extract_sym_for_embed(lib,item)
            if key!="power:PWR_FLAG":
                pins[key] = sg.parse_pins_by_unit(symbols[key],item)[1]
        for j,net in enumerate(("GND","VP","V33","USB"),1):
            ref=f"#FLG{j:03}"
            x,y=1.27*(40+35*j),1.27*66
            body.append(tile.sym_text("power:PWR_FLAG",x,y,ref,"PWR_FLAG","",tile.uid(NAME,ref),
                                      sheet,NAME,["1"],in_bom=False))
            body.extend([sg._wire(x,y,x,y+3.81),sg._net_label(net,x,y+3.81)])
        for label,y in [("UNI32   /   ESP32-S3 TFT     +     5V DUT ONLY   /   OPEN KEY BEFORE SETUP",18),
                        ("P1 AT TOP LEFT   /   AUTOMATIC RAILS   /   LOCKED   /   NO FREE POWER PATCH",284),
                        ("SINK ONLY   /   330R TO PORT   /   FIT H-P LINK ONLY FOR 20k PULL-UP VIA DIODE",410)]:
            body.append(sg._sch_text(label,38,y,2.5))
        used={}
        for _,_,ns,_,_ in self.parts.values():
            for n in ns:
                used[n]=used.get(n,0)+1
        for i,(ref,(kind,value,nets,_,_)) in enumerate(self.parts.items()):
            key,fp = LIB[kind]
            if ref in self.matrix:
                group,j=self.matrix[ref]
                gx,gy=46+49*group,680+32*j
            elif ref in self.added:
                j=self.added.index(ref)
                gx,gy=40+70*(j%12),164+(j//12)*23
            elif kind=="steer":
                j=int(ref[1:])-33
                gx,gy=34+54*(j%16),630+25*(j//16)
            elif ref.startswith("D") or ref[0]=="C" and int(ref[1:])>=100:
                j=int(ref[1:])-(1 if ref.startswith("D") else 101)
                gx=34+54*(j%16)
                gy=492+(j//16)*72+(0 if ref.startswith("D") else 35)
            elif ref[0]=="R" and int(ref[1:])>=100:
                row,p=divmod(int(ref[1:])-1,100)
                gx,gy=44+42*(p%8)*2,355+(p//8)*63+(row-1)*26
            elif ref in ["J8","J9","J10","J11","J12","U3","U4","C4","C5","R7","R8"]:
                j=["J8","J9","J10","J11","J12","U3","U4","C4","C5","R7","R8"].index(ref)
                gx,gy=47+84*(j if j<7 else j-7),265 if j<7 else 305
            else:
                gx,gy=45+80*(i%8),39+49*(i//8)
            x,y=gx*1.27,gy*1.27
            pp=pins[key]
            assert {int(p["num"]) for p in pp}==set(range(1,len(nets)+1)), (key,ref,pp,nets)
            text=tile.sym_text(key,x,y,ref,value,fp,tile.uid(NAME,ref),sheet,NAME,
                               [p["num"] for p in pp],extra=self.fields.get(ref,()),in_bom=kind!="tp")
            for l in text.splitlines():
                if 'property "Reference"' in l or 'property "Value"' in l:
                    dy=-1.6 if '"Reference"' in l else 1.6
                    dx=8 if kind=="tp" else 6
                    if kind in protection.CUSTOM or kind in ("io","bank","limiter","power","power_n","nmos","pmos","link","h4") or kind.startswith("socket"):
                        dx,dy=0,(max(abs(p["y"]) for p in pp)+7)*(1 if dy>0 else -1)
                    l=l.split("(at ")[0]+f"(at {x+dx:.3f} {y+dy:.3f} 0) (effects (font (size 1.1 1.1))))"
                body.append(l+"\n")
            for pin in pp:
                px,py=sg.pin_abs(x,y,pin["x"],pin["y"])
                net=nets[int(pin["num"])-1]
                if used[net]==1:
                    body.append(f"(no_connect (at {px:.3f} {py:.3f}))\n")
                else:
                    if pin["x"]==0 and py>y:
                        body.append(sg._wire(px,py,px,py+2.54))
                        py+=2.54
                    body.append(sg._net_label(net,px,py,180 if pin["x"]>0 else 0))
        path.write_text(f'(kicad_sch (version 20231120) (generator "uni32") (uuid "{sheet}") (paper "User" 2130 1520)\n'
                        '(title_block (title "UNI32   /   R5   /   HOLD") (rev "5"))\n'
                        '(lib_symbols\n'+"\n".join(symbols.values())+')\n'+"".join(body)+
                        '(sheet_instances (path "/" (page "1"))))\n',encoding="utf8",newline="\n")


def generate(root):
    target=root/NAME
    target.mkdir(parents=True)
    local,embedded=power.libraries(root)
    protection.libraries(root,local,embedded,LIB)
    for table in ("fp-lib-table","sym-lib-table"):
        (target/table).write_bytes((BASE.parent/"_bank/BANK6C"/table).read_bytes())
    d=Design()
    stem=target/NAME
    tile.write_pro(stem.with_suffix(".kicad_pro"))
    protection.configure(stem.with_suffix(".kicad_pro"))
    d.schematic(stem.with_suffix(".kicad_sch"),embedded)
    smt.layout(NAME,H,d.parts,d.lines,d.labels,d.vias,stem.with_suffix(".kicad_pcb"),
               d.fields,local,library=LIB,bank=d)
    smt.assembly(target,NAME)


if __name__=="__main__":
    generate(Path(sys.argv[1]))
