"""Check a review ZIP against the saved UNI32 and its lettering."""
from collections import Counter
from pathlib import Path
import re
import sys
from zipfile import ZipFile
import pcbnew as pcb

import generate_uni32 as gen
import audit_bench_pcba as audit

archive=Path(sys.argv[1])
board=pcb.LoadBoard(str((gen.BASE/"UNI32/UNI32.kicad_pcb").resolve()))
def fabrication(path, part, board):
    slots=Counter()
    paste = Counter()
    drills = {"PTH": Counter(), "NPTH": Counter()}
    for pad in board.GetPads():
        pos = pad.GetPosition()
        if pad.IsOnLayer(pcb.F_Paste):
            paste[pos.x, -pos.y] += 1
        if pad.IsOnLayer(pcb.B_Paste):
            raise ValueError("bottom paste")
        drill = pad.GetDrillSize()
        if drill.x:
            if drill.x!=drill.y:
                assert pad.GetParentFootprint().GetReference()=="J1"
                assert (drill.x,drill.y)==(600000,1200000)
                slots[round(pos.x/1000),round(-pos.y/1000),600,600]+=1
                continue
            plated = pad.GetAttribute() != pcb.PAD_ATTRIB_NPTH
            drills["PTH" if plated else "NPTH"][pos.x, -pos.y, drill.x//1000] += 1
    for via in board.GetTracks():
        if isinstance(via, pcb.PCB_VIA):
            pos = via.GetPosition()
            drills["PTH"][pos.x, -pos.y, via.GetDrillValue()//1000] += 1
    with ZipFile(path) as z:
        layers = ["F_Cu", "In1_Cu", "In2_Cu", "B_Cu", "F_Mask", "B_Mask", "F_Paste", "B_Paste",
                  "F_Silkscreen", "B_Silkscreen", "Edge_Cuts"]
        audit.same(sorted(z.namelist()), sorted([f"{part}-{l}.gbr" for l in layers]+
             [f"{part}-{l}.drl" for l in drills]), part, "ZIP")
        for side in ("F", "B"):
            data = z.read(f"{part}-{side}_Paste.gbr").decode()
            flashes = Counter((int(x), int(y)) for x, y in re.findall(r"X(-?\d+)Y(-?\d+)D03\*", data))
            audit.same(flashes, paste if side == "F" else Counter(), part, side, "paste")
        for file, points in drills.items():
            data=z.read(f"{part}-{file}.drl").decode()
            normal=[]
            actual=Counter()
            tool={}
            for line in data.splitlines():
                if re.fullmatch(r"T\d+C[.\d]+",line):
                    k,diam=line.split("C")
                    tool[k]=round(float(diam)*1000)
                if re.fullmatch(r"T\d+",line):
                    dia=tool[line]
                if "G85" in line:
                    x,y,x2,y2=map(float,re.fullmatch(r"X([.\d-]+)Y([.\d-]+)G85X([.\d-]+)Y([.\d-]+)",line).groups())
                    assert x==x2 and file=="PTH"
                    actual[round(x*1000),round((y+y2)*500),dia,round(abs(y-y2)*1000)]+=1
                else:
                    normal.append(line)
            assert sum(slots.values())==4
            audit.same(actual,slots if file=="PTH" else Counter(),"slots")
            # Excellon decimals are in 1 um units. Accept either rounding
            # at an exact half-step. Consume every source hit exactly once.
            actual=audit.holes("\n".join(normal))
            for x,y,dia in points.elements():
                match=[(u,v,dia) for u in {x//1000,(x+999)//1000}
                       for v in {y//1000,(y+999)//1000}
                       if abs(x-u*1000)<=500 and abs(y-v*1000)<=500 and actual[u,v,dia]>0]
                assert len(match)==1,(file,x,y,dia,match)
                actual[match[0]]-=1
            assert not +actual,(file,list((+actual).items())[:3])
    return sum(paste.values())


paste=fabrication(archive,"UNI32",board)
design=gen.Design()
smt={f.GetReference():f for f in board.GetFootprints() if f.GetReference() in design.fields}
hand={f.GetReference():f for f in board.GetFootprints() if f.GetReference().startswith("J") and f.GetReference() not in smt}
audit.check_tables(gen.BASE/"UNI32",smt,hand,design.fields)
with ZipFile(archive) as z:
    for side,layer in (("F",pcb.F_Cu),("In1",pcb.In1_Cu),("In2",pcb.In2_Cu),("B",pcb.B_Cu)):
        actual=Counter((int(x),int(y)) for x,y in re.findall(r"X(-?\d+)Y(-?\d+)D03\*",z.read(f"UNI32-{side}_Cu.gbr").decode()))
        want=Counter()
        for p in board.GetPads():
            if p.IsOnLayer(layer) and p.GetAttribute()!=pcb.PAD_ATTRIB_NPTH:
                v=p.GetPosition()
                want[v.x,-v.y]+=1
        for v in board.GetTracks():
            if isinstance(v,pcb.PCB_VIA):
                pt=v.GetPosition()
                want[pt.x,-pt.y]+=1
        assert actual==want,(side,len(actual-want),len(want-actual))
        print(side,sum(actual.values()),"flashes")
    data=z.read("UNI32-F_Silkscreen.gbr").decode()
    boxes=Counter()
    for region in re.findall(r"G36\*(.*?)G37\*",data,re.S):
        pairs=re.findall(r"X(-?\d+)Y(-?\d+)D0[12]\*",region)
        if len(pairs)==5 and len(set(pairs))==4:
            xx,yy=zip(*[(int(x),-int(y)) for x,y in pairs])
            boxes[min(xx),min(yy),max(xx),max(yy)]+=1
    count=0
    for text,x,y,font,pitch in design.labels:
        assert pitch>=.15
        blocks=gen.bank_silk.blocks(font,text)
        # The two polarity marks are symbols. Check their strokes and presence too.
        if any(ch.isalnum() for ch in text):
            assert (max(b[3] for b in blocks)-min(b[1] for b in blocks))*pitch>=1,text
        for a,b,c,d in blocks:
            left=gen.tile.V(x+pitch*a,y+pitch*b)
            right=gen.tile.V(x+pitch*c,y+pitch*d)
            box=(left.x,left.y,right.x,right.y)
            assert boxes[box]>0,(text,box)
            boxes[box]-=1
            count+=1
    print(paste,"paste apertures;",len(design.labels),"labels;",count,"rectangles; drills OK")
