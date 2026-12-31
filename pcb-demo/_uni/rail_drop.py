"""Partial DC drop, not a pass result. Read routed internal contacts from saved KiCad copper."""
from pathlib import Path
import math
import re
import itertools
from functools import lru_cache

board=(Path(__file__).resolve().parent/"UNI32/UNI32.kicad_pcb").read_text(encoding="utf8")
squares=[0.0]*33
for block in board.split("(segment")[1:]:
    block=block.partition("(uuid")[0]
    if '(layer "In2.Cu")' not in block:
        continue
    match=re.search(r'\(net "/P(\d+)"\)',block)
    if not match:
        continue
    i=int(match[1])
    p,q=[tuple(map(float,p.split())) for p in re.findall(r"\((?:start|end) ([^)]*)\)",block)]
    width=float(re.search(r"\(width ([^)]*)\)",block)[1])
    assert width in (.30,.38,1.0,1.1)
    squares[i]+=math.dist(p,q)/width
assert all(q>0 for q in squares[1:])


def drop(v,g,ma,foil=18):
    # 20 C, assumed foil thickness in micrometres. No pad spreading or return-plane model.
    resistance=lambda n:squares[n]*.01724/foil
    pos=ma*(2*.06+resistance(v))
    neg=ma*(.048+resistance(g))
    return round(pos+neg,2),round(neg,2)


def limits(*, r72=1000):
    # U13 SBVS187G sec 6.5. Input currents are specified at 6.5/0.1 V.
    # Apply these as sensitivity cases, not guaranteed limits at 400 mV.
    # TI SLVSFC9C table 6.5. Worst signs for divider tolerances and pin leakage.
    # Each physical resistor can vary independently. Values in ohms.
    for name,upper,lower,leaks in [
            ("UV",[(120000,.001)],[(10000,.001),(r72,.01)],(-25e-9,25e-9)),
            ("OV",[(130000,.001)],[(10000,.001),(47,.01)],(-15e-9,15e-9)),
            ("OVLO",[(37400,.001)],[(10000,.001),(150,.01)],(-1e-7,1e-7)),
            ("PGTH",[(20000,.01),(10000,.001)],[(10000,.001)],(-1e-7,3e-7))]:
        def bounds(resistors):
            return [sum(r*(1+sign*t) for r,t in resistors) for sign in (-1,1)]
        edges=[("rise",(1.183,1.223)),("fall",(1.076,1.116))]
        if name in ("UV","OV"):
            edges=[("rise",(.396,.404)),("fall",(.387,.400))]
        for edge,thresholds in edges:
            values=[v*(1+top/bottom)+top*leak for v,top,bottom,leak in
                    itertools.product(thresholds,bounds(upper),bounds(lower),leaks)]
            yield name,edge,min(values),max(values)


def pullup(vic,load_ua,diode_v=.410):
    """DC scenario. Total sinking leakage includes DUT, switch and signal port."""
    return vic-diode_v-20200*load_ua*1e-6


@lru_cache(maxsize=2)
def supply_181(mil=600):
    """R5 DIP24 at J8 with J9 or J10. Count one VIN contact and no via barrels, planes or sockets."""
    spans=[]
    for block in board.split("(segment")[1:]:
        block=block.partition("(uuid")[0]
        m=re.search(r'\(net "/(VIN|VF|VP|VIC|PS32|P32|P12)"\)',block)
        if not m:
            continue
        layer=re.search(r'\(layer "([^"]+)"',block)[1]
        if layer not in ("F.Cu","B.Cu"):
            continue
        w=float(re.search(r"\(width ([^)]*)\)",block)[1])
        p,q=[tuple(map(float,p.split())) for p in re.findall(r"\((?:start|end) ([^)]*)\)",block)]
        spans.append((m[1],layer,w,p,q))

    def path(net,layer,widths,count,keep=lambda p,q:True):
        matches=[math.dist(p,q)/w for n,z,w,p,q in spans
                 if (n,z)==(net,layer) and w in widths and keep(p,q)]
        assert len(matches)==count,(net,layer,widths,len(matches))
        return sum(matches)*.01724/35

    # USB A9 to U5 and on to U2. Ignore side branches to sensors and bypass capacitors.
    upstream=path("VIN","F.Cu",[.6],2)+path("VF","F.Cu",[.75,.25],3)
    upstream+=path("VP","F.Cu",[.7,.25],4)
    # Stop at the P32 tap on the horizontal VIC trunk, not at the far P1 end.
    trunk=path("VIC","F.Cu",[.7,1.1],13,lambda p,q:q[0]>126 or p[1]<40)
    trunk+=path("VIC","B.Cu",[1.8],3,lambda p,q:q[0]>170)
    taps=[p[0] for n,z,w,p,q in spans if n=="VIC" and z=="F.Cu" and w==.55]
    assert len(taps)==32 and max(taps)==178.1875
    trunk+=((179-max(taps))/1.8+1.5/.55)*.01724/35
    cell=path("PS32","F.Cu",[.48],5)+path("PS32","B.Cu",[.55],2)
    cell+=path("P32","F.Cu",[.5],2,lambda p,q:160<p[1]<170)
    cell+=path("P12","B.Cu",[.5],2)+path("P12","F.Cu",[.5],1,lambda p,q:p[1]>=170)
    # J8 and J10 are 8.38 mm inboard. J9 is 16 mm inboard on the same track.
    assert mil in (300,600)
    for net in ("P12","P32"):
        run=path(net,"F.Cu",[.5],1,lambda p,q:p[1]<120)
        assert abs(run*35*.5/.01724-(16 if net=="P32" else 8.38))<1e-5
        cell+=run*(8.38/16 if net=="P32" and mil==600 else 1)
    return upstream,trunk,cell


def estimate_181(ma,foil=18,ptc=.180,mil=600):
    # Sensitivity scenario, mixed test conditions. Not a worst-case guarantee.
    # Assume another 6 mA upstream for R4 and housekeeping. H links open.
    upstream,trunk,cell=supply_181(mil)
    partial=drop(32,12,ma,foil)[0]
    common=(ma+6)*(upstream+.045+.135+ptc)
    return round(partial+common+ma*(trunk+cell),2)


if __name__=="__main__":
    for name,edge,lo,hi in limits():
        print(name,edge,round(lo,4),round(hi,4))
    for ua in (1,10,40,60):
        print("4.75 V H-link uA / V",ua,pullup(4.75,ua))
    for current in (.1,.4,1.6):
        print("IIL mA / pin V",current,round((.5/333.3+5.25/19800+current/1000)/(1/333.3+1/19800),5))
    for v,g in ((32,7),(32,10),(32,12),(5,28),(5,27)):
        print("partial: P+ / P- / total mV, G rise mV at 100 and 370 mA",v,g,drop(v,g,100),drop(v,g,370))
    print("18um min/max mV at 100mA",*[func(drop(v,g,100)[0] for v,g in itertools.permutations(range(1,33),2))
                                       for func in (min,max)])
    print("DIP24 outer copper mOhm: before U2, VIC, cell",*[round(1000*r,2) for r in supply_181()])
    for ma in (80,100,200,250,285,370):
        for foil in (15.2,18,30,35):
            print("P32/P12 mA, um, partial, 600/300 mil extended mV",ma,foil,drop(32,12,ma,foil)[0],estimate_181(ma,foil),estimate_181(ma,foil,mil=300))
