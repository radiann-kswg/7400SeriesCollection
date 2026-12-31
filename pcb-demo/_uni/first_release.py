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
                     "kind", "steps", "next_check", "release"))
    for p in parts:
        if p.get("Rarity") not in TIERS:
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
        writer.writerow((name, p["Rarity"], dip, pins, p.get("Category"), item["logic"],
                         ref.get("name"), ref.get("kind"), ref.get("steps"), task, "HOLD"))
    return out.getvalue()


if __name__ == "__main__":
    output = render()
    (ROOT / "first_release.csv").write_text(output, encoding="utf-8", newline="\n")
    records = list(csv.DictReader(output.splitlines()))
    print("next", Counter(r["next_check"] for r in records))
    print("reference", sum(bool(r["reference"]) for r in records if r["dip"] != "NO"))
