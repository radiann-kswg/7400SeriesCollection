"""Create a hold-only K1 / TESLA shortlist. Never generate wiring from a logic number."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

from bank_profiles import BOOK, emit, write_or_check

BASE=Path(__file__).resolve().parents[2]
FAMILIES={
    "K1":"K155SeriesCollection/overview/K1_series_ic_overview.json",
    "TESLA":"TeslaMHSeriesCollection/overview/tesla_mh_series_ic_overview.json",
}
SAMPLES={
    "K1":"К155ЛА3 К155ЛИ1 К155ЛА4 К155ЛА1 К155ЛА2 К155ТЛ3",
    "TESLA":"MH7400 MH74ALS08 MH7410 MH7420 MH7430 MH74ALS00",
}


def main(write=False):
    with (BOOK/"groups.csv").open(encoding="utf8") as f:
        catalog={r["logic"]:r["category"] for r in csv.DictReader(f)}
    rows=[["collection","category","logic_comparison_only","count","names","permission"]]
    samples=[["collection","station","marking","comparison","package_in_index","status"]]
    for family,file in FAMILIES.items():
        parts=json.loads((BASE/file).read_text(encoding="utf-8-sig"))
        by_name={p["PartNumber"]:p for p in parts}
        assert len(parts)==len(by_name)
        links=defaultdict(list)
        for name,p in by_name.items():
            for logic in set(p["CompatiblePartNumbers"]) & catalog.keys():
                links[logic].append(name)
        for logic,category in catalog.items():
            if logic in links:
                rows.append([family,category,logic,len(links[logic])," ".join(sorted(links[logic])),"HOLD"])
        for seat,name in enumerate(SAMPLES[family].split()):
            p=by_name[name]
            logic,=p["CompatiblePartNumbers"]
            assert catalog[logic]=="NAND・AND" and name in links[logic]
            samples.append([family,chr(65+seat),name,logic,p.get("Package") or "unknown","HOLD"])
        print(family,len({n for names in links.values() for n in names}),"candidates",len(links),"comparisons")
    write_or_check(BOOK/"family-index.csv",emit(rows),write)
    write_or_check(BOOK/"family-trials.csv",emit(samples),write)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    main(parser.parse_args().write)
