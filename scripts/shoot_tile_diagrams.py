"""タイルの図解のアートボード（.temp/diagrams/*.dc.html）を PNG に書き出す。
<x-dc> の中身をそのまま HTML にして、ヘッドレスの Chrome か Edge で 2 倍の解像度で撮る。"""
import re, sys, subprocess, pathlib, os
chrome = next(p for p in [r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"] if os.path.exists(p))
root = pathlib.Path(__file__).resolve().parents[1]
here = root / ".temp/diagrams"
out = root / "docs/design/images"
tmp = here / "html"; tmp.mkdir(exist_ok=True)
names = {"TileAnatomy": "tile_anatomy", "TileContacts": "tile_contacts", "TileCoverage": "tile_coverage", "TilePipeline": "tile_pipeline"}
for n, png in names.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    s = (here / f"{n}.dc.html").read_text(encoding="utf-8")
    inner = re.search(r"<x-dc>(.*)</x-dc>", s, re.S).group(1).replace("<helmet>", "").replace("</helmet>", "")
    h = int(re.search(r'"height":(\d+)', s).group(1))
    f = tmp / f"{n}.html"
    f.write_text('<!doctype html><html lang="ja"><head><meta charset="utf-8"></head><body>' + inner + "</body></html>", encoding="utf-8")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size=1128,{h}", f"--screenshot={out / (png + '.png')}", f.as_uri()], check=True, capture_output=True)
    print(png, h, (out / (png + ".png")).stat().st_size)
