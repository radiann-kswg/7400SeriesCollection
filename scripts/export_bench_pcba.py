"""BENCH R2〜R5 の検査用製造データを新規ディレクトリのコピーから出力する。"""
import argparse
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

LAYERS = "F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts"


def export(cli, source, dest, name, revision):
    copy = dest / "copy" / name
    shutil.copytree(source/name, copy, ignore=shutil.ignore_patterns("*.zip", "*.lck", "*.kicad_prl"))
    board = copy / (name+".kicad_pcb")
    if f'BENCH SMT  R{revision}"' not in board.read_text(encoding="utf-8"):
        raise ValueError((name, "board revision does not match ZIP"))
    out = dest / "fab" / name
    out.mkdir(parents=True)
    for cmd in (["gerbers", "--layers", LAYERS, "--no-protel-ext"], ["drill", "--format", "excellon", "--excellon-separate-th"]):
        subprocess.run([cli, "pcb", "export", *cmd, "-o", str(out)+"/", board], check=True,
                       stdout=subprocess.DEVNULL)
    gerbers = sorted(out.glob("*.gbr"))
    drills = sorted(out.glob("*.drl"))
    if len(gerbers) != 9 or len(drills) != 2:
        raise ValueError((name, gerbers, drills))
    with ZipFile(dest/(name+f"-R{revision}.zip"), "x", compression=ZIP_DEFLATED) as z:
        for path in gerbers+drills:
            z.write(path, path.name)
    print(name, "export OK", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cli", default="kicad-cli")
    ap.add_argument("--revision", type=int, choices=[2, 3, 4, 5], default=2)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("root", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("parts", nargs="*")
    args = ap.parse_args()
    source = args.root.resolve()
    dest = args.out.resolve()
    if dest.is_relative_to(source):
        ap.error("Use a fresh directory outside the project")
    names = {p.stem for p in source.glob("*/*.kicad_pcb") if p.parent.name == p.stem}
    if not names or not set(args.parts) <= names:
        ap.error("Check target names")
    dest.mkdir(parents=True)
    shutil.copytree(source/"BenchSMT.pretty", dest/"copy/BenchSMT.pretty")
    if args.revision >= 3:
        shutil.copy2(source/"BenchPower.kicad_sym", dest/"copy/BenchPower.kicad_sym")
    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(lambda n: export(args.cli, source, dest, n, args.revision), args.parts or sorted(names)))
