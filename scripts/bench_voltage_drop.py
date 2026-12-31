"""KiCad Python + NumPy / Shapely / SciPy。保存済み銅箔の DC 近似。判定値・実測値ではない。"""
import argparse
import math
from pathlib import Path

import numpy as np
import pcbnew as pcb
import shapely as geom
from scipy import sparse
from scipy.sparse import csgraph

from generate_bench_power import PARTS
from generate_preflight import SPECS

ROOT = Path(__file__).resolve().parents[1]/"pcb-demo"


def effective(mask, positive, negative):
    """各格子間を 1 Ω として 2 端子間の等価抵抗を計算。孤立片は除外する。"""
    if not positive.any() or not negative.any() or (positive & negative).any():
        raise ValueError("contacts")
    idx = np.full(mask.shape, -1, dtype=np.int32)
    idx[mask] = np.arange(mask.sum())
    edges = np.vstack([np.column_stack((a.ravel(), b.ravel())) for a, b in
                       ((idx[:, :-1], idx[:, 1:]), (idx[:-1, :], idx[1:, :]))])
    src, dst = edges[(edges >= 0).all(axis=1)].T
    graph = sparse.csr_matrix((np.ones(len(src)), (src, dst)), shape=(mask.sum(),)*2)
    graph = graph + graph.T
    groups = csgraph.connected_components(graph, directed=False)[1]
    p, q = positive[mask], negative[mask]
    if len(np.unique(groups[p | q])) != 1:
        raise ValueError("plane disconnected at this resolution")
    rest = (groups == groups[p][0]) & ~(p | q)
    lap = csgraph.laplacian(graph).tocsr()
    v = p.astype(float)
    v[rest] = sparse.linalg.spsolve(lap[rest][:, rest], -(lap @ v)[rest], permc_spec="MMD_AT_PLUS_A")
    return 1 / (lap @ v)[p].sum()


def plane(board, name, a, b, step):
    zone, = [z for z in board.Zones() if z.GetNetname() == "/"+name]
    fill = zone.GetFilledPolysList(zone.GetLayer())
    polygons = []
    for i in range(fill.OutlineCount()):
        if fill.HoleCount(i):
            raise ValueError("expected KiCad fractured outlines")
        shape = fill.Outline(i)
        polygons.append(geom.Polygon([(p.x/1e6, p.y/1e6) for p in
                                      (shape.CPoint(j) for j in range(shape.PointCount()))]).buffer(0))
    area = geom.union_all(polygons)
    geom.prepare(area)
    x0, y0, x1, y1 = area.bounds
    x, y = np.arange(x0, x1, step)[None, :], np.arange(y0, y1, step)[:, None]
    mask = geom.contains_xy(area, x, y)

    def terminal(pad):
        if pad.GetNetname() != "/"+name:
            raise ValueError(name)
        xy, size = pad.GetPosition(), pad.GetSize(zone.GetLayer())
        # 接続ランド内を等電位円に近似。ビア・端子・はんだの抵抗は別枠。
        return (x-xy.x/1e6)**2 + (y-xy.y/1e6)**2 <= (min(size.x, size.y)/2e6)**2
    p, q = terminal(a), terminal(b)
    return effective(mask | p | q, p, q)


def tracks(board, rev, feed=None):
    # VP の EN と障害表示への枝、VIC のプローブ枝には DUT 電流を流さない。
    squares = 0
    for t in board.GetTracks():
        net = t.GetNetname()
        if net not in ("/VIN", "/VF", "/VM", "/VP", "/VIC"):
            continue
        if net == "/VP" and (t.GetStart().y != 8000000 or t.GetEnd().y != 8000000):
            continue
        if net == "/VIC":
            # 124 の C3 への枝と TP は除外。16→15 の幹線は 15 側の試算だけに算入。
            if t.GetWidth() < 700000 or (t.GetWidth() == 700000 and t.GetStart().y == t.GetEnd().y):
                continue
            if feed == 16 and t.GetWidth() == 850000 and t.GetLength() == 2540000:
                continue
        squares += t.GetLength()/t.GetWidth()
    if squares <= 0 or rev not in (2, 3):
        raise ValueError("input path")
    return squares


def auxiliary(board):
    # 表示 LED の Vf をゼロとして VCC につながる全抵抗と表示抵抗を計上。
    total = 0
    for f in board.GetFootprints():
        ref = f.GetReference()
        if not ref.startswith("R") or ref == "R93":
            continue
        nets = [pad.GetNetname() for pad in f.Pads()]
        if "/VCC" in nets or any(n.startswith("/K") for n in nets):
            ohms = {"3k3": 3300, "4k7": 4700, "10k": 10000, "1k5": 1500}[f.GetValue().split()[0]]
            total += 5250/(ohms*.99)
    return total


