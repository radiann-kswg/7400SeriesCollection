"""Run from the containing folder with ordinary Python, no board required."""
from pathlib import Path
import csv
import hashlib
import json
import re
import struct
import unittest

HERE = Path(__file__).resolve().parent
FW = HERE / "firmware"


def read(name):
    return (HERE/name).read_text(encoding="utf-8-sig")


def rows(path):
    return list(csv.DictReader(read(path).splitlines()))


class TestUNI32(unittest.TestCase):
    def test_io(self):
        bom = rows("UNI32/bom.csv")
        refs = {k:r["Comment"] for r in bom for k in r["Designator"].split(",")}
        cpl = rows("UNI32/cpl.csv")
        self.assertEqual(set(refs), {r["Designator"] for r in cpl})
        self.assertEqual(len(refs),len(cpl))
        self.assertEqual(len(cpl),660)
        for i in range(1,33):
            self.assertEqual(refs[f"R{100+i}"], "0603WAF3300T5E")
            self.assertEqual(refs[f"R{200+i}"], "0603WAF2002T5E")
        self.assertEqual(len(rows("UNI32/hand.csv")),10)
        self.assertEqual(refs["R91"],"0603WAF2203T5E")
        self.assertEqual(refs["U3"],refs["U4"])
        self.assertEqual(refs["U3"],"PCA9535CPW,118")
        for r in cpl:
            self.assertEqual(r["Layer"],"Top")

    def test_switches(self):
        refs={k:r["Comment"] for r in rows("UNI32/bom.csv") for k in r["Designator"].split(",")}
        for i in range(8,12):
            self.assertEqual(refs[f"U{i}"], "TCA9539PWR")
        for n in range(1,33):
            base=1000+20*n
            self.assertEqual([refs[f"Q{base+j}"] for j in range(6)],
                             ["AO3401A"]*2+["AO3400A"]*4)
            self.assertEqual(refs[f"D{n}"], "WS2812B-2020-V6")
        self.assertEqual(refs["U5"],"TPS259474LRPWR")
        self.assertEqual(refs["J1"],"USB4125-GF-A")
        self.assertFalse({"J5","J6","J13","J14","J15","J16","J17"} &
                         {r["Designator"] for r in rows("UNI32/hand.csv")})

    def test_interlock(self):
        bom = rows("UNI32/bom.csv")
        parts = {k:r["LCSC Part #"] for r in bom for k in r["Designator"].split(",")}
        self.assertEqual(len(parts),sum(len(r["Designator"].split(",")) for r in bom))
        self.assertEqual(int(rows("assembly.csv")[0]["Qty per unit"]),len(parts))
        self.assertEqual([parts["D"+str(i)] for i in range(1,33)],["C52917434"]*32)
        self.assertEqual([parts[f"D{i}"] for i in range(33,65)],["C77312"]*32)
        for ref,code in {"U5":"C2864845","Q6":"C20917","R48":"C4184","R49":"C667034",
                         "R50":"C667034","R61":"C25804","R62":"C4216","R4":"C21190",
                         "U12":"C352969","U13":"C33002","U3":"C2652292","U4":"C2652292",
                         "R64":"C25804","R65":"C22961","R70":"C705720","R71":"C667034",
                         "R72":"C21190","R73":"C861109","R74":"C667034","R75":"C23182",
                         "C18":"C14663","C19":"C14663","C20":"C14663",
                         "R52":"C667034","R53":"C667034","R55":"C667034","R56":"C667034",
                         "R45":"C326727","R46":"C667034","R47":"C22808","C1":"C15850",
                         "C17":"C15850","R42":"C22995","U2":"C111738","U6":"C111738"}.items():
            self.assertEqual(parts[ref],code,ref)

    def test_uv_alternative(self):
        import rail_drop
        def bounds(r72):
            return {(k,e):(lo,hi) for k,e,lo,hi in rail_drop.limits(r72=r72)}
        board, candidate = bounds(1000), bounds(2700)
        for k in board:
            if k[0] != "UV":
                self.assertEqual(board[k], candidate[k])
        # With 370 mA extra input current, 4.95 V at rest need not prevent UV.
        loaded = 4.95 - .370*.5
        self.assertGreater(4.95, board["PGTH","rise"][1])
        self.assertLess(loaded, board["UV","fall"][1])
        self.assertGreater(5.1 - .370*.5, board["UV","fall"][1])
        self.assertLess(candidate["UV","fall"][1], board["PGTH","fall"][0])
        self.assertLess(candidate["UV","rise"][1], board["PGTH","rise"][0])

    def test_rail_budget(self):
        import rail_drop
        edges={(k,e):(lo,hi) for k,e,lo,hi in rail_drop.limits()}
        self.assertLess(edges["PGTH","rise"][1],5)
        self.assertGreater(edges["OVLO","rise"][0],5.1)
        self.assertLess(edges["UV","rise"][1],5)
        self.assertGreater(edges["OV","rise"][0],5.5)
        self.assertGreater(edges["OVLO","rise"][0],5.5)
        self.assertLess(edges["OV","rise"][1],5.7)
        self.assertGreater(edges["OV","fall"][0],5.25)
        self.assertLess(edges["OVLO","fall"][0],5.1)  # may need source removal
        self.assertLess(rail_drop.pullup(4.75,60),.7*4.75)
        self.assertGreater(rail_drop.pullup(4.75,1),.7*4.75)
        self.assertLess(rail_drop.drop(32,12,370)[0],157)
        for mil in (300,600):
            self.assertGreater(rail_drop.estimate_181(250,15.2,mil=mil),
                               rail_drop.estimate_181(250,18,mil=mil))
            # Even heavy copper cannot clear the 250 mV budget at this test point.
            self.assertGreater(rail_drop.estimate_181(370,35,mil=mil),250)

    def test_catalog(self):
        items = rows("firmware/catalog.csv")
        self.assertTrue(all(r["release"]=="HOLD" for r in items))
        own = read("firmware/edition.txt").strip()
        master, = (HERE.parents[1]/"overview").glob("*_series_ic_overview.json")
        expected = {r["PartNumber"] for r in json.loads(master.read_text(encoding="utf-8-sig"))}
        self.assertEqual(expected,{r["name"] for r in items if r["source"]==own})
        self.assertEqual(len(items),len({r["name"] for r in items}))
        self.assertEqual(len(items),read("firmware/src/catalog.h").count('{"'))
        for row in items:
            self.assertIn('"'+row["name"]+'"',self.catalog)
        if own=="74":
            self.assertIn("К155ЛА3",self.catalog)
            self.assertIn("MH7400",self.catalog)

    @classmethod
    def setUpClass(cls):
        cls.catalog=read("firmware/src/catalog.h")

    def test_first_release(self):
        import first_release
        self.assertEqual(read("first_release.csv"), first_release.render())
        selected=rows("first_release.csv")
        self.assertNotIn("Maniac(SR+)",first_release.TIERS)
        self.assertIn("Abolition(R+)",first_release.TIERS)
        self.assertIn("SuperRare",first_release.TIERS)
        self.assertTrue(selected and all(r["release"]=="HOLD" for r in selected))
        self.assertTrue(all(r["next_check"]=="NON_DIP" for r in selected if r["dip"]=="NO"))
        self.assertEqual(len(selected),{"74":456,"4000":136,"K1":405,"MH":147}[read("firmware/edition.txt").strip()])
        pins = first_release.pin_table()
        if len(pins.splitlines())==1:
            self.assertFalse((HERE/"first_pins.csv").exists())
            return
        self.assertEqual(pins,read("first_pins.csv"))
        tables={}
        for r in rows("first_pins.csv"):
            self.assertTrue(all(r.values()))
            bank=tables.setdefault(r["part"],{})
            self.assertNotIn(int(r["pin"]),bank)
            bank[int(r["pin"])]=r["role"]
        deck=(FW/"frames.bin").read_bytes()
        for m in rows("firmware/models.csv"):
            table=tables.get(m["logic"])
            if not table:
                continue
            self.assertEqual(len(table),int(m["pins"]))
            def mask(*kinds):
                return sum(1<<(p-1) for p,kind in table.items() if kind in kinds)
            self.assertEqual(int(m["v"],16),mask("power"))
            self.assertEqual(int(m["g"],16),mask("ground"))
            drive_allowed=mask("input","bidirectional")
            sense_allowed=mask("output","tri_state","open_collector","bidirectional")
            for i in range(int(m["stored"])):
                drive,sense,_=struct.unpack_from("<III",deck,12*(int(m["start"])+i))
                self.assertFalse(drive&~drive_allowed or sense&~sense_allowed,(m["logic"],i))
            if m["kind"]=="EQ":
                self.assertEqual((drive_allowed,sense_allowed),(0x3fdff,0x40000))

    def test_reviewed_bus_transitions(self):
        # Validate consecutive reference rows only. No hardware writes or timing claims.
        if read("firmware/edition.txt").strip() != "74":
            self.skipTest("requires the 74-series pin sources")
        deck=(FW/"frames.bin").read_bytes()
        models={m["logic"]:m for m in rows("firmware/models.csv")}
        def frames(part, count):
            m=models[part]
            self.assertEqual(int(m["stored"]),count)
            return [struct.unpack_from("<III",deck,12*(int(m["start"])+i)) for i in range(count)]
        def pins(*numbers):
            return sum(1<<(n-1) for n in numbers)

        for part, count, oc in [("74x05",64,pins(2,4,6,8,10,12)),
                                ("74x760",1024,pins(3,5,7,9,12,14,16,18))]:
            for drive,sense,_ in frames(part,count):
                self.assertEqual((drive&oc,sense),(0,oc))
        for drive,sense,_ in frames("74x221",22):
            self.assertFalse((drive|sense)&pins(6,7,14,15))
        for drive,sense,high in frames("74x670",384):
            self.assertEqual(drive&pins(11,12),pins(11,12))
            self.assertEqual(sense,0 if high&pins(11) else pins(6,7,9,10))
            self.assertTrue(high&pins(11,12))  # never read and write together

        a,b,oe,direction=pins(*range(2,10)),pins(*range(11,19)),pins(19),pins(1)
        transfers=frames("74x245",1538)
        self.assertEqual(sum(not h&oe for _,_,h in transfers),512)
        self.assertEqual(sum(bool((u[2]^v[2])&direction) for u,v in zip(transfers,transfers[1:])),1)
        for i,(drive,_,high) in enumerate(transfers):
            src=a if high&direction else b
            self.assertEqual(drive&(oe|direction),oe|direction)
            self.assertIn(drive&(a|b),(0,src))
            if i and (high^transfers[i-1][2])&direction:
                self.assertTrue(high&oe and transfers[i-1][2]&oe)
                self.assertFalse(transfers[i-1][0]&(a|b))
            if not high&oe:
                self.assertTrue(0<i<len(transfers)-1 and drive&src==src)
                for mask,_,value in (transfers[i-1],transfers[i+1]):
                    self.assertTrue(value&oe and mask==drive)
                    self.assertFalse((value^high)&(src|direction))

        data,gates,mode=pins(4,5,6,7,13,14,15,16),pins(2,3),pins(1,19)
        shifts=frames("74x299",364)
        self.assertEqual(sum(bool(mask&data) for mask,_,_ in shifts),18)
        for i,(drive,_,high) in enumerate(shifts):
            self.assertEqual(drive&(gates|mode),gates|mode)
            if drive&data:
                self.assertEqual(drive&data,data)
                self.assertTrue(0<i<len(shifts)-1)
                for _,_,control in shifts[i-1:i+2]:
                    self.assertEqual(control&(gates|mode),gates|mode)

    def test_new_combinational_models(self):
        deck=(FW/"frames.bin").read_bytes()
        profiles={m["name"]:m for m in rows("firmware/models.csv")}
        def trials(name,count):
            m=profiles[name]
            self.assertEqual(int(m["stored"]),count)
            seen=set()
            for i in range(count):
                drive,sense,h=struct.unpack_from("<III",deck,12*(int(m["start"])+i))
                self.assertNotIn(h&drive,seen)
                seen.add(h&drive)
                yield ({j for j in range(1,21) if h&drive&(1<<(j-1))},
                       {j:bool(h&(1<<(j-1))) for j in range(1,21) if sense&(1<<(j-1))})
        for names,groups,patterns in [
            ("4001 4011 4070 4071 4077 4081",{3:{1,2},4:{5,6},10:{8,9},11:{12,13}},
             ["100","110","010","011","101","001"]),
            ("4002 4012 4072 4082",{1:{2,3,4,5},13:{9,10,11,12}},
             ["10000","11110","01111","00001"]),
            ("4023 4025 4073 4075",{6:{3,4,5},9:{1,2,8},10:{11,12,13}},
             ["1110","1000","0001","0111"]),
            ("4069",{2:{1},4:{3},6:{5},8:{9},10:{11},12:{13}},["10"])]:
            for n,pattern in zip(names.split(),patterns):
                for ones,outputs in trials(n,1<<sum(map(len,groups.values()))):
                    self.assertEqual(outputs,{o:pattern[len(ones&g)]=="1" for o,g in groups.items()})
        def value(ones,*lsb):
            return sum(1<<i for i,p in enumerate(lsb) if p in ones)
        for n in ("138","238"):
            for ones,out in trials("74x"+n,64):
                y=[15,14,13,12,11,10,9,7][value(ones,1,2,3)]
                self.assertEqual(len(out),8)
                self.assertEqual([p for p in out if out[p]==(n=="238")],
                                 [y] if ones&{4,5,6}=={6} else [])
        for ones,out in trials("74x42",16):
            code=value(ones,15,14,13,12)
            self.assertEqual([p for p in out if not out[p]],[1,2,3,4,5,6,7,9,10,11][code:code+1])
        for ones,out in trials("74x85",256):
            self.assertEqual(ones&{2,3,4},{3})
            delta=value(ones,10,12,13,15)-value(ones,9,11,14,1)
            self.assertEqual(out,{5:delta>0,6:delta==0,7:delta<0})
        for ones,out in trials("74x280",512):
            self.assertNotIn(3,ones)
            self.assertEqual(out,{5:len(ones)%2==0,6:len(ones)%2==1})
        for ones,out in trials("74x283",512):
            self.assertEqual(value({p for p in out if out[p]},4,1,13,10,9),
                             value(ones,5,3,14,12)+value(ones,6,2,15,11)+(7 in ones))
        for n in ("125","126","240","241","244","540","541"):
            small=n in ("125","126")
            for ones,out in trials("74x"+n,256 if small else 1024):
                if small:
                    groups=[([e],[a],[y]) for e,a,y in [(1,2,3),(4,5,6),(10,9,8),(13,12,11)]]
                elif n[0]=="5":
                    groups=[([1,19],range(2,10),range(18,10,-1))]
                else:
                    groups=[([1],[2,4,6,8],[18,16,14,12]),([19],[11,13,15,17],[9,7,5,3])]
                wanted={}
                for en,inputs,outputs in groups:
                    positive=n=="126" or (n=="241" and en==[19])
                    if all((e in ones)==positive for e in en):
                        for a,y in zip(inputs,outputs):
                            wanted[y]=(a in ones) != (n in ("240","540"))
                self.assertEqual(out,wanted)
        self.assertEqual(profiles["74x688"]["kind"],"EQ")
        self.assertEqual(profiles["74x688"]["steps"],"131072")

    def test_frames(self):
        deck=(FW/"frames.bin").read_bytes()
        off=0
        for meta in rows("firmware/models.csv"):
            n=int(meta["pins"])
            self.assertTrue(0<n<=32 and n%2==0)
            rails=int(meta["v"],16)|int(meta["g"],16)
            self.assertFalse(int(meta["v"],16)&int(meta["g"],16))
            self.assertEqual(off,12*int(meta["start"]))
            for i in range(int(meta["stored"])):
                drive,sense,high=struct.unpack_from("<III",deck,off)
                off+=12
                self.assertFalse((drive|sense|high)>>n)
                self.assertFalse(drive&sense or rails&(drive|sense) or high&~(drive|sense))
                if meta["name"]=="74x00":
                    for a,b,c in [(1,2,3),(4,5,6),(9,10,8),(12,13,11)]:
                        self.assertEqual(bool(high&(1<<(c-1))),not (high&(1<<(a-1)) and high&(1<<(b-1))))
        self.assertEqual(off,len(deck))
        self.assertGreater(off,0)

    def test_previous_vectors(self):
        frames=(FW/"frames.bin").read_bytes()
        profiles={r["name"]:r for r in rows("firmware/models.csv")}
        def value(n,i):
            return struct.unpack_from("<III",frames,12*(int(profiles["74x"+n]["start"])+i))[2]
        def bits(v,*ps):
            return sum(((v>>(p-1))&1)<<k for k,p in enumerate(ps))
        for i in range(256):
            v=value("02",i)
            for y,a,b in ((1,2,3),(4,5,6),(10,8,9),(13,11,12)):
                self.assertEqual(bits(v,y),int(bits(v,a,b)==0))
        for i in range(64):
            v=value("139",i)
            for e,a,b,outs in [(1,2,3,[4,5,6,7]),(15,14,13,[12,11,10,9])]:
                expected=15 if bits(v,e) else 15-(1<<bits(v,a,b))
                self.assertEqual(bits(v,*outs),expected)
        for i in range(512):
            v=value("148",i)
            active=[j for j,p in enumerate([10,11,12,13,1,2,3,4]) if not bits(v,p)]
            if bits(v,5):
                self.assertEqual(bits(v,9,7,6,14,15),31)
            elif active:
                self.assertEqual(bits(v,9,7,6,14,15),16+7-max(active))
            else:
                self.assertEqual(bits(v,9,7,6,14,15),15)
        for i in range(1024):
            v=value("157",i)
            for a,b,y in [(2,3,4),(5,6,7),(11,10,9),(14,13,12)]:
                self.assertEqual(bits(v,y),0 if bits(v,15) else bits(v,b if bits(v,1) else a))
        for i in range(4096):
            v=value("151",i)
            y=0 if bits(v,7) else bits(v,[4,3,2,1,15,14,13,12][bits(v,11,10,9)])
            self.assertEqual(bits(v,5,6),1 if y else 2)
            v=value("153",i)
            for e,ps,y in [(1,[6,5,4,3],7),(15,[10,11,12,13],9)]:
                self.assertEqual(bits(v,y),0 if bits(v,e) else bits(v,ps[bits(v,14,2)]))
        for n in ("164","165"):
            q=prev=0
            for i in range(int(profiles["74x"+n]["stored"])):
                v=value(n,i)
                if n=="164":
                    clk=bits(v,8)
                    if not bits(v,9): q=0
                    elif clk and not prev: q=(2*q+int(bits(v,1,2)==3))%256
                    self.assertEqual(q,bits(v,3,4,5,6,10,11,12,13))
                else:
                    clk=bool(bits(v,2,15))
                    if not bits(v,1): q=bits(v,11,12,13,14,3,4,5,6)
                    elif clk and not prev: q=(2*q+bits(v,10))%256
                    self.assertEqual(bits(v,7,9),2 if q>=128 else 1)
                prev=clk

    def test_legacy_corner_selection(self):
        # Socket pin index is zero based here. Only reference geometry is checked.
        rejected=set()
        for m in rows("firmware/models.csv"):
            n=int(m["pins"])
            v,g=int(m["v"],16),int(m["g"],16)
            fits=n//2 in (7,8,10,12,14,16) and v==1<<(n-1) and g==1<<(n//2-1)
            if not fits:
                rejected.add(m["name"])
        self.assertEqual(rejected,{"SN74S124N","SN74141N","SN74LS93N"})

    def test_panel(self):
        src=read("firmware/src/main.cpp")
        self.assertIn("panelPins[]={A0,A1,A2,A3,RX,TX,10,11,12}",src)
        self.assertNotIn("UNI32_REVIEW_BUILD",src)
        self.assertEqual(re.findall(r"digitalWrite\(13,([^)]+)\)",src),["LOW","LOW"])
        self.assertNotIn("Wire.",src)
        self.assertIn("rails::preview",src)
        self.assertNotIn("rails::route",src)
        self.assertIn("inline bool released(const Item &,Plan) { return false; }",
                      read("firmware/src/rails.h"))
        self.assertEqual(re.findall(r"digitalWrite\(beatPin,([^)]+)\)",src),["LOW"])
        self.assertEqual(src.count("beatPin"),3)
        self.assertNotIn("rails::renew",src)
        self.assertIn("if(!s.accept(false)) digitalWrite(13,LOW)",src)
        self.assertIn("0,false,true,digitalRead(faultPin)==HIGH",src)
        self.assertNotRegex(src,r"(?:digitalWrite|analogWrite|ledcAttachPin)\(\s*5\s*,")
        for m in rows("firmware/models.csv"):
            if m["kind"]!="REF":
                continue
            blob=(FW/"frames.bin").read_bytes()
            start=int(m["start"])
            count=int(m["stored"])
            mask=struct.unpack_from("<I",blob,start*12)[0]
            if 1<<mask.bit_count()!=count:
                continue
            values=set()
            for i in range(start,start+count):
                d,_,h=struct.unpack_from("<III",blob,i*12)
                self.assertEqual(d,mask)
                values.add(h&d)
            self.assertEqual(len(values),count)

    def test_integrity(self):
        for line in read("sha256.txt").splitlines():
            sha,path=line.split("  ")
            payload=(HERE/path).read_bytes()
            if not path.endswith(".bin"):
                payload=payload.replace(b"\r\n",b"\n")
            self.assertEqual(sha,hashlib.sha256(payload).hexdigest(),path)


if __name__=="__main__":
    unittest.main()
