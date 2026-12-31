"""測定器は駆動しない。ピン番号順の静的・順序ベクタを生成し、実測 CSV の全行を照合する。"""
import argparse
import csv
from itertools import product as combinations, zip_longest
import json
from pathlib import Path

SPECS = json.loads((Path(__file__).resolve().parents[1] /
                    "pcb-demo/_preflight/pins.json").read_text(encoding="utf-8"))


def alu(a, b, s, m, ncn):
    """正論理データ。負論理キャリーは端子レベル。SDLS136 図と Table 2。"""
    u = a | (b if s & 1 else 0) | (15-b if s & 2 else 0)
    v = a & ((15-b if s & 4 else 0) | (b if s & 8 else 0))
    total = u + v + (1-ncn)
    f = (15 ^ u ^ v) if m else total & 15
    return dict(F=f, EQ=int(f == 15), X=int(v != 0), Y=int(u+v >= 15), nCO=int(total < 16))


def cla(x, y, cn):
    """SDLS206 p.2 の各段を物理レベルで評価。bit 0 が下位群。"""
    carries = []
    c, generated = cn, 0
    for i in range(4):
        propagate = not (x >> i & 1)
        generate = not (y >> i & 1)
        c = int(generate or (propagate and c))
        generated = int(generate or (propagate and generated))
        carries.append(c)
    return dict(CX=carries[0], CY=carries[1], CZ=carries[2], X=int(bool(x)), Y=1-generated)


def product(a, b):
    bits = sum(a << i for i in range(4) if b >> i & 1)
    return divmod(bits, 16)


def cases(part):
    if part == "SN74S181NC":
        for s, m, n, a, b in combinations(range(16), range(2), range(2), range(16), range(16)):
            yield dict(A=a, B=b, S=s, M=m, nCN=n), alu(a, b, s, m, n)
    elif part == "SN74S182N":
        for x, y, c in combinations(range(16), range(16), range(2)):
            yield dict(X=x, Y=y, CN=c), cla(x, y, c)
    elif part == "SN74S124N":
        for a, b in [(1,1), (0,1), (1,1), (1,0), (0,0), (1,1)]:
            yield dict(nEN1=a, nEN2=b), dict(Y1="1" if a else "F", Y2="1" if b else "F")
    elif part == "SN74141N":
        for d in range(16):
            yield dict(A=d&1, B=d>>1&1, C=d>>2&1, D=d>>3), {f"Y{i}":"S" if d==i else "O" for i in range(10)}
    elif part == "SN74ALS05AN":
        for a in range(64):
            yield dict(A=a), dict(Y=a ^ 63)
    elif part == "CD74HCT154E":
        for e1, e2, a in combinations(range(2), range(2), range(16)):
            select = 0 if e1 or e2 else 1 << a
            yield dict(A=a, nE1=e1, nE2=e2), {f"nY{i}": 1-(select >> i & 1) for i in range(16)}
    elif part == "SN74ALS521N":
        for g, p, q in combinations(range(2), range(256), range(256)):
            yield dict(nG=g, P=p, Q=q), dict(nEQ=int(g or p != q))
    elif part == "SN74ALS760N":
        for e1, e2, a in combinations(range(2), range(2), range(256)):
            # OC 出力解放時は基板側プルアップにより H。
            yield dict(nOE1=e1, nOE2=e2, A=a), dict(Y=a | (15*e1) | (240*e2))
    elif part == "SN74HC193N":
        yield dict(D=0, CLR=1, nLOAD=1, UP=1, DOWN=1), dict(Q=0, nCO=1, nBO=1)
        for d in range(16):
            up = (d + 1) & 15
            for load, u, dn, q in [(0,1,1,d), (1,1,1,d), (1,0,1,d),
                                   (1,1,1,up), (1,1,0,up), (1,1,1,d)]:
                yield (dict(D=d, CLR=0, nLOAD=load, UP=u, DOWN=dn),
                       dict(Q=q, nCO=int(u or q != 15), nBO=int(dn or q != 0)))
    elif part == "TC74HC173AP":
        yield dict(D=0, CLR=1, CK=0, nG1=0, nG2=0, nM=0, nN=0), dict(Q=0)
        for d in range(16):
            for g1, g2 in [(0,0), (1,0), (0,1)]:
                data = 15-d if g1 or g2 else d
                for ck in (0,1):
                    q = d if ck or g1 or g2 else max(0, d-1)
                    yield dict(D=data, CLR=0, CK=ck, nG1=g1, nG2=g2, nM=0, nN=0), dict(Q=q)
            for m, n in [(1,0), (0,1)]:
                yield dict(D=15-d, CLR=0, CK=1, nG1=0, nG2=1, nM=m, nN=n), {f"Q{i}":"Z" for i in range(4)}
    elif part in ("SN74284N", "SN74285N"):
        for a, b in combinations(range(16), repeat=2):
            hi, lo = product(a, b)
            yield dict(A=a, B=b, nGA=0, nGB=0), dict(Y=16*hi+lo)
    else:
        raise ValueError(part)


def level(signals, name):
    if name in signals:
        return str(signals[name])
    return str(signals[name[:-1]] >> int(name[-1]) & 1)


def vectors(part):
    pins = SPECS[part]["pins"]
    inputs = [k for k, p in pins.items() if p["dir"] == "input" and not p["name"].startswith(("FC","RNG"))]
    outputs = [k for k, p in pins.items() if p["dir"] in ("output", "open_collector", "tri_state")]
    for i, (signals, expected) in enumerate(cases(part), 1):
        yield dict(device=part, case=str(i), input_pins=" ".join(inputs),
                   drive="".join(level(signals, pins[k]["name"]) for k in inputs),
                   output_pins=" ".join(outputs),
                   expect="".join(level(expected, pins[k]["name"]) for k in outputs), measured="")


def mismatch(part, rows):
    for i, (ref, row) in enumerate(zip_longest(vectors(part), rows), 1):
        if ref is None or row is None or row != dict(ref, measured=ref["expect"]):
            return i
    return None


def score(part, rows):
    return mismatch(part, rows) is None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=list(SPECS))
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--write", type=Path)
    action.add_argument("--check", type=Path)
    args = parser.parse_args()
    if args.write:
        with args.write.open("x", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(next(vectors(args.part))))
            writer.writeheader()
            writer.writerows(vectors(args.part))
    else:
        with args.check.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != list(next(vectors(args.part))):
                raise SystemExit("列名・順序の不一致")
            failure = mismatch(args.part, reader)
        if failure:
            raise SystemExit(f"{args.part} case {failure}: 欠落・不一致または未測定")
        print(f"{args.part}: 全行一致（入力された測定値のみ）")
