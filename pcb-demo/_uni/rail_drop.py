"""Partial DC drop, not a pass result. Read routed internal contacts from saved KiCad copper."""
from pathlib import Path
import math
import re
import itertools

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
    assert width in (.30,.38,.85)
    squares[i]+=math.dist(p,q)/width
assert all(q>0 for q in squares[1:])


def drop(v,g,ma,foil=18):
    # 20 C, assumed foil thickness in micrometres. No pad spreading or return-plane model.
    resistance=lambda n:squares[n]*.01724/foil
    pos=ma*(2*.06+resistance(v))
    neg=ma*(.048+resistance(g))
    return round(pos+neg,2),round(neg,2)


def limits():
    # TI SLVSFC9C, rising threshold and leakage. R45 over R46+R47.
    for thresholds in [(1.183,1.223),(1.076,1.116)]:
        values=[v*(1+33000*a/(10330*b))+33000*a*leak
                for v,a,b,leak in itertools.product(thresholds,(.99,1.01),(.99,1.01),(-1e-7,1e-7))]
        print("OVLO V",round(min(values),4),round(max(values),4))
    for current in (.1,.4,1.6):
        print("IIL mA / pin V",current,round((.5/333.3+5.25/19800+current/1000)/(1/333.3+1/19800),5))


if __name__=="__main__":
    limits()
    for v,g in ((32,7),(32,10),(32,12),(5,28),(5,27)):
        print("P+ / P- / total mV, G rise mV at 100 and 370 mA",v,g,drop(v,g,100),drop(v,g,370))
    print("18um min/max mV at 100mA",*[func(drop(v,g,100)[0] for v,g in itertools.permutations(range(1,33),2))
                                       for func in (min,max)])
