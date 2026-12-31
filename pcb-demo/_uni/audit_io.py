"""Check saved copper pad assignments independently of generator and ERC."""
from pathlib import Path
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
                 "R2":"EN GND","R3":"V33 nFAULT","J5":"VIC "*8,"J6":"GND "*8,
                 "J7":"RGB GND V33 nFAULT","TP1":"VIC","TP2":"GND"}.items():
    for j,sig in enumerate(nets.split(),1):
        pin(ref,j,sig)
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
print("UNI32: 32 contacts, 2 widths, ARM, rails, I2C, BOM and CPL matched.")
