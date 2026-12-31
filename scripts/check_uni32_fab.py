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
paste=audit.fabrication(archive,"UNI32",board)
design=gen.Design()
smt={f.GetReference():f for f in board.GetFootprints() if f.GetReference() in design.fields}
hand={f.GetReference():f for f in board.GetFootprints() if f.GetReference().startswith("J")}
audit.check_tables(gen.BASE/"UNI32",smt,hand,design.fields)
with ZipFile(archive) as z:
    for side,layer in (("F",pcb.F_Cu),("B",pcb.B_Cu)):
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
