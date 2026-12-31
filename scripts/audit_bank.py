"""Check the saved R4 design independently of the board generator's file writer."""
from pathlib import Path
import pcbnew as pcb
import audit_bench_pcba as check
import generate_bank as bank

ROOT = Path(__file__).resolve().parents[1]/"pcb-demo/_bank"


def audit(count):
    name = f"BANK{count}"
    folder = ROOT/name
    board = pcb.LoadBoard(str(folder/(name+".kicad_pcb")))
    parts = list(board.GetFootprints())
    fps = {fp.GetReference():fp for fp in parts if not fp.GetAttributes() & pcb.FP_BOARD_ONLY}
    spec = bank.design(count)[0]
    fields = bank.fields_for(spec)
    check.same(len(parts), len({fp.GetReference() for fp in parts}), name, "unique references")
    check.same(set(fps),set(spec),name,"parts")
    smt = {r:fps[r] for r in fields}
    hand = {r:fp for r,fp in fps.items() if r.startswith("J")}
    check.same((len(smt),len(hand)), (count*50,count*12),name)
    check.check_tables(folder,smt,hand,fields)
    for ref, (_, value, nets, _, _) in spec.items():
        check.same(check.pins(fps[ref]),dict(enumerate(("/"+n for n in nets),1)),ref)
        check.same(fps[ref].GetValue(),value,ref)
    for index in range(1,count+1):
        def nets(kind,seq,*expected):
            ref = f"{kind}{index}{seq:02}"
            prefix = "/"+chr(64+index)
            check.same(check.pins(fps[ref]), {j:prefix+n for j,n in enumerate(expected,1)},ref)

        nets("J",1,"VIN","GND")
        nets("J",2,"VM","VCC")
        nets("J",3,"VIC","VIC","GND","GND")
        nets("R",93,"VCC","VIC")
        nets("C",1,"VIC","GND")
        nets("J",9,*(["GND"]*12))
        for strip in (4,5,6):
            nums = range(1,13) if strip==4 else range(24,12,-1)
            nets("J",strip,*(f"P{k}" for k in nums))
        for j in range(1,25):
            nets("TP",j,f"P{j}")
            nets("R",j,f"H{j}","VCC")
            if j <= 12:
                left = check.pins(fps[f"J{index}07"])[2*j]
                right = check.pins(fps[f"J{index}08"])[2*j-1]
                check.same((left,right),tuple(f"/{chr(64+index)}P{k}" for k in (j,25-j)),j)
        for j in (1,2):
            nets("SW",j,f"W{j}",f"W{j}","GND")
            nets("R",30+j,f"W{j}","VCC")
            nets("R",32+j,f"W{j}",f"B{j}")
            nets("J",9+j,f"B{j}","GND")
        for j in (1,2,3,4):
            nets("D",j,f"K{j}","VCC")
            nets("R",40+j,f"A{j}",f"K{j}")
    paste = check.fabrication(folder/f"{name}-R4.zip", name, board)
    print(name,"SMT",len(smt),"hand",len(hand),"top paste",paste,"pins, CPL and drills OK")


if __name__ == "__main__":
    for size in (6,10):
        audit(size)
