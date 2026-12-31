"""Produce a review-only archive from a copy. Never upload or modify originals."""
from pathlib import Path
import argparse
import shutil
import subprocess
import zipfile

SOURCE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("output",type=Path)
parser.add_argument("--cli",default="kicad-cli")
args=parser.parse_args()
out=args.output.resolve()
if out.is_relative_to(SOURCE):
    parser.error("Use a fresh directory outside the project.")
out.mkdir(parents=True)
for name in ("BenchSMT.pretty","UNI32"):
    shutil.copytree(SOURCE/name,out/"copy"/name,ignore=shutil.ignore_patterns("*.lck","*.kicad_prl"))
shutil.copyfile(SOURCE/"BenchPower.kicad_sym",out/"copy/BenchPower.kicad_sym")
folder=out/"copy/UNI32"
target=out/"gerber"
target.mkdir()
layers="F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts"
for parameters in (["gerbers","--layers",layers,"--no-protel-ext"],
                   ["drill","--format","excellon","--excellon-separate-th"]):
    subprocess.run([args.cli,"pcb","export",*parameters,"-o",str(target)+"/",
                    folder/"UNI32.kicad_pcb"],check=True)
with zipfile.ZipFile(out/"UNI32-R4-HOLD.zip","x",compression=zipfile.ZIP_DEFLATED) as z:
    for ext,count in (("gbr",11),("drl",2)):
        files=sorted(target.glob("*."+ext))
        assert len(files)==count
        for f in files:
            z.write(f,f.name)
for name in ("bom.csv","cpl.csv","hand.csv"):
    shutil.copyfile(folder/name,out/name)
subprocess.run([args.cli,"pcb","export","pdf","--mode-single","--layers",
                "F.Silkscreen,F.Mask,Edge.Cuts","--scale","0","--black-and-white","--exclude-refdes","--exclude-value",
                "--no-property-popups","-o",out/"UNI32-R4-front.pdf",folder/"UNI32.kicad_pcb"],check=True)
