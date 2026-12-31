"""Generate the four UNI32 firmware data sets outside the working trees."""
import csv
import hashlib
import io
import json
from pathlib import Path
import struct
import sys
import zipfile

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from preflight_vectors import SPECS, vectors

BASE = Path(__file__).resolve().parents[2]
ROOTS = dict(zip(("74","4000","K1","MH"),("7400SeriesCollection","4000SeriesCollection",
                                          "K155SeriesCollection","TeslaMHSeriesCollection")))
A = BASE / ROOTS["74"]
BANK = A / "pcb-demo/_bank"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def csvrows(path):
    return list(csv.DictReader(read(path).splitlines()))


def write_csv(path, rows):
    with path.open("w",encoding="utf8",newline="") as f:
        csv.writer(f,lineterminator="\n").writerows(rows)


def bit(i):
    return 1 << (int(i)-1)


def gate_cases(groups, op):
    pins = sorted({p for *xs,_ in groups for p in xs})
    for step in range(1 << len(pins)):
        inputs = {p:(step>>i)&1 for i,p in enumerate(pins)}
        hi = sum(bit(p) for p in pins if inputs[p])
        for *xs,y in groups:
            levels = [inputs[p] for p in xs]
            state = {"AND":all(levels),"NAND":not all(levels),"NOR":not any(levels),
                     "OR":any(levels),"XOR":sum(levels)%2,"XNOR":1-sum(levels)%2,"NOT":not levels[0]}[op]
            hi |= int(state)*bit(y)
        yield sum(map(bit,pins)),sum(bit(g[-1]) for g in groups),hi


def frames(name):
    for row in vectors(name):
        def signals(key,value):
            return {int(p):int(x) for p,x in zip(row[key].split(),row[value],strict=True) if x in "01"}
        d,s = signals("input_pins","drive"),signals("output_pins","expect")
        for p in d:
            s.pop(p,None)
        yield sum(map(bit,d)),sum(map(bit,s)),sum(bit(i) for i,x in (d|s).items() if x)


EXPANDED=("139","148","151","153","157","164","165")


def selected_cases(num):
    # DIP numbers, one-based. Assert the input/output partition against the
    # independently maintained pinspec when emitting the deck.
    def frame(levels,outputs):
        assert not (levels.keys()&outputs.keys())
        return sum(map(bit,levels)),sum(map(bit,outputs)),sum(bit(p) for p,x in (levels|outputs).items() if x)
    def bits(pins,value):
        return {p:(value>>i)&1 for i,p in enumerate(pins)}
    if num=="164":
        q=0
        out=[3,4,5,6,10,11,12,13]
        yield frame({1:1,2:1,8:0,9:0},bits(out,q))
        for data in (0x81,0x55,0xff,0x00):
            for i in range(8):
                a,b=(data>>i)&1,int(data!=0xff or i%2==0)
                for clk in (0,1,0):
                    if clk: q=((q<<1)|(a&b))&255
                    yield frame({1:a,2:b,8:clk,9:1},bits(out,q))
        return
    if num=="165":
        for d in (0x01,0x80,0x55,0xaa,0,255):
            q,prev=d,1
            # Change inhibit only with clock already high; load overrides shift.
            for load,clk,ce,ds in [(0,1,1,0),(1,1,1,0),(1,0,1,0),(1,1,1,0),(1,1,0,0)]+[
                    (1,c,0,i%2) for i in range(9) for c in (0,1)]:
                if load and clk and not ce and not prev:
                    q=((q<<1)|ds)&255
                prev=clk
                yield frame(bits([11,12,13,14,3,4,5,6],d)|{1:load,2:clk,15:ce,10:ds},
                            {7:1-(q>>7),9:q>>7})
        return
    inputs={"139":[1,2,3,15,14,13],"148":[10,11,12,13,1,2,3,4,5],
            "151":[4,3,2,1,15,14,13,12,11,10,9,7],
            "153":[6,5,4,3,10,11,12,13,14,2,1,15],
            "157":[2,5,11,14,3,6,10,13,1,15]}[num]
    for v in range(1<<len(inputs)):
        x=bits(inputs,v)
        if num=="139":
            y={}
            for i,outs in enumerate(([4,5,6,7],[12,11,10,9])):
                c=(v>>(i*3))&7
                y.update({p:int(c&1 or k!=c>>1) for k,p in enumerate(outs)})
        elif num=="148":
            active=(~v&255) if not x[5] else 0
            code=active.bit_length()-1 if active else 0
            y=bits([9,7,6],7^code)|{14:int(not active),15:int(x[5] or active!=0)}
        elif num=="151":
            selected=0 if x[7] else v>>((v>>8)&7)&1
            y={5:selected,6:1-selected}
        elif num=="153":
            idx=(v>>8)&3
            y={7:0 if x[1] else v>>idx&1,9:0 if x[15] else v>>(4+idx)&1}
        else:
            y=bits([4,7,9,12],0 if x[15] else v>>(4*x[1]))
        yield frame(x,y)