def estimate(rev, icc, extra, squares, hot=False, contact=.100, burden=0):
    """電流 mA、抵抗 Ω、降下 mV。hot は感度試算であり高温保証ではない。"""
    if rev not in (2, 3) or any(x is None or not math.isfinite(x) or x < 0
                               for x in (icc, extra, squares, contact, burden)):
        raise ValueError("missing ICC or negative input")
    temp, thickness = (70, 30) if hot else (25, 35)
    copper = squares*.017241*(1+.00393*(temp-20))/thickness
    switch = .7 if rev == 2 else .180 + (.135 if hot else .095)
    mos = .120 if hot else .060
    # U2 自己消費と FAULT のために 1 mA の仮枠を追加。出力側にも課す保守的近似。
    total_ma = icc + extra + (1 if rev == 3 else 0)
    sense = .101*icc if rev == 3 else 0
    drop = total_ma*(copper+switch+mos+contact) + sense + burden
    return copper*1000, drop, 5000-drop, 4950-drop


def threshold(r_kohm):
    """SLVS841G pp.16–17、±1% の RILIM に対する mA 目安。"""
    if not 15 <= r_kohm*.99 <= r_kohm*1.01 <= 232:
        raise ValueError("RILIM")
    return (25230/(r_kohm*1.01)**1.016, 23950/r_kohm**.977, 22980/(r_kohm*.99)**.94)


def check_parts(parts, name, rev):
    codes = {"Q1": "C15127", "F1": "C2984676"}
    if rev == 3:
        codes.update(F1="C315894", U2="C111738", R93="C25334",
                     R91={"SN74S181NC": "C23089", "SN74ALS218": "C25808", "SN74S124N": "C23254"}[name])
    if parts["U1"].GetValue() != name or rev not in (2, 3):
        raise ValueError((name, rev))
    for ref, code in codes.items():
        if parts[ref].GetFieldText("LCSC Part #") != code:
            raise ValueError((name, rev, ref, "review DC assumptions"))


def report(folder, name, rev, step, contact, burden, pair=None):
    board = pcb.LoadBoard(str((folder/name/(name+".kicad_pcb")).resolve()))
    parts = {f.GetReference(): f for f in board.GetFootprints()}

    # 厚みや部品が異なる設計に既定抵抗を流用しない。
    check_parts(parts, name, rev)

    def pad(ref, pin):
        return parts[ref].FindPadByNumber(str(pin))

    n = len(SPECS[name]["pins"])
    vcc, gnd = pair or (n, n//2)
    load = pad("U1", vcc) if rev == 2 else pad("R93", 1)
    pos = plane(board, "VCC", pad("JP1", 2), load, step)
    neg = plane(board, "GND", pad("J1", 2), pad("U1", gnd), step)
    path = tracks(board, rev, vcc if pair else None)
    extra = auxiliary(board)
    source = SPECS[name]
    current = source["icc_max_test_mA"]
    kind = "Note3" if current is not None else "TYP-only"
    if pair:
        kind = f"Note3_disabled_{vcc}-{gnd}"
    if current is None:
        current = source["icc_typ_mA"]
    metrics = [estimate(rev, current, extra, pos+neg+path, hot, contact/1000, burden) for hot in (False, True)]
    print(name, rev, kind, current, step, contact, burden, *[round(x, 3) for x in (pos, neg, path, extra, *metrics[0], *metrics[1])],
          sep=",", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--r3", type=Path, default=ROOT/"_preflight_power")
    ap.add_argument("--steps", nargs="+", type=float, default=[.5, .25])
    ap.add_argument("--contact-mohm", type=float, default=100)
    ap.add_argument("--burden-mv", type=float, default=0)
    args = ap.parse_args()
    if any(not .2 <= s <= .5 for s in args.steps):
        ap.error("Use a 0.2–0.5 mm grid for these designs")
    print("part,rev,ICC_basis,ICC_mA,grid_mm,contacts_mOhm,meter_mV,VCC_sq,GND_sq,trace_sq,aux_mA,"
          "Cu_mOhm,drop_mV,U1_5000,U1_4950,hot_Cu_mOhm,hot_drop_mV,hot_U1_5000,hot_U1_4950")
    for name in PARTS:
        for rev, folder in ((2, ROOT/"_preflight_pcba"), (3, args.r3)):
            for step in args.steps:
                for pair in (((16, 9), (15, 8)) if name == "SN74S124N" else (None,)):
                    report(folder, name, rev, step, args.contact_mohm, args.burden_mv, pair)
