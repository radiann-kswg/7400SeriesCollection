"""Verify R5 lettering down to actual Gerber regions, independent of installed GUI fonts."""
from collections import Counter
from itertools import groupby
from pathlib import Path
import re
from zipfile import ZipFile

import bank_silk as silk
import generate_bank as bank

ROOT=Path(__file__).resolve().parents[1]/"pcb-demo/_bank/BANK6C"


def check():
    _,_,_,labels,_=bank.design(6,ccp8=True)
    wanted=Counter()
    fonts=set()
    minima=[]
    for label,location,size,angle in labels:
        origin=bank.tile.V(*location)  # Same KiCad nm conversion as the source board.
        wanted.update(silk.rectangles(label,(origin.x/1e6,origin.y/1e6),size,angle))
        for family,word,step,_ in silk.lettering(label,size):
            fonts.add(family)
            mask=silk.face(family).getmask(word,mode="1")
            w,h=mask.size
            raw=list(mask)
            # Adjacent rectangles belong to one printed shape. Check continuous
            # ink lengths on horizontal and vertical scans, not strip thickness.
            runs=[raw[y*w:(y+1)*w] for y in range(h)]+[raw[x::w] for x in range(w)]
            minima.append(step*min(len(list(chunk)) for row in runs
                                  for ink,chunk in groupby(row) if ink))
            if word not in ("-","+"):
                box=mask.getbbox()
                assert step*(box[3]-box[1])>=1,(word,box)
    assert min(minima)>=.15 and fonts=={silk.TYPE,silk.BODY,silk.VALUE}
    assert all(v==1 for v in wanted.values())
    with ZipFile(ROOT/"BANK6C-R5.zip") as z:
        data=z.read("BANK6C-F_Silkscreen.gbr").decode()
    assert "%FSLAX46Y46*%" in data and "%MOMM*%" in data
    actual=Counter()
    for region in re.findall(r"G36\*(.*?)G37\*",data,re.S):
        xy=[(int(x),-int(y)) for x,y in re.findall(r"X(-?\d+)Y(-?\d+)D0[12]\*",region)]
        if len(xy)!=5 or xy[0]!=xy[-1]:
            continue
        xx,yy=zip(*xy)
        if len(set(xx))==len(set(yy))==2 and len(set(xy))==4:
            actual[min(xx),min(yy),max(xx),max(yy)]+=1
    missing=wanted-actual
    if missing:
        raise ValueError((sum(missing.values()),next(iter(missing))))
    print(len(labels),"labels",len(wanted),"rectangles in Gerber, minimum ink run",min(minima),"mm")


if __name__=="__main__":
    check()
