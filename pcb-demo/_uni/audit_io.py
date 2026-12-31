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
    pin("R"+str(200+n),1,f"HP{n}")
    cathode=pin(f"D{32+n}",1,f"HP{n}")
    anode=pin(f"D{32+n}",2,"VIC")
    assert cathode.y==anode.y and (cathode.x-anode.x)*(1 if n<=16 else -1)>0,n
    assert fps[f"D{32+n}"].GetFieldText("MPN")=="BAS70WS"
    assert fps[f"R{100+n}"].GetFieldText("MPN")=="0603WAF3300T5E"
    assert fps[f"R{200+n}"].GetFieldText("MPN")=="0603WAF2002T5E"
    assert fps[f"D{32+n}"].GetFieldText("LCSC Part #")=="C77312"
    pin("R"+str(200+n),2,f"H{n}")
    pin(f"J{11+bank}",off*2+1,f"H{n}")
    a=pin(f"J{11+bank}",off*2+2,sig)
    b=pin("J8" if n<=16 else "J10",n if n<=16 else 33-n,sig)
    assert abs(a.y-b.y)<=2 and abs(b.y-pcbnew.FromMM(80.95+min(n-1,32-n)*2.54))<=2
    if bank:
        assert pin("J9",33-n,sig).y==b.y
    pin("U"+str(3+bank),(11 if off<8 else 28)-off,f"S{n}")
assert fps["R4"].GetFieldText("MPN")=="0603WAF1001T5E"
for u in ("U3","U4"):
    assert fps[u].GetFieldText("MPN")=="PCA9535CPW,118"
    for i,net in {2:"GND",3:"GND",12:"GND",21:"V33" if u=="U4" else "GND",
                  22:"SCL",23:"SDA",24:"V33"}.items():
        pin(u,i,net)
# Requests and clamps are traced by pad number, independently of the BOM.
for n in range(1,33):
    u=f"U{8+(n-1)//8}"
    j=(n-1)%8
    pin(u,11-j,f"VR{n}")
    pin(u,13+j,f"GR{n}")
    for j,names in enumerate(("PG PS VIC","PG PS P","GG GND P","VG GND PG",
                              "VR GND GG","GR GND VG","PG PS","VG GND","GND GG",
                              "VG VR","GR GG","VR GND","GND GR")):
        ref=("Q" if j<6 else "C" if j in (7,8) else "R")+str(1000+20*n+j)
        for k,name in enumerate(names.split(),1):
            pin(ref,k,name if name in ("GND","VIC") else name+str(n))
    for k,name in enumerate([None,"GND",f"LED{n-1}","VLED"],1):
        if name:
            pin(f"D{n}",k,name)
    if n<32:
        pin(f"D{n}",1,f"LED{n}")
for i in range(4):
    for j,name in {2:"V33" if i>=2 else "GND",3:"D13",12:"GND",21:"V33" if i%2 else "GND",
                   22:"SCL",23:"SDA",24:"V33"}.items():
        pin(f"U{i+8}",j,name)
assert board.GetCopperLayerCount()==4
for ref,nets in {"J1":"CC1 VIN GND CC2 VIN GND GND","F1":"VIN VF","R40":"CC1 GND","R41":"CC2 GND",
                 "U2":"VP GND EN nFAULT ILIM VIC","R1":"ARM DRIVE","J4":"REQ EN",
                 "R2":"EN GND","R3":"V33 nFAULT","R4":"VIC GND","R63":"D13 GND",
                 "R91":"ILIM GND","R92":"ILIM LIMH","R93":"LIMH LIMS","J18":"LIMS GND",
                 "U5":"UV OV PG_OK PGTH VF VP - GND LIM5 -","R42":"LIM5 GND","R43":"VF UV",
                 "Q6":"PG_OK REQ DRIVE","R61":"VP PG_OK","R62":"PG_OK GND",
                 "R48":"VP PTOP","R49":"PTOP PGTH","R50":"PGTH GND","C17":"VLED GND",
                 "R44":"UV GND","R45":"VF OV","R46":"OV OD","R47":"OD GND",
                 "U6":"USB GND USB - USB VLED","U7":"GND LDIN GND DATA VLED",
                 "R58":"RGB LDIN","R59":"LDIN GND","R60":"DATA LED0",
                 "Q2":"AG0 VP AS0","Q3":"V33 GND AG0","Q4":"AG1 VIC AS1","Q5":"V33 GND AG1",
                 "R52":"AS0 A4","R53":"A4 GND","R55":"AS1 A5","R56":"A5 GND",
                 "J7":"RGB GND V33 nFAULT","TP1":"VIC","TP2":"GND",
                 "U12":"GND BEAT D13 GND ARM CT RT V33","R64":"BEAT GND","R65":"V33 RT",
                 "C18":"V33 GND","C19":"RT CT","C20":"VF GND",
                 "U13":"UV GND VIN_LO VIN_HI VF UV","R70":"VF VIN_LO","R71":"VIN_LO TAP0",
                 "R72":"TAP0 GND","R73":"VF VIN_HI","R74":"VIN_HI TAP1","R75":"TAP1 GND"}.items():
    for j,sig in enumerate(nets.split(),1):
        if sig!="-":
            pin(ref,j,sig)
for ref,i,k in [("J2",9,"A4"),("J2",10,"A5"),("J3",3,"USB"),("J3",4,"D13")]:
    pin(ref,i,k)
assert fps["R91"].GetFieldText("MPN")=="0603WAF2203T5E"
assert fps["R91"].GetFieldText("LCSC Part #")=="C22961"
assert [(k,p.GetNumber()) for k,f in fps.items() if k.startswith("J")
        for p in f.Pads() if p.GetNetname()=="/VIC"]==[]
