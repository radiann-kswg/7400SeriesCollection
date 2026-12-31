"""Reproduce the resistive sensitivity cases for R4. No unknown current is zero."""
import csv
from bank_profiles import BOOK, DEMO, DUT, CCP8, emit, write_or_check
import argparse


def rows(path):
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def screen():
    folder = DEMO/"_preflight_power"
    icc = {r["R2"]:float(r["ICC_test_mA"]) for r in rows(folder/"screen.csv")}
    icc["SN74S181NC"], = {float(r["ICC_mA"]) for r in rows(folder/"dc.csv")
                         if r["part"]=="SN74S181NC" and r["ICC_basis"]=="Note3"}
    assert set(DUT.values())-set(icc)=={"SN74ALS218"}
    # All 24 post resistors and both switches low, four LED loads even with
    # zero Vf, R92 and R94, 1 mA allowance. No external leads driving the DUT.
    aux = 5250*(26/3267 + 4/4653 + 2/9900) + 1
    assert aux < 50
    out = [["part","scope","ICC_case_mA","total_case_mA","100mOhm_V","200mOhm_V",
            "headroom_to_284mA","review"]]
    for k in sorted(DUT,key=lambda n:n not in CCP8):
        part = DUT[k]
        line = [part, "CCP8" if k in CCP8 else "other"]
        if part not in icc:
            out.append(line+[""]*5+["HOLD_NO_ICC"])
            continue
        i = icc[part]
        volts = [4.95 - (i+50)*.0005 - i*(.101+r)*.001 for r in (.1,.2)]
        out.append(line+[f"{i:g}",f"{i+50:g}",*(f"{v:.6f}" for v in volts),
                         f"{234-i:g}","HOLD_DROP" if min(volts)<4.75 else "HOLD"])
    assert len(out)==21 and [r[0] for r in out if r[-1]=="HOLD_DROP"]==["SN74S181NC"]
    return emit(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    write_or_check(BOOK/"drop.csv",screen(),parser.parse_args().write)
