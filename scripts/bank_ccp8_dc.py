"""Compare saved BANK6C pours with the lumped R5 cases. KiCad Python + SciPy."""
from pathlib import Path
import pcbnew as pcb
from bench_voltage_drop import plane

ROOT = Path(__file__).resolve().parents[1]/"pcb-demo/_bank/BANK6C"


def report(path):
    board=pcb.LoadBoard(str(path.resolve()))
    fps={fp.GetReference():fp for fp in board.GetFootprints()}

    def pad(ref,number):
        return fps[ref].FindPadByNumber(str(number))

    print("site,return,grid_mm,source_sq,return_sq,tracks_sq,Cu25_mOhm,Cu70_mOhm,V25_4950,V70_4950,V70_5000")
    for site,ref,pin in (("A","J114",2),("B","J204",8),("B","J204",9)):
        n=1 if site=="A" else 2
        # Sum both feed segments for B and bound all supply track branches
        # by charging the entire test current to them, including the bypasses.
        # H, TP and the unused 300-mil column carry no series DUT current.
        tracks=0.
        for t in board.GetTracks():
            key=t.GetNetname()
            if isinstance(t,pcb.PCB_VIA) or not key.startswith("/"+site):
                continue
            net=key[2:]
            if net in ("VIN","VF","VP","VM","VIC") or (
                    site=="A" and net in ("P12","P24") and t.GetWidth()==850000):
                tracks+=t.GetLength()/t.GetWidth()
        assert tracks>0
        for step in (.5,.25):
            pos=plane(board,site+"VCC",pad(f"J{n}02",2),pad(f"R{n}93",1),step)
            neg=plane(board,site+"GND",pad(f"J{n}01",2),pad(ref,pin),step)
            squares=pos+neg+tracks
            def volts(temp,thickness,switch,rs):
                cu=squares*.017241*(1+.00393*(temp-20))/thickness
                # A: extra 50 mOhm for the two links. B: no patch, divider
                # current is after R93. 150 mA disabled + 9 mA for dividers.
                total,sensed,links=(.270,.220,.050) if site=="A" else (.165,.159,0)
                drop=total*(cu+switch+.100)+sensed*(rs+links)
                return 1000*cu,4.95-drop
            cold,v1=volts(25,35,.180+.060+.095,.101)
            hot,v2=volts(70,30,.180+.120+.135,.105)
            print(site,ref+"."+str(pin),step,*[round(v,6) for v in (pos,neg,tracks,cold,hot,v1,v2,v2+.05)],sep=",")


if __name__=="__main__":
    report(ROOT/"BANK6C.kicad_pcb")