for i,k in enumerate("nFAULT RGB BEAT SCL SDA".split(),8):
    pin("J3",i,k)
for i,k in enumerate(["V33","V33","GND"],2):
    pin("J2",i,k)
assert abs(pin("J2",2,"V33").y-pin("J3",12,"SDA").y)==20320000
assert pin("J3",12,"SDA").x==76450000
bom_refs,cpl_refs=Counter(),Counter()
with (root/"bom.csv").open(encoding="utf8") as f:
    for row in csv.DictReader(f):
        for ref in row["Designator"].split(","):
            bom_refs[ref]+=1
            fp=fps[ref]
            assert fp.GetFieldText("MPN")==row["Comment"]
            assert fp.GetFieldText("LCSC Part #")==row["LCSC Part #"]
            assert str(fp.GetFPID().GetLibItemName())==row["Footprint"]
with (root/"cpl.csv").open(encoding="utf8") as f:
    for r in csv.DictReader(f):
        cpl_refs[r["Designator"]]+=1
        fp=fps[r["Designator"]]
        assert abs(fp.GetPosition().x/1e6-float(r["Mid X"]))<.000002
        assert abs(fp.GetPosition().y/1e6+float(r["Mid Y"]))<.000002
        assert fp.GetOrientationDegrees()%360==float(r["Rotation"])
        assert r["Layer"]=="Top" and fp.GetLayer()==pcbnew.F_Cu,r["Designator"]
smd_refs=Counter(fp.GetReference() for fp in board.GetFootprints() if fp.GetAttributes() & pcbnew.FP_SMD)
assert bom_refs==cpl_refs==smd_refs and all(n==1 for n in smd_refs.values()),"PCB/BOM/CPL multiplicity"
for n in range(33,65):
    ref=f"D{n}"
    assert cpl_refs[ref]==1 and fps[ref].GetOrientationDegrees()%360==(180 if n<=48 else 0),ref
# Rail geometry in this revision. DRC minimum alone cannot detect a narrow reroute.
widths=Counter((seg.GetNetname(),seg.GetWidth()) for seg in board.GetTracks()
               if not isinstance(seg,pcbnew.PCB_VIA))
for net,w,count in (("VIN",.6,2),("VF",.75,2),("VP",.7,3),("VIC",1.1,11),
                    ("VIC",1.8,4),("VIC",.55,32),("V33",.4,14)):
    assert widths["/"+net,round(w*1e6)]==count,(net,w,count)
for n in range(1,33):
    assert widths[f"/P{n}",500000]>=6,n
    trunk=1000000 if n in (8,9,24,25) else 1100000
    assert widths[f"/P{n}",trunk] and widths[f"/P{n}",380000]==2,n
# Check capacitance against the discharge model, including the limiter bypass.
for signal,expected in {
    "VIC": {"C1","C2","C3","C8"},
    "VP": {"C7","C9","C11"},
    "VLED": {"C15","C16","C17"} | {f"C{i}" for i in range(101,133)}
}.items():
    caps={k for k,f in fps.items() if k.startswith("C") and
          any(p.GetNetname()=="/"+signal for p in f.Pads())}
    assert caps==expected,(signal,caps)
    for ref in caps:
        pin(ref,1,signal)
        pin(ref,2,"GND")
        expected_part="C15850" if ref in ("C1","C9","C17") else "C14663"
        assert fps[ref].GetFieldText("LCSC Part #")==expected_part
# PG_OK must never include the gate of a contact MOSFET, even contact 5.
for signal,ends in {"ARM":{"U12.5","R1.1"}, "BEAT":{"U12.2","R64.1","J3.10"},
                    "CT":{"U12.6","C19.2"}, "RT":{"U12.7","C19.1","R65.2"},
                    "UV":{"U5.1","U13.1","U13.6","R43.2","R44.1"},
                    "D13":{"J3.4","U12.3","R63.1","U8.3","U9.3","U10.3","U11.3"},
                    "PG_OK": {"U5.3","Q6.1","R61.2","R62.1"},
                    "DRIVE": {"Q6.3","R1.2"}, "REQ": {"Q6.2","J4.1"},
                    "PGTH": {"U5.4","R49.2","R50.1"}}.items():
    found={ref+"."+p.GetNumber() for ref,fp in fps.items() for p in fp.Pads()
           if p.GetNetname()=="/"+signal}
    assert found==ends,(signal,found)
# Worldsemi V1.4, p.2. KiCad local zero uses pin 1 at upper left.
for i in range(1,33):
    led=fps[f"D{i}"]
    sign=-1 if i<=16 else 1
    assert led.GetOrientationDegrees()%360==(180 if sign==-1 else 0)
    for k,(x,y) in enumerate([(-915,-550),(-915,550),(915,550),(915,-550)],1):
        pad=led.FindPadByNumber(str(k))
        pos=pad.GetPosition()-led.GetPosition()
        assert (pos.x,pos.y)==(sign*x*1000,sign*y*1000)
        assert (pad.GetSize().x,pad.GetSize().y)==(700000,700000)
# Published Eagle JP1 in reverse and JP3 in forward pad order, display face up.
for ref,x,y,n in (("J2",38.35,35,16),("J3",48.51,55.32,12)):
    for j in range(n):
        v=fps[ref].FindPadByNumber(str(j+1)).GetPosition()
        assert abs(v.x-round((x+2.54*j)*1e6))<=2 and abs(v.y-round(y*1e6))<=2
print("UNI32: 32 contacts, 2 widths, ARM, rails, I2C, BOM and CPL matched.")
