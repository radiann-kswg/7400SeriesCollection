"""Derive patch records from reviewed socket and device data, never from a cross-reference."""
import argparse
import csv
from pathlib import Path
import io
import json

DEMO = Path(__file__).resolve().parents[1]/"pcb-demo"
BOOK = DEMO/"_bank"
GROUPS = """NAND・AND 00 08 10 11 20 21 30 132 1000
NOR・OR・複合ゲート 02 23 27 32 1002 1032 265
反転・ドライバ 04 05 14 125 126 240 241 244 540 541
デコード・符号化 42 138 139 141 147 148 154 155 156 238
データ選択 151 153 157 253 257 354
フリップフロップ・ラッチ 74 109 112 174 175 279
8ビット保持 273 373 374 377 573 574
シフト・レジスタ 164 165 173 295 299 595
計数・パルス 93 124 161 163 169 193 221 393
算術・キャリー 181 182 283 284 285 381 385 582
比較・排他的論理 85 86 280 521 688 4030
記憶・バス 89 189 218 227 245 670 760"""
CCP8 = "05 124 141 154 181 182 284 285 521 760".split()
DUT = dict(zip(
    "05 93 124 141 154 169 173 181 182 193 218 221 245 284 285 299 521 582 670 760".split(),
    ("SN74ALS05AN SN74LS93N SN74S124N SN74141N CD74HCT154E SN74LS169BN TC74HC173AP "
     "SN74S181NC SN74S182N SN74HC193N SN74ALS218 SN74LS221N SN74HC245N SN74284N SN74285N "
     "SN74LS299N SN74ALS521N 74F582 CD74HC670E SN74ALS760N").split(), strict=True))
NOTES = {
    "124":"HOLD: FC/RNG divider card, local CX 10/22 nF and extra 100 nF on 15-8. No CX probe or remote wires",
    "141":"5 V only. 10 x 3k3 dummy loads. No HV or tube",
    "221":"HOLD: local C7-6 and C15-14 1 nF, R7 20k and R15 7k5 to supply. No CX probe",
    "245":"HOLD: interlocked bidirectional fixture 680 ohms on 16 lines",
    "299":"HOLD: interlocked bidirectional fixture 330 ohms on 8 lines",
    "218":"HOLD: missing maximum ICC and write fixture. 330 ohms on 8 lines",
    "582":"HOLD: verify exact suffix and 300 mil body",
    "181":"HOLD: confirm NC marking, 600 mil raised socket, lead drop, hot and startup tests",
    "154":"600 mil raised socket",
    "284":"Single DUT only. No common positive rail for pair",
    "285":"Single DUT only. No common positive rail for pair",
    "93":"Non-corner supply. Isolate NC and use clean clock",
}
MODES = {"input":"INPUT", "output":"SENSE", "open_collector":"PULL_SENSE", "nc":"OPEN",
         "power":"VIC", "ground":"GND", "tri_state":"HIGH_Z_TEST",
         "bidirectional":"INTERLOCK", "passive":"LOCAL_RC"}


def contact(n,k):
    if n not in (14,16,20,24) or not 1 <= k <= n:
        raise ValueError((n,k))
    return k if k<=n//2 else k+24-n


def patch(n,k):
    p=contact(n,k)
    # J07 odd H/even P. J08 odd P/even H, top P24.
    return (p, 7, 2*p, 2*p-1) if p<=12 else (p, 8, 2*(25-p)-1, 2*(25-p))


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def emit(rows):
    out=io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def write_or_check(path,text,write):
    if write:
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_text(text,encoding="utf-8",newline="\n")
    elif path.read_text(encoding="utf-8-sig")!=text:
        raise ValueError(path)


def profile(folder,write):
    bench=read(DEMO/"_preflight/pins.json")
    if set(DUT.values())!=set(bench):
        raise ValueError("BENCH coverage changed")
    sources={}
    plans={}
    for t in read(DEMO/"_carrier/tiles/index.json")["tiles"]:
        for key in t["parts"]:
            device=key.removeprefix("74x")
            detail=read(DEMO/f"_carrier/pinspec/{key}.json")
            if detail["package_pins"] != t["package_pins"]:
                raise ValueError(key)
            nodes=[(c["pin"],c["dir"]) for c in t["contacts"] if c.get("pin")]
            mismatch=[(k,d,detail["pins"][str(k)]["dir"]) for k,d in nodes if d!=detail["pins"][str(k)]["dir"]]
            # The shared drawing uses 157 output labels. Keep 257's tri-state test.
            expected=[(k,"output","tri_state") for k in (4,7,9,12)]
            assert len(nodes)==len(detail["pins"]) and mismatch==(
                expected if t["tile"]=="74x157_74x257" and key=="74x257" else []),key
            sources.setdefault(device,[]).append(t["tile"])
            plans[key]=(device,detail["pins"])
    for num,part in DUT.items():
        plans[part]=(num,bench[part]["pins"])
        sources.setdefault(num,[]).append(part)
    group_rows=[["category","seat10","board6","seat6","logic","tile_or_bench","CCP8_BENCH"]]
    seen=set()
    for group in GROUPS.splitlines():
        label,*members=group.split()
        if not 6<=len(members)<=10:
            raise ValueError(label)
        for j,num in enumerate(members):
            if num in seen:
                raise ValueError(num)
            seen.add(num)
            logic="74x"+num if num!="4030" else num
            group_rows.append([label,chr(65+j),1+j//6,chr(65+j%6),logic,
                               " / ".join(sources[num]) if num!="4030" else "4000SeriesCollection TC4030BP",
                               DUT[num] if num in CCP8 else ""])
    assert seen==set(sources)|{"4030"}
    assert len(plans)==91 and len({v for vs in sources.values() for v in vs})==92
    write_or_check(folder/"groups.csv",emit(group_rows),write)
    rows=[["design","pin","name","direction","contact","header","P_pin","H_pin","mode"]]
    overview=[["design","pins","VIC","GND","inputs","open_collector","fixture","scope"]]
    for part,(num,pins) in plans.items():
        n=len(pins)
        assert set(map(int,pins))==set(range(1,n+1))
        by={key:[] for key in MODES}
        for k in range(1,n+1):
            pin=pins[str(k)]
            direction=pin["dir"]
            p,h,signal,pull=patch(n,k)
            by[direction].append("P"+str(p))
            mode=MODES[direction]
            if "clock" in pin.get("attr",[]):
                mode="CLEAN_CLOCK"
            if num=="124" and k in (1,2,3,14):
                mode="LOCAL_DIVIDER"
            rows.append([part,k,pin["name"],direction,p,f"J{h:02}",signal,pull,mode])
        assert len(by["power"])==len(by["ground"])==(2 if num=="124" else 1)
        note=NOTES.get(num,"Static first. Verify actual device and loads") if part in bench else "HOLD: confirm exact family, package and electrical limits"
        overview.append([part,n,*[" ".join(by[t]) for t in ("power","ground","input","open_collector")],
                         note,"BENCH" if part in bench else "TILE"])
    write_or_check(folder/"pins.csv",emit(rows),write)
    write_or_check(folder/"devices.csv",emit(overview),write)
    print(len(seen),"logic groups members,",len(plans),"74 profiles,",len(rows)-1,"pin mappings")


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--write",action="store_true")
    args=cli.parse_args()
    profile(BOOK,args.write)
