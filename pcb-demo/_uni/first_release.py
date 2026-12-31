"""Regenerate this edition's first-release work list from its own master only."""
import csv
import io
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIERS = ("Commons", "Normal", "Normal+", "Rare", "Abolition(R+)", "SuperRare")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def pin_table():
    """Export existing reviewed sources only. Never infer a package from an alias."""
    fw = ROOT / "firmware"
    edition = read(fw / "edition.txt").strip()
    scope = frozen()
    refs = {row["logic"]:row["name"] for row in
            csv.DictReader(read(fw / "models.csv").splitlines())}
    pre = json.loads(read(ROOT.parent/"_preflight/pins.json")) if edition=="74" else {}
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(("part","pin","name","role","maker","source","page","checked","file_or_url"))
    for name in scope:
        spec = ROOT.parent / "_carrier/pinspec" / (name + ".json")
        if edition in ("74","4000") and spec.exists():
            record = json.loads(read(spec))
            src = record["source"]
            assert record["part"]==name and src["confidence"]>=85
            filename = src.get("file", "")
            maker = src.get("manufacturer") or filename.split("/")[2]
            origin = [maker, src["doc_id"], src["page"], src["checked"], filename or src["url"]]
            pins = record["pins"]
            assert len(pins)==record["package_pins"]
        elif edition=="74" and refs.get(name) in pre:
            record = pre[refs[name]]
            src = record["source"]
            assert src["confidence"]>=85
            origin = [src["manufacturer"],src["doc"],src["pages"],src["checked"],src["url"]]
            pins = record["pins"]
        elif edition=="4000" and name in CMOS:
            doc, page, url, groups = CMOS[name]
            origin = ["TI",doc,page,"2026-12-31","https://www.ti.com/lit/ds/symlink/"+url+".pdf"]
            pins = {str(i):{"name":"NC","dir":"nc"} for i in range(1,15)}
            pins["7"] = {"name":"VSS","dir":"ground"}
            pins["14"] = {"name":"VDD","dir":"power"}
            for j,group in enumerate(groups,1):
                for i,pin in enumerate(group):
                    last = i==len(group)-1
                    assert pins[str(pin)]["dir"]=="nc"
                    pins[str(pin)] = {"name":str(j)+("Y" if last else "ABCD"[i]),
                                      "dir":"output" if last else "input"}
        else:
            continue
        assert set(map(int,pins))==set(range(1,len(pins)+1)) and all(origin)
        for i in range(1,len(pins)+1):
            pin = pins[str(i)]
            writer.writerow([name,i,pin["name"],pin["dir"],*origin])
    return out.getvalue()


# Normalized gate names, not package markings. Refer to each data sheet for polarity.
QUAD = [(1,2,3),(5,6,4),(8,9,10),(12,13,11)]
TRIPLE = [(3,4,5,6),(1,2,8,9),(11,12,13,10)]
DUAL = [(2,3,4,5,1),(9,10,11,12,13)]
CMOS = {}
for doc,number,names in [
        ("SCHS015C","4001","4001 4002 4025"), ("SCHS021D","4011","4011 4012 4023"),
        ("SCHS056D","4071","4071 4072 4075"), ("SCHS057C","4073","4081 4082 4073")]:
    for name,layout in zip(names.split(),(QUAD,DUAL,TRIPLE)):
        CMOS[name] = (doc,1,"cd"+number+"b",layout)
for name in ("4070","4077"):
    CMOS[name] = ("SCHS055E",2,"cd4070b",QUAD)
CMOS["4069"] = ("SCHS054E",1,"cd4069ub",[(1,2),(3,4),(5,6),(9,8),(11,10),(13,12)])


def frozen():
    rows = list(csv.DictReader(read(ROOT/"first_scope.csv").splitlines()))
    result = {r["part"]:r["rarity"] for r in rows}
    assert len(result)==len(rows) and set(result.values())<=set(TIERS)
    return result


def render():
    fw = ROOT / "firmware"
    edition = read(fw / "edition.txt").strip()
    catalog = [row for row in csv.DictReader(read(fw / "catalog.csv").splitlines())
               if row["source"] == edition]
    items = {row["name"]: row for row in catalog}
    profiles = list(csv.DictReader(read(fw / "models.csv").splitlines()))
    master, = (ROOT.parents[1] / "overview").glob("*_series_ic_overview.json")
    parts = json.loads(read(master))
    assert len(catalog) == len(items) == len(parts)
    assert set(items) == {p["PartNumber"] for p in parts}
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(("part", "rarity", "dip", "pins", "category", "logic", "reference",
                     "kind", "steps", "next_check", "evidence", "release"))
    scope = frozen()
    table = {r["part"] for r in csv.DictReader(pin_table().splitlines())}
    assert set(scope)<=set(items)
    for p in parts:
        if p["PartNumber"] not in scope:
            continue
        name = p["PartNumber"]
        item = items[name]
        idx = int(item["model"])
        assert 0 <= idx <= len(profiles) and item["release"] == "HOLD"
        ref = profiles[idx-1] if idx else {}
        if idx:
            assert item["logic"] == ref["logic"]
        dip = {True:"YES", False:"NO", None:"UNKNOWN"}[p.get("isDIP")]
        pins = p.get("Pins")
        if dip == "NO":
            task = "NON_DIP"
        elif isinstance(pins,int) and (pins > 32 or pins % 2):
            task = "SOCKET_LIMIT"
        elif dip == "UNKNOWN":
            task = "VERIFY_PACKAGE"
        elif idx and pins and int(ref["pins"]) != pins:
            task = "CHECK_PIN_COUNT"
        elif not idx:
            task = "ADD_VECTORS"
        else:
            task = "VERIFY_EXACT_PART"
        writer.writerow((name, scope[name], dip, pins, p.get("Category"), item["logic"],
                         ref.get("name"), ref.get("kind"), ref.get("steps"), task, "PIN_TABLE" if name in table else "PENDING", "HOLD"))
    return out.getvalue()


if __name__ == "__main__":
    pins = pin_table()
    if len(pins.splitlines())>1:
        (ROOT / "first_pins.csv").write_text(pins, encoding="utf8", newline="\n")
    output = render()
    (ROOT / "first_release.csv").write_text(output, encoding="utf-8", newline="\n")
    records = list(csv.DictReader(output.splitlines()))
    print("next", Counter(r["next_check"] for r in records))
    print("reference", sum(bool(r["reference"]) for r in records if r["dip"] != "NO"))