def first_release(add):
    # TI CD4001B, CD4011B, CD4071B, CD4073B and CD4069UB p.1,
    # CD4070B/CD4077B p.2. All groups are listed in DIP pin order.
    quad=[[1,2,3],[5,6,4],[8,9,10],[12,13,11]]
    triple=[[1,2,8,9],[3,4,5,6],[11,12,13,10]]
    dual=[[2,3,4,5,1],[9,10,11,12,13]]
    for groups,numbers in (
        (quad,{"4001":"NOR","4011":"NAND","4070":"XOR","4071":"OR","4077":"XNOR","4081":"AND"}),
        (triple,{"4023":"NAND","4025":"NOR","4073":"AND","4075":"OR"}),
        (dual,{"4002":"NOR","4012":"NAND","4072":"OR","4082":"AND"}),
        ([[1,2],[3,4],[5,6],[9,8],[11,10],[13,12]],{"4069":"NOT"}),
    ):
        for name,op in numbers.items():
            add(name,name,14,bit(14),bit(7),gate_cases(groups,op))

    for num in ("42","85","125","126","138","238","240","241","244","280","283","540","541","688"):
        name="74x"+num
        spec=json.loads(read(A/"pcb-demo/_carrier/pinspec"/(name+".json")))
        def pins(*roles):
            return sorted(int(i) for i,r in spec["pins"].items() if r["dir"] in roles)
        n=len(spec["pins"])
        assert pins("power")==[n] and pins("ground")==[n//2]
        ins=pins("input")
        outs=pins("output","tri_state")
        kind="TRI" if pins("tri_state") else "REF"
        if num=="688":
            # Same active-low truth table and physical order as compare521.
            assert ins==[1,*range(2,10),*range(11,19)] and outs==[19]
            add(name,name,n,bit(n),bit(n//2),[],"EQ")
            continue
        if num=="85":
            kind="PART"  # A=B cascade input asserted, standalone comparison
        def rows():
            for x in range(1<<len(ins)):
                a={p:(x>>i)&1 for i,p in enumerate(ins)}
                def word(*ps):
                    return sum(a[p]<<i for i,p in enumerate(ps))
                if num=="42":
                    val=word(15,14,13,12)
                    y={p:i!=val for i,p in enumerate(outs)}
                elif num=="85":
                    if word(2,3,4)!=2:
                        continue
                    left,right=word(10,12,13,15),word(9,11,14,1)
                    y={5:left>right,6:left==right,7:left<right}
                elif num in ("138","238"):
                    val=word(1,2,3) if word(4,5,6)==4 else -1
                    y={p:(i==val)^(num=="138") for i,p in enumerate(reversed(outs))}
                elif num=="280":
                    odd=sum(a.values())%2
                    y={5:1-odd,6:odd}
                elif num=="283":
                    total=word(5,3,14,12)+word(6,2,15,11)+a[7]
                    y={p:(total>>j)&1 for j,p in enumerate((4,1,13,10,9))}
                elif num in ("125","126"):
                    y={o:a[i] for en,i,o in [(1,2,3),(4,5,6),(10,9,8),(13,12,11)]
                       if a[en]==(num=="126")}
                elif num in ("540","541"):
                    y={} if a[1] or a[19] else {20-i:a[i]^(num=="540") for i in range(2,10)}
                else:
                    y={}
                    for en,group,level in ((1,[2,4,6,8],0),(19,[11,13,15,17],int(num=="241"))):
                        if a[en]==level:
                            y.update({20-i:a[i]^(num=="240") for i in group})
                assert set(y)<=set(outs) and (kind=="TRI" or sorted(y)==outs)
                yield (sum(map(bit,a)),sum(map(bit,y)),sum(bit(p) for p,v in (a|y).items() if v))
        add(name,name,n,bit(n),bit(n//2),rows(),kind)


def references(folder):
    deck=bytearray()
    meta=[("name","logic","pins","v","g","start","stored","steps","kind")]
    def add(name,logic,n,v,g,rows,kind="REF"):
        start=len(deck)//12
        for drive,sense,high in rows:
            if (drive&sense or (v|g)&(drive|sense) or high&~(drive|sense)):
                raise ValueError(name)
            deck.extend(struct.pack("<III",drive,sense,high))
        size=len(deck)//12-start
        meta.append((name,logic,n,f"{v:x}",f"{g:x}",start,size,131072 if kind=="EQ" else size,kind))

    gates={"00":"NAND","02":"NOR","04":"NOT","08":"AND","10":"NAND","11":"AND",
           "14":"NOT","20":"NAND","21":"AND","27":"NOR","30":"NAND","32":"OR",
           "86":"XOR","132":"NAND","1000":"NAND","1002":"NOR","1032":"OR"}
    source=csvrows(BANK/"pins.csv")
    for num,op in gates.items():
        name="74x"+num
        pin={r["name"]:int(r["pin"]) for r in source if r["design"]==name}
        groups=[]
        for y in pin:
            if y.endswith("Y"):
                xs=[pin[y[:-1]+c] for c in "ABCDEFGH" if y[:-1]+c in pin]
                groups.append(xs+[pin[y]])
        assert groups and pin["VCC"]==14 and pin["GND"]==7
        add(name,name,14,bit(14),bit(7),gate_cases(groups,op))
    for num in EXPANDED:
        name="74x"+num
        pinout=[r for r in source if r["design"]==name]
        n=len(pinout)
        rows=list(selected_cases(num))
        masks=tuple(sum(bit(p["pin"]) for p in pinout if p["direction"]==k) for k in ("input","output"))
        assert all(r[:2]==masks for r in rows), (name,masks,rows[0])
        add(name,name,n,bit(n),bit(n//2),rows,"SEQ" if num in ("164","165") else "REF")
    tc=json.loads(read(BASE/ROOTS["4000"]/"pcb-demo/_carrier/pinspec/4030.json"))
    p={v["name"]:int(i) for i,v in tc["pins"].items()}
    add("TC4030BP","4030",14,bit(p["VDD"]),bit(p["VSS"]),
        gate_cases([[p[c+str(i)] for c in "ABX"] for i in range(1,5)],"XOR"))
    links=csvrows(BANK/"groups.csv")
    for name,spec in SPECS.items():
        logic,=[r["logic"] for r in links if name in r["tile_or_bench"].split(" / ")]
        pins=spec["pins"]
        v,g=[sum(bit(i) for i,r in pins.items() if r["name"] in names)
             for names in (("VCC","OSCVCC"),("GND","OSCGND"))]
        # No representation of analogue pulses, impedance or timing as a binary verdict.
        kind={"SN74ALS521N":"EQ","SN74S124N":"RC","SN74LS221N":"RC","SN74141N":"LOAD",
              "SN74LS299N":"BUS","SN74HC245N":"BUS","SN74ALS218":"BUS","CD74HC670E":"BUS",
              "TC74HC173AP":"BUS","74F582":"PART"}.get(name,"REF")
        add(name,logic,len(pins),v,g,[] if kind=="EQ" else frames(name),kind)
    first_release(add)
    assert len(deck)==12*sum(row[6] for row in meta[1:])
    (folder/"frames.bin").write_bytes(deck)
    write_csv(folder/"models.csv",meta)
    return meta[1:]


def fonts(src,ttf):
    denki=A/"third_party/fonts/x8y12pxDenkiChip"
    raw=(denki/"fonts/ttf/x8y12pxDenkiChip.ttf").read_bytes()
    little=zipfile.ZipFile(ttf).read("k8x12.ttf")
    table=['// Native 1 bpp. See firmware/FONTS.md and OFL.txt.','#pragma once']
    for key,face,letters in [("uiFont",raw,range(32,127)),
                             ("idFont",little,[*range(32,127),*range(0x410,0x450),0x401,0x451])]:
        font=ImageFont.truetype(io.BytesIO(face),12)
        cmap=TTFont(io.BytesIO(face)).getBestCmap()
        table.append(f'const uint8_t {key}[][12] = {{')
        for code in letters:
            point=code+0xfee0 if key=="idFont" and 32<code<127 and code+0xfee0 in cmap else code
            assert point in cmap,(key,point)
            img=Image.new("1",(8,12))
            ImageDraw.Draw(img).text((0,0),chr(point),fill=1,font=font)
            assert point==32 or img.getbbox(),(key,point)
            table.append("  {"+",".join(map(str,img.tobytes()))+"},")
        table.append("};")
    (src/"font.h").write_text("\n".join(table)+"\n",encoding="utf8",newline="\n")
    (src.parent/"OFL.txt").write_text(read(denki/"OFL.txt").rstrip()+"\n",encoding="utf8",newline="\n")
    print("font sources",*[hashlib.sha256(x).hexdigest() for x in (raw,little)])


def generate(out,ttf):
    master={k:json.loads(read(next((BASE/r/"overview").glob("*_series_ic_overview.json"))))
            for k,r in ROOTS.items()}
    numbers={r["PartNumber"] for r in master["74"]}
    for edition,repo in ROOTS.items():
        folder=out/repo
        src=folder/"src"
        src.mkdir(parents=True)
        models=references(folder)
        fonts(src,ttf)
        ids={r[1]:i+1 for i,r in enumerate(models)}
        exact={r[0]:i+1 for i,r in enumerate(models)}
        records=[]
        def put(name,k,logic,model,dip="unknown"):
            records.append((name,k,logic,model,dip,"HOLD"))
        for name,logic,*_ in models:
            if name!=logic:
                put(name,"REF",logic,exact[name])
        for num in ("02","86",*EXPANDED):
            put("SN74HC"+num+"N","REF","74x"+num,ids["74x"+num])
        put("SN74LS00N","REF","74x00",ids["74x00"])
        for k,rows in master.items():
            if edition!=k and edition!="74":
                continue
            for part in rows:
                name=part["PartNumber"]
                match=numbers.intersection(part.get("CompatiblePartNumbers",[]))
                if k!=edition and not match:
                    continue
                assert len(match)<=1
                logic=next(iter(match),name if k in ("74","4000") else "")
                # Keep the native CD4xxx reference when a 74x4xxx alias has no deck.
                if k=="4000" and name in ids:
                    logic=name
                put(name,k,logic,ids.get(logic,0),str(part.get("isDIP","unknown")))
        assert len(set(r[0] for r in records))==len(records)
        assert all(len(r[0])<=15 and all(32<=ord(c)<127 or 'А'<=c<='я' or c in "Ёё" for c in r[0]) for r in records)
        write_csv(folder/"catalog.csv",[("name","source","logic","model","dip","release"),*records])
        (folder/"edition.txt").write_text(edition+"\n",encoding="utf8")
        h=['#pragma once',f'const char edition[]="{edition}";',"const Model models[] = {",
           '  { "NO PROFILE", "HOLD", 0,0,0,0,0 },']
        for n,_,pins,v,g,start,_,count,kind in models:
            h.append(f'  {{ "{n}", "{kind}", {pins}, 0x{v}, 0x{g}, {start}, {count} }},')
        h+=["};","const Item items[] = {"]
        for name,k,link,model,dip,_ in records:
            h.append(f'  {{"{name}","{k}","{link}",{model},{int(dip=="False")}}},')
        h+=["};"]
        (src/"catalog.h").write_text("\n".join(h)+"\n",encoding="utf8",newline="\n")
        print(edition,len(records),sum(bool(r[3]) for r in records),sum(x[-2] for x in models))


if __name__=="__main__":
    generate(Path(sys.argv[1]),Path(sys.argv[2]))
