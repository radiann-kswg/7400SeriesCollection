"""Render the Collection's pixel lettering as filled KiCad silkscreen geometry."""
from functools import lru_cache
from pathlib import Path
import re
import pcbnew as pcb
from PIL import ImageFont

FONTS=Path(__file__).resolve().parents[1]/"third_party/fonts"
TYPE="x8y12pxDenkiChip"
BODY="x12y12pxMaruMinya"
VALUE="x14y24pxHeadUpDaisy"


@lru_cache(None)
def face(name):
    f=FONTS/(name+".ttf") if name==VALUE else FONTS/name/"fonts/ttf"/(name+".ttf")
    font=ImageFont.truetype(str(f),24 if name==VALUE else 12)
    if font.getname()[0]!=name:
        raise ValueError(f)
    return font


@lru_cache(None)
def blocks(name,label):
    """Merge equal scan runs vertically. Coordinates are in the native pixel grid."""
    mask=face(name).getmask(label,mode="1")
    left,top,right,bottom=mask.getbbox()
    w,h=mask.size
    active={}
    result=[]
    for y in range(top,bottom):
        spans={}
        x=left
        while x<right:
            if not mask[y*w+x]:
                x+=1
                continue
            start=x
            while x<right and mask[y*w+x]:
                x+=1
            span=start,x
            spans[span]=active.pop(span,y)
        result.extend((a,c,b,y) for (a,b),c in active.items())
        active=spans
    result.extend((a,c,b,bottom) for (a,b),c in active.items())
    assert sum((b-a)*(d-c) for a,c,b,d in result)==sum(bool(v) for v in mask)
    return [(a-(left+right)/2,c-(top+bottom)/2,b-(left+right)/2,d-(top+bottom)/2)
            for a,c,b,d in result]


def lettering(label,size):
    # Offsets are measured from the text anchor in the local station frame.
    if label=="-       +":
        return [(TYPE,c,.20,x) for c,x in (("-",-2.58),("+",2.5))]
    if label=="V  V  -  -":
        return [(TYPE,c,.16,2.54*(i-1.5)) for i,c in enumerate("VV--")]
    if label in ("H  P","P  H"):
        return [(TYPE,c,.16,2.54*(i-.5)) for i,c in enumerate(label.replace(" ",""))]
    if label=="H     L":
        return [(TYPE,c,.16,x) for c,x in (("H",-2.25),("L",2.25))]
    if re.fullmatch("[A-F] 5V",label):
        return [(TYPE,label[0],.18,-1.8),(VALUE,"5V",.105,.8)]
    if label in ("10n","22n","60k4","82k"):
        return [(VALUE,label,.08,0)]
    if label=="SN74S124N ONLY":
        return [(TYPE,"SN74S124N",.19,-2.7),(BODY,"ONLY",.18,6.0)]
    if label.endswith("OFF TO SET"):
        return [(TYPE,label[0],.16,-5.2),(BODY,"OFF TO SET",.16,.8)]
    if label in ("OFF   ON","NO CX PROBE","L = ON","181 BOTH"):
        return [(BODY,label,.16,0)]
    return [(TYPE,label,.20 if size==2 else .16,0)]


def rectangles(label,center,size,angle):
    x,y=center
    assert angle%180==0
    sign=1 if angle%360==0 else -1
    y-=sign*{"RUN":.8,"GND":.45}.get(label,0)
    for font,word,step,dx in lettering(label,size):
        for a,c,b,d in blocks(font,word):
            x1,x2=sorted(round((x+sign*(dx+i*step))*1e6) for i in (a,b))
            y1,y2=sorted(round((y+sign*i*step)*1e6) for i in (c,d))
            yield x1,y1,x2,y2


def render(board):
    for text in list(board.GetDrawings()):
        if not isinstance(text,pcb.PCB_TEXT) or text.GetLayer()!=pcb.F_SilkS:
            continue
        xy=text.GetPosition()
        label=text.GetText()
        for x,y,u,v in rectangles(label,(xy.x/1e6,xy.y/1e6),text.GetTextHeight()/1e6,
                                  text.GetTextAngleDegrees()):
            s=pcb.PCB_SHAPE(board)
            s.SetLayer(pcb.F_SilkS)
            s.SetShape(pcb.SHAPE_T_RECT)
            s.SetStart(pcb.VECTOR2I(x,y))
            s.SetEnd(pcb.VECTOR2I(u,v))
            s.SetWidth(0)
            s.SetFilled(True)
            board.Add(s)
        if label=="BENCH SMT  R5":
            # Keep one machine-readable revision per station off production layers.
            text.SetLayer(pcb.Cmts_User)
        else:
            board.Remove(text)
