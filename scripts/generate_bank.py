"""BENCH BANK R4. Generate an unscored 6 or 10 station assembly in a fresh directory."""
import argparse
from pathlib import Path
import re
import pcbnew as pcb

import generate_preflight as r1
import generate_bench_pcba as r2
import generate_bench_power as r3
import generate_specimen_tile as tile
import kicad_sch_gen as sg

LIB = dict(r3.LIB)
for n in (2, 4, 12):
    LIB[f"h{n}"] = (f"Connector_Generic:Conn_01x{n:02}",
                    f"Connector_PinHeader_2.54mm:PinHeader_1x{n:02}_P2.54mm_Vertical")
LIB["patch"] = ("Connector_Generic:Conn_02x12_Odd_Even",
                "Connector_PinHeader_2.54mm:PinHeader_2x12_P2.54mm_Vertical")
LIB["ground"] = ("Connector_Generic:Conn_02x08_Odd_Even",
                 "Connector_PinHeader_2.54mm:PinHeader_2x08_P2.54mm_Vertical")
LIB["strip"] = ("Connector_Generic:Conn_01x12",
                "Connector_PinSocket_2.54mm:PinSocket_1x12_P2.54mm_Vertical")

PITCH, HEIGHT = 54, 82


def dims(count):
    return count//2 * PITCH + 10, HEIGHT*2 + 10


def bank_nets(parts, count):
    for ref, (_, _, nets, _, _) in parts.items():
        index = int(re.search(r"(\d+)\d\d$", ref)[1])
        if not 1 <= index <= count or not all(n[0] == chr(64+index) for n in nets):
            raise ValueError((ref, nets))


LIB["vco"] = ("Connector_Generic:Conn_01x16","Package_DIP:DIP-16_W7.62mm_Socket")


def vco(put,line,via,tag):
    # One socket only. The timing nodes terminate on their own capacitor.
    put("J4","vco","S124 ONLY","FC2 FC1 RNG1 CX1A CX1B B1 Y1 GND GND Y2 B2 CX2A CX2B RNG2 VIC VIC",
        23,35,0,163,53)
    line("VIC",.95,(27.4625,20),(29.5,20),(31,21.5),(31,30),(30.62,30.38),
         (30.62,35),(30.62,37.54))
    line("VIC",.55,(29.5,20),(27,22.5),(4,22.5),(4,38.025))
    line("VIC",.55,(31,25),(50,25),(50,37.605),(45,37.605))
    for j,(sig,x,y,px,py) in enumerate((
            ("FC2",10,26.5,23,35),("FC1",10,33.5,23,37.54),
            ("RNG1",10,40.5,23,40.08),("RNG2",45,40.08,30.62,40.08))):
        u=208+j*49
        put(f"R{51+j*2}","r","1k5 1%","VIC "+sig,x,y-1.65,-90,u,38)
        put(f"R{52+j*2}","r","1k 1%",sig+" GND",x,y+1.65,-90,u,57)
        if j<3:
            line("VIC",.4,(4,y-2.475),(x,y-2.475))
        line("GND",.4,(x,y+2.475),(x+1.7,y+2.475))
        via(x+1.7,y+2.475)
        tx=15 if j<3 else 40
        put(f"TP{(1,2,3,14)[j]}","tp",sig,sig,tx,y,0,u,74)
        line(sig,.35,(x,y-.825),(x,y),(x,y+.825))
        line(sig,.35,(x,y),(tx,y),(px,py))
        tag(sig,tx,y-2.35)
    for j,y in enumerate((35,37.54)):
        put("C1" if j==0 else "C3","cap","100n","VIC GND",34.5,y,0,76+36*j,35)
        line("VIC",.65,(30.62,y),(33.725,y))
        line("GND",.45,(35.275,y),(36.8,y))
        via(36.8,y)
    for j,(x,px,num) in enumerate(((19,23,1),(34.7,30.62,2))):
        put(f"C{4+j}","cap",("10n","22n")[j],f"CX{num}A CX{num}B",x,43.89,-90 if not j else 90,
            83+39*j,56)
        for row in range(2):
            sig=f"CX{num}"+("AB"[row] if not j else "BA"[row])
            line(sig,.35,(px,42.62+row*2.54),(x,43.115+row*1.55))
        tag(("10n","22n")[j],x+(-3.8 if not j else 3.8),44.5)
        tx=(18,35.6)[j]
        put(f"TP{(7,10)[j]}","tp",f"Y{num}",f"Y{num}",tx,50.24,0,211+j*48,93)
        put(f"TP{(8,9)[j]}","tp","GND","GND",tx,53.5,0,211+j*48,111)
        line(f"Y{num}",.45,(px,50.24),(tx,50.24))
        line("GND",.45,(tx,53.5),(tx,55.3))
        via(tx,55.3)
        for y,t in ((50.24,f"Y{num}"),(53.5,"G")):
            tag(t,tx+(-3 if not j else 3),y)
        sx=(7,39)[j]
        sig,out=f"W{num}",f"B{num}"
        put(f"SW{num}","sw","ENABLE",sig+" "+sig+" GND",sx,76,0,18+92*j,90)
        put(f"R{31+j}","r","3k3 1%",sig+" VCC",sx-2.25,70,-90,48+92*j,90)
        put(f"R{33+j}","r","68 1%",sig+" "+out,sx+.75,70,90,73+92*j,90)
        line(sig,.35,(sx-2.25,69.175),(sx-4,69.175),(sx-4,72.3),(sx-2.25,72.3),
             (sx-2.25,74.2),(sx+.75,74.2),(sx+.75,70.825))
        line(out,.35,(px,47.7),(sx+.75,47.7),(sx+.75,69.175))
        line("GND",.4,(sx+2.25,74.2),(sx+2.25,72.7))
        via(sx+2.25,72.7)
        tag(f"EN{num}",sx,66.5)
        tag("OFF   ON",sx,80)
    tag("SN74S124N ONLY",27,59.5,1.55)
    tag("16-9   15-8",27,63)
    tag("NO CX PROBE",26.5,69)
    tag("B   1",22,31,1.35)
    tag("BENCH SMT  R5",27,-2.2)


