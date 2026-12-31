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
    elif part == "SN74LS93N":
        # CKA と CKB は独立駆動。両リセットを解除してから各下降エッジを与える。
        yield dict(CKA=1, CKB=1, R1=1, R2=1), dict(QA=0, QB=0, QC=0, QD=0)
        for pulse in range(11):
            a, b = min(pulse, 2)%2, max(0, pulse-2)%8
            for high in (0,1) if pulse else (1,):
                yield (dict(CKA=high if pulse<=2 else 1, CKB=high if pulse>2 else 1, R1=0, R2=0),
                       dict(QA=a, QB=b&1, QC=b>>1&1, QD=b>>2))
    elif part == "SN74LS169BN":
        # 最初の LOAD 立上り後に採取。以後 CLK=L で設定し、次の立上り後に読む。
        for up in (1,0):
            for d in range(16):
                q = d
                for load, p, t in [(0,1,1), (1,0,1), (1,1,0), (1,0,0)]:
                    if load and not (p or t):
                        q = (q + (1 if up else -1)) & 15
                    yield (dict(D=d, UP=up, CK=1, nLOAD=load, nENP=p, nENT=t),
                           dict(Q=q, nRCO=int(t or q != 15*up)))
    elif part == "CD74HC670E":
        off = {f"Q{i}":"Z" for i in range(4)}
        for pattern in range(16):
            for w in range(4):
                for we in (1, 0, 1):
                    yield dict(D=pattern^w, WA=w, RA=0, nWE=we, nRE=1), off
            for r in range(4):
                for re in (1,0,1):
                    yield (dict(D=15-pattern, WA=0, RA=r, nWE=1, nRE=re),
                           off if re else dict(Q=pattern^r))
    elif part == "SN74LS221N":
        # トリガ直後の相補パルスを P / N で観察。各行の前に両出力の復帰を待つ。
        for one, two in ((1,0), (0,1), (1,1)):
            setup = [(1,0,0,0), (1,0,1,0)]
            falling = [] if one and two else [(1,1,1,0), (0,1,1,1)]
            rising = [(0,0,1,0), (0,1,1,1), (0,0,1,0), (1,0,0,0)]
            for a, b, clr, edge in setup + falling + rising:
                signals, output = {}, {}
                for i, active in enumerate((one, two), 1):
                    signals.update({f"A{i}":a if active else 1, f"B{i}":b if active else 0, f"nCLR{i}":clr*active})
                    output.update({f"Q{i}":"P" if edge and active else 0, f"nQ{i}":"N" if edge and active else 1})
                yield signals, output
    elif part == "SN74HC245N":
        for direction in (1,0):
            src, dst = ("A","B") if direction else ("B","A")
            for value in range(256):
                # 駆動側だけ設定。前後に必ず許可解除状態を記録する。
                for oe in (1,0,1):
                    signals = dict(DIR=direction, nOE=oe)
                    signals[src] = value
                    signals.update({dst+str(i):"-" for i in range(8)})
                    yield signals, {src:value, dst:255 if oe else value}
            yield (dict(DIR=direction,nOE=1,**{p+str(i):"-" for p in "AB" for i in range(8)}),
                   dict(A=255,B=255))
    elif part == "SN74LS299N":
        def sample(q, mode=0, clock=0, enable=0, drive=None, sr=0, sl=0, clear=1):
            controls = dict(S0=mode&1, S1=mode>>1, CK=clock, nG1=enable&1, nG2=enable>>1,
                            nCLR=clear, SR=sr, SL=sl)
            if drive is None:
                controls.update({f"D{i}":"-" for i in range(8)})
            else:
                controls["D"] = drive
            observed = (255 if drive is None else drive) if enable or mode==3 else q
            return controls, dict(D=observed, QA=q&1, QH=q>>7)

        yield sample(0, enable=3, clear=0)
        yield sample(0, clear=0)
        q = 0
        for word in (0,255,85,170,129,126):
            yield sample(q, enable=3)
            yield sample(q, 3, enable=3)
            yield sample(q, 3, enable=3, drive=word)
            q = word
            yield sample(q, 3, 1, 3, word)
            yield sample(q, 3, enable=3, drive=word)
            yield sample(q, 3, enable=3)
            for gate in (3,2,1,0):
                yield sample(q, enable=gate)
            yield sample(q, clock=1)
            yield sample(q)
            for mode in (1,2):
                for bit in (1,0,1,0,0,1,0,1):
                    args = dict(sr=bit if mode==1 else 0, sl=bit if mode==2 else 0)
                    yield sample(q, mode, **args)
                    q = ((q<<1 | bit)&255) if mode==1 else (q>>1 | bit<<7)
                    yield sample(q, mode, 1, **args)
                    yield sample(q, mode, **args)
        yield sample(0, clear=0)
        yield sample(0, enable=3, clear=0)
    elif part == "SN74ALS218":
        # 予備仕様の観察列。選択終了での書込み成立は保証されない。
        free = {f"DQ{i}":"-" for i in range(8)}
        for pattern in (0x55, 0xAA, 0, 255):
            words = [pattern if pattern in (0x55,0xAA) else pattern^a for a in range(32)]
            for a, word in enumerate(words):
                for rw, inhibit, drive in [(1,1,0), (0,1,0), (0,1,1), (0,0,1),
                                           (0,1,1), (0,1,0), (1,1,0)]:
                    controls = dict(A=a, RW=rw, nS1=inhibit, nS2=inhibit)
                    controls.update(dict(DQ=word) if drive else free)
                    yield controls, dict(DQ=word if drive else 255)
            for a, word in enumerate(words):
                for s1, s2 in [(1,1), (0,1), (0,0), (1,0), (1,1)]:
                    yield dict(A=a, RW=1, nS1=s1, nS2=s2, **free), dict(DQ=255 if s1 or s2 else word)
    elif part == "74F582":
        for sub, c, a, b in combinations(range(2), range(2), range(10), range(10)):
            units = (a-b-1+c if sub else a+b+c) % 10
            yield dict(SUB=sub, CBI=c, A=a, B=b), dict(F=units)
        for a in range(10,16):
            yield dict(SUB=0, CBI=0, A=a, B=0), dict(F=a-10)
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
    inputs = [k for k, p in pins.items() if p["dir"] in ("input", "bidirectional") and not p["name"].startswith(("FC","RNG"))]
    outputs = [k for k, p in pins.items() if p["dir"] in ("output", "open_collector", "tri_state", "bidirectional")]
    if part == "74F582":
        # 採点は一の位だけ。桁信号と一致は電圧を別記する。
        outputs = [k for k in outputs if pins[k]["name"].startswith("F")]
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
