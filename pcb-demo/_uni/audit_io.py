"""Check saved copper pad assignments independently of generator and ERC."""
from pathlib import Path
from collections import Counter
import csv
import pcbnew

root=Path(__file__).resolve().parent/"UNI32"
board=pcbnew.LoadBoard(str(root/"UNI32.kicad_pcb"))
fps={x.GetReference():x for x in board.GetFootprints()}


def pin(ref,i,expected):
    p=fps[ref].FindPadByNumber(str(i))
    assert p.GetNetname()=="/"+expected,(ref,i,expected,p.GetNetname())
    return p.GetPosition()


for n in range(1,33):
    bank=(n-1)//16
    off=(n-1)%16
    sig="P"+str(n)
    pin("R"+str(100+n),1,f"S{n}")
    pin("R"+str(100+n),2,sig)
    pin("R"+str(200+n),1,"VIC")
    pin("R"+str(200+n),2,f"H{n}")
    pin(f"J{11+bank}",off*2+1,f"H{n}")
    a=pin(f"J{11+bank}",off*2+2,sig)
    b=pin("J8" if n<=16 else "J10",n if n<=16 else 33-n,sig)
    assert abs(a.y-b.y)<=2 and abs(b.y-pcbnew.FromMM(50.95+min(n-1,32-n)*2.54))<=2
    if bank:
        assert pin("J9",33-n,sig).y==b.y
    pin("U"+str(3+bank),(11 if off<8 else 28)-off,f"S{n}")
for u in ("U3","U4"):
    for i,net in {2:"GND",3:"GND",12:"GND",21:"V33" if u=="U4" else "GND",
                  22:"SCL",23:"SDA",24:"V33"}.items():
        pin(u,i,net)
for ref,nets in {"J1":"VIN GND","F1":"VIN VF","Q1":"GND VP VF",
                 "U2":"VP GND EN nFAULT ILIM VIC","R1":"ARM REQ","J4":"REQ EN",
                 "R2":"EN GND","R3":"V33 nFAULT","J5":"VIC P32","J6":"P7 GND",
                 "J13":"P8 GND","J14":"P10 GND","J15":"P12 GND",
                 "J16":"P14 GND","J17":"P16 GND","C3":"VIC GND","R91":"ILIM GND",
                 "J7":"RGB GND V33 nFAULT","TP1":"VIC","TP2":"GND"}.items():
    for j,sig in enumerate(nets.split(),1):
        pin(ref,j,sig)
assert fps["R91"].GetFieldText("MPN")=="0603WAF2203T5E"
assert fps["R91"].GetFieldText("LCSC Part #")=="C22961"
assert [(k,p.GetNumber()) for k,f in fps.items() if k.startswith("J")
        for p in f.Pads() if p.GetNetname()=="/VIC"]==[("J5","1")]
for i,k in enumerate("nFAULT RGB ARM SCL SDA".split(),8):
    pin("J3",i,k)
for i,k in enumerate(["V33","V33","GND"],2):
    pin("J2",i,k)
assert abs(pin("J2",2,"V33").y-pin("J3",12,"SDA").y)==20320000
assert pin("J3",12,"SDA").x==44450000
with (root/"bom.csv").open(encoding="utf8") as f:
    for row in csv.DictReader(f):
        for ref in row["Designator"].split(","):
            fp=fps[ref]
            assert fp.GetFieldText("MPN")==row["Comment"]
            assert fp.GetFieldText("LCSC Part #")==row["LCSC Part #"]
            assert str(fp.GetFPID().GetLibItemName())==row["Footprint"]
with (root/"cpl.csv").open(encoding="utf8") as f:
    for r in csv.DictReader(f):
        fp=fps[r["Designator"]]
        assert abs(fp.GetPosition().x/1e6-float(r["Mid X"]))<.000002
        assert abs(fp.GetPosition().y/1e6+float(r["Mid Y"]))<.000002
        assert fp.GetOrientationDegrees()%360==float(r["Rotation"])
# Rail geometry in this revision. DRC minimum alone cannot detect a narrow reroute.
widths=Counter((seg.GetNetname(),seg.GetWidth()) for seg in board.GetTracks()
               if not isinstance(seg,pcbnew.PCB_VIA))
for net,w,count in (("VIN",1,3),("VF",1,1),("VP",.7,4),("VIC",.85,12),("V33",.4,10),
                    ("P32",.85,1),("P32",.5,1)):
    assert widths["/"+net,round(w*1e6)]==count,(net,w,count)
for n in (7,8,10,12,14,16):
    assert widths[f"/P{n}",500000]==8,n
# Published Eagle JP1 in reverse and JP3 in forward pad order, display face up.
for ref,x,y,n in (("J2",6.35,5,16),("J3",16.51,25.32,12)):
    for j in range(n):
        v=fps[ref].FindPadByNumber(str(j+1)).GetPosition()
        assert abs(v.x-round((x+2.54*j)*1e6))<=2 and abs(v.y-round(y*1e6))<=2
print("UNI32: 32 contacts, 2 widths, ARM, rails, I2C, BOM and CPL matched.")