def design(count,ccp8=False):
    if ccp8 and count!=6:
        raise ValueError("BANK6C only")
    if count not in (6, 10):
        raise ValueError(count)
    parts, tracks, vias, notes, flags = {}, [], [], [], []
    # R3 の端子台からラッチ出力までの検証済み配置と配線を共用。
    _, prev, route, _, holes, _ = r3.design("SN74S124N")
    width, height = dims(count)
    for i in range(count):
        seat = chr(65+i)
        rev = i >= count//2
        offset = 5 + i % (count//2) * PITCH
        sx, sy = 30 + 445*(i%2), 32 + 149*(i//2)

        def xy(x,y):
            return (width-offset-x, height-5-y) if rev else (x+offset, y+5)

        def put(ref, kind, value, nets, x, y, rot, u, v):
            tag, num = re.fullmatch(r"([A-Z]+)(\d+)",ref).groups()
            key = f"{tag}{i+1}{int(num):02}"
            if key in parts:
                raise ValueError(key)
            parts[key] = (kind, value, [seat+n for n in nets.split()], (*xy(x,y),(rot+180*rev)%360),
                          (sx+u,sy+v))

        def line(net, w, *points):
            tracks.append((seat+net, [xy(*pt) for pt in points],w))

        def via(x, y):
            vias.append((seat+"GND",xy(x,y)))

        def tag(text,x,y,size=1):
            notes.append((text,xy(x,y),size,180 if rev else 0))

        # シールドなしの各座は電源と帰路を両方とも分ける。
        for j,ref in enumerate(("J1","F1","Q1","U2","C9","C7","C8","R91","R92","TP91")):
            kind,val,nets,(x,y,ang),_ = prev[ref]
            if ccp8 and i==0 and ref=="R91":
                val=r3.LIMIT["SN74S181NC"][0]
            put(ref,kind,val," ".join(nets),x-45,y+2,ang,10+32*j,12)
        for net, pts, w in route:
            if net in ("VIN","VF","VP","ILIM","nFAULT","VM") or (
                net == "GND" and max(p[1] for p in pts) < 11 and min(p[0] for p in pts)>60 and max(p[0] for p in pts)<100):
                if net == "VM" and pts[-1] == (99,8):
                    pts = [pts[0], pts[1], (91.5,4.5), (95,8)]
                line(net,w,*[(x-45,y+2) for x,y in pts])
        for x,y in holes:
            if 60 < x < 100 and y < 11:
                via(x-45,y+2)
        for k in range(2):
            flags.append((seat+("VP" if k==0 else "GND"),sx+399+17*k,sy+12))
        put("J2","link","RUN","VM VCC",50,10,0,330,12)
        put("C2","bulk","47u 16V","VCC GND",6,20,0,355,12)
        line("GND",.45,(7.475,20),(9,20))
        via(9,20)
        put("R94","r","10k 1%","VCC GND",12,20,0,380,12)
        line("GND",.4,(12.825,20),(14.3,20))
        via(14.3,20)
        tag("-       +",5.5,16.5)
        tag(seat+" 5V",16,7,1.3)
        tag("FAULT",45.8,16.5)
        tag("RUN",50,8)
        tag("60k4" if ccp8 and i==0 else "82k",39,13.35)
        # VIC goes only to the two power patch posts and local capacitor.
        put("R93","sense","0R1 1%","VCC VIC",26,20,0,10,35)
        put("TP92","tp","S+","VCC",22,20,0,35,35)
        put("TP93","tp","S-","VIC",29.5,20,0,55,35)
        if ccp8 and i==1:
            line("VCC",.65,(22,20),(24.5375,20))
            vco(put,line,via,tag)
            continue
        put("J3","h4","V V G G","VIC VIC GND GND",33,21,90,77,35)
        put("C1","cap","100n","VIC GND",34.225,24.5,0,100,35)
        line("VCC",.65,(22,20),(24.5375,20))
        line("VIC",.9,(27.4625,20),(29.5,20),(32,20),(33,21),(35.54,21))
        line("VIC",.7,(33,21),(33,24.05),(33.45,24.5))
        line("GND",.5,(35,24.5),(36.5,24.5))
        via(36.5,24.5)
        tag("S+",22,17.6)
        tag("S-",29.5,17.6)
        tag("V  V  -  -",36.81,18.45)
        # Top aligned. Middle and outer right rows share the same contact.
        left = [f"P{k}" for k in range(1,13)]
        right = [f"P{k}" for k in range(24,12,-1)]
        for j, col in enumerate((left,right,right)):
            put("J"+str(4+j),"strip",("LEFT","300","600")[j]," ".join(col),
                19.38+7.62*j,30,0,130+34*j,48)
        for side, names in enumerate((left,right)):
            nets=[]
            for row,n in enumerate(names):
                k=int(n[1:])
                y=30+row*2.54
                pull=f"H{k}"
                nets.extend([n,pull] if side else [pull,n])
                put(f"R{k}","r","3k3 1%",pull+" VCC",50.6 if side else 3.4,y,
                    0 if side else 180,10+18*(k-1),93)
                put(f"TP{k}","tp",n,n,41.3 if side else 12.7,y,0,10+18*(k-1),113)
                line(n,.5,*([(27,y),(34.62,y),(41.3,y),(44.66,y)] if side else
                             [(9.34,y),(12.7,y),(19.38,y)]))
                line(pull,.35,*([(47.2,y),(49.775,y)] if side else [(6.8,y),(4.225,y)]))
                tag(str(k),38 if side else 15.9,y)
            put(f"J{7+side}","patch","P H" if side else "H P"," ".join(nets),
                44.66 if side else 6.8,30,0,235+45*side,48)
        tag("H  P",8.07,26.8)
        tag("P  H",45.93,26.8)
        tag("1",19.38,26.6,1.2)
        tag("300",27,26.6)
        if ccp8 and i==0:
            put("J13","h2","181 V","VIC P24",38.4,25.9,90,304,68)
            put("J14","h2","181 G","P12 GND",19.38,61.55,90,330,68)
            line("VIC",.85,(33.45,24.5),(33.45,25.9),(38.4,25.9))
            line("P24",.85,(40.94,25.9),(40.94,27.6),(39.8,28.74),(35.88,28.74),(34.62,30))
            line("P12",.85,(19.38,57.94),(19.38,61.55))
            tag("181 V",46,23.5)
            tag("181 G",26.6,61.55)
            tag("181 BOTH",27,15.3)
        else:
            tag("600",34.62,27.2)
        # Ground return posts are restricted to verified GND and resistor leads.
        put("J9","h12","GND x12"," ".join(["GND"]*12),7,65.4 if ccp8 and i==0 else 63,90,325,46)
        tag("GND",15,60.8)
        tag(seat,3,63.5,2)
        # Two manual inputs each have a definite H and a series resistor.
        alu=ccp8 and i==0
        iy=69.45 if alu else 68.5
        for j,x in enumerate((7,19)):
            sig,out = f"W{j+1}",f"B{j+1}"
            put(f"SW{j+1}","sw","LOW",sig+" "+sig+" GND",x,76,0,10+52*j,65)
            put(f"R{31+j}","r","3k3 1%",sig+" VCC",x-2.25,70,-90,10+52*j,45)
            put(f"R{33+j}","r","68 1%",sig+" "+out,x+.75,70,90,35+52*j,45)
            ix=x+(3.7 if alu else 4.3)
            put(f"J{10+j}","h2","IN GND",out+" GND",ix,iy,90 if alu else 0,35+52*j,65)
            line(sig,.35,(x-2.25,69.175),(x-4,69.175),(x-4,72.3),(x-2.25,72.3),
                 (x-2.25,74.2),(x+.75,74.2),(x+.75,70.825))
            line(out,.35,(x+.75,69.175),(x+.75,68.5),(ix,68.5),*([(ix,iy)] if alu else []))
            line("GND",.4,(x+2.25,74.2),(x+2.25,72.7))
            via(x+2.25,72.7)
            tag("IN"+str(j+1),x+6.5 if alu else x+4.3,72.3 if alu else 66)
            tag("H     L",x,80)
        # Four optional low-true LED branches, never hard-wired to a DUT.
        put("J12","h4","LED 1-4","A1 A2 A3 A4",39.5,63,90,352,40)
        for j in range(4):
            x=39.5+2.54*j
            put(f"R{41+j}","r","4k7 1%",f"A{j+1} K{j+1}",x,68,-90,364+19*j,57)
            put(f"D{j+1}","led","LOW",f"K{j+1} VCC",x,73,-90,364+19*j,75)
            line(f"A{j+1}",.35,(x,63),(x,67.175))
            line(f"K{j+1}",.35,(x,68.825),(x,72.2125))
            tag(str(j+1),x,60.7)
        tag("L = ON",43.3,77.5)
        tag("BENCH SMT  R5" if ccp8 else "BENCH SMT  R4",27,-2.2)
        tag(seat+"  OFF TO SET",31.5,75)
    bank_nets(parts,count)
    return parts, tracks, vias, notes, flags


def fields_for(parts):
    fields = {}
    for key, (kind,value,*_) in parts.items():
        if kind in ("power","link","strip","patch","ground","h2","h4","h12","tp","vco"):
            continue
        if kind in ("reserve","sense","limiter","fuse"):
            data = r3.NEW[{"reserve":"C9","sense":"R93","limiter":"U2","fuse":"F1"}[kind]]
        elif value=="68 1%":
            data = ("0603WAF6800T5E","C23228")
        elif value=="60k4 1%":
            data = r3.LIMIT["SN74S181NC"][1:]
        elif value=="82k 1%":
            data = r3.LIMIT["SN74S124N"][1:]
        else:
            data = r2.ORDER[value if kind in ("cap","r") else kind]
        fields[key] = [("MPN",data[0]),("LCSC Part #",data[1])]
    return fields


def schematic(name, parts, fields, flags, embedded, path):
    sheet = tile.uid(name,"sheet")
    body, symbols, pins = [], dict(embedded), {}
    for key in sorted({LIB[k][0] for k,*_ in parts.values()} | {"power:PWR_FLAG"}):
        lib,item = key.split(":")
        if key not in symbols:
            symbols[key] = sg.extract_sym_for_embed(lib,item)
        units = sg.parse_pins_by_unit(symbols[key],item)
        if key=="power:PWR_FLAG":
            continue
        if 1 not in units:
            raise ValueError((key,list(units)))
        pins[key] = units[1]
    for j,(net,x,y) in enumerate(flags,1):
        ref = f"#FLG{j:03}"
        x,y = x*1.27,y*1.27
        text = tile.sym_text("power:PWR_FLAG",x,y,ref,"PWR_FLAG","",tile.uid(name,ref),
                             sheet,name,["1"],in_bom=False)
        body.append("\n".join(l.replace("(effects (font","(effects (hide yes) (font")
                              if 'property "' in l and "(hide yes)" not in l else l
                              for l in text.splitlines())+"\n")
        body.extend([sg._wire(x,y,x,y+3.81),sg._net_label(net,x,y+3.81)])
        if j%2:
            title=f"{net[0]}    |    ISOLATED 5V   /   JP RUN   /   P1-P12 LEFT   /   P24-P13 RIGHT   /   SET LINKS WITH POWER OFF"
            if name=="BANK6C" and net[0]=="B":
                title="B    |    SN74S124N ONLY   /   ISOLATED 5V   /   OFF BEFORE INSERTION   /   NO CX PROBE"
            body.append(sg._sch_text(title,
                                     x-397*1.27,y-24,2.1))
    for ref,(kind,value,nets,_,(gx,gy)) in parts.items():
        key,fp = LIB[kind]
        x,y=gx*1.27,gy*1.27
        pp=pins[key]
        assert {int(p["num"]) for p in pp} == set(range(1,len(nets)+1))
        text=tile.sym_text(key,x,y,ref,value,fp,tile.uid(name,ref),sheet,name,
                           [p["num"] for p in pp],extra=fields.get(ref,()),in_bom=kind!="tp")
        vertical = {"power":6,"patch":20,"ground":15,"strip":20,"vco":26,"h4":9,"h12":20,"link":6,"h2":6,
                    "limiter":9,"sw":6,"pmos":8,"led":5}.get(kind)
        for l in text.splitlines():
            if 'property "Reference"' in l or 'property "Value"' in l:
                sign = -1 if '"Reference"' in l else 1
                dx, dy = (0,sign*vertical) if vertical else (6,sign*1.6)
                if kind=="tp":
                    dx,dy = 4,(-3.81 if sign<0 else 1.27)
                l=l.split("(at ")[0]+f"(at {x+dx:.3f} {y+dy:.3f} 0) (effects (font (size 1.1 1.1))))"
            body.append(l+"\n")
        for pin in pp:
            px,py = sg.pin_abs(x,y,pin["x"],pin["y"])
            if not vertical and kind!="tp" and py>y:
                body.append(sg._wire(px,py,px,py+2.54))
                py+=2.54
            body.append(sg._net_label(nets[int(pin["num"])-1],px,py,180 if pin["x"]>0 else 0))
    paper = '(paper "User" 1200 1020)' if name == "BANK10" else '(paper "A0")'
    path.write_text(f'(kicad_sch (version 20231120) (generator "bank") (uuid "{sheet}") {paper}\n'
                    f'(title_block (title "{name} independent DUT sockets") (rev "{5 if name=="BANK6C" else 4}"))\n'
                    '(lib_symbols\n'+"\n".join(symbols.values())+')\n'+"".join(body)+
                    '(sheet_instances (path "/" (page "1"))))\n',encoding="utf8")


class Panel:
    def __init__(self, count):
        self.count=count
        self.w,self.h=dims(count)
        self.tooling=((4,4),(self.w-4,self.h-4),(self.w-4,4))

    def finish(self,board,nets,traces,notes,path):
        mm=pcb.FromMM
        for net,pts,width in traces:
            for a,b in zip(pts,pts[1:]):
                t=pcb.PCB_TRACK(board)
                t.SetStart(tile.V(*a))
                t.SetEnd(tile.V(*b))
                t.SetWidth(mm(width))
                t.SetLayer(pcb.F_Cu)
                t.SetNet(nets[net])
                board.Add(t)
        for label,pt,size,angle in notes:
            t=pcb.PCB_TEXT(board)
            t.SetText(label)
            t.SetLayer(pcb.F_SilkS)
            t.SetTextSize(tile.V(size,size))
            t.SetTextThickness(mm(.16))
            t.SetPosition(tile.V(*pt))
            t.SetTextAngleDegrees(angle)
            board.Add(t)
        corners=[(0,0),(self.w,0),(self.w,self.h),(0,self.h)]
        for a,b in zip(corners,corners[1:]+corners[:1]):
            e=pcb.PCB_SHAPE(board)
            e.SetShape(pcb.SHAPE_T_SEGMENT)
            e.SetLayer(pcb.Edge_Cuts)
            e.SetWidth(mm(.05))
            e.SetStart(tile.V(*a))
            e.SetEnd(tile.V(*b))
            board.Add(e)
        for i in range(self.count):
            x=5+i%(self.count//2)*PITCH
            y=5
            if i>=self.count//2:
                x,y=self.w-x-PITCH,self.h-y-HEIGHT
            for layer,key in ((pcb.F_Cu,"VCC"),(pcb.B_Cu,"GND")):
                z=pcb.ZONE(board)
                z.SetLayer(layer)
                z.SetNet(nets[chr(65+i)+key])
                z.SetPadConnection(pcb.ZONE_CONNECTION_FULL)
                z.SetLocalClearance(mm(.3))
                z.SetMinThickness(mm(.25))
                poly=z.Outline()
                poly.NewOutline()
                for dx,dy in ((.5,.5),(PITCH-.5,.5),(PITCH-.5,HEIGHT-.5),(.5,HEIGHT-.5)):
                    poly.Append(mm(x+dx),mm(y+dy))
                board.Add(z)
        pcb.ZONE_FILLER(board).Fill(board.Zones())
        if not pcb.SaveBoard(str(path),board):
            raise RuntimeError(path)


def generate(root,count,ccp8=False):
    name="BANK6C" if ccp8 else f"BANK{count}"
    target=root/name
    target.mkdir(parents=True)
    local, embedded=r3.libraries(root)
    # No fitted component on a probe. Keep the 2 mm exposed circle and label
    # the pad directly. The 2.54 mm pitch leaves 0.54 mm mask between pads.
    tp = local/"TestPoint_Pad_D2.0mm.kicad_mod"
    src = tp.read_text(encoding="utf8")
    first = src.index("(fp_circle")
    src = src[:first]+src[src.index("(fp_circle",first+1):]
    tp.write_text(src.replace("(end 1.5 0)","(end 1.22 0)"),encoding="utf8",newline="\n")
    for table in ("fp-lib-table","sym-lib-table"):
        (target/table).write_bytes((r1.HOME.parent/"_preflight_power/SN74S124N"/table).read_bytes())
    parts, tracks, vias, notes, flags=design(count,ccp8)
    fields=fields_for(parts)
    stem=target/name
    tile.write_pro(stem.with_suffix(".kicad_pro"))
    schematic(name,parts,fields,flags,embedded,stem.with_suffix(".kicad_sch"))
    r2.layout(name,dims(count)[1],parts,tracks,notes,vias,stem.with_suffix(".kicad_pcb"),
              fields,local,library=LIB,bank=Panel(count))
    if ccp8:
        from bank_silk import render
        path = str(stem.with_suffix(".kicad_pcb"))
        board = pcb.LoadBoard(path)
        render(board)
        if not pcb.SaveBoard(path, board):
            raise RuntimeError(path)
    r2.assembly(target,name)
    print(name,"SMT",len(fields),flush=True)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("out",type=Path)
    cli.add_argument("count",type=int,choices=[6,10])
    cli.add_argument("--ccp8",action="store_true")
    args=cli.parse_args()
    generate(args.out,args.count,args.ccp8)
