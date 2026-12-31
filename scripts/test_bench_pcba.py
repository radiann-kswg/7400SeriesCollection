"""保存版から壊したコピーで PCBA 監査の検出を確認する。KiCad 同梱 Python 用。"""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
import shutil

import pcbnew as pcb

import audit_bench_pcba as checks
import generate_bench_pcba as gen


class AssemblyChecks(TestCase):
    @classmethod
    def setUpClass(cls):
        name = "SN74S182N"
        cls.folder = checks.ROOT.parent/"_preflight_pcba"/name
        cls.board = pcb.LoadBoard(str(cls.folder/(name+".kicad_pcb")))
        cls.old = pcb.LoadBoard(str(checks.ROOT/name/(name+".kicad_pcb")))
        cls.fields = gen.fields_for(gen.design(name)[1])
        cls.components = {f.GetReference(): f for f in cls.board.GetFootprints()
                          if not f.GetAttributes() & pcb.FP_BOARD_ONLY}
        cls.smt = {r: cls.components[r] for r in cls.fields}
        cls.hand = {r: f for r, f in cls.components.items() if r == "U1" or r.startswith("J")}

    def test_assembly(self):
        checks.check_tables(self.folder, self.smt, self.hand, self.fields)

    def test_reject_wrong_code_position_side_rotation_and_hand_parts(self):
        for filename, before, after in [
            ("bom.csv", "C2984676", "C15127"), ("cpl.csv", ",Top,", ",Bottom,"),
            ("cpl.csv", ",-9.270000,", ",9.270000,"), ("cpl.csv", ",180.000000", ",0.000000"),
            ("hand.csv", "U1,", "Q1,"), ("bom.csv", "Q1,", "Q1,Q1,"),
        ]:
            with self.subTest(before=before), TemporaryDirectory() as tmp:
                folder = Path(tmp)
                for src in self.folder.glob("*.csv"):
                    shutil.copy(src, folder)
                path = folder/filename
                text = path.read_text(encoding="utf-8")
                self.assertIn(before, text)
                path.write_text(text.replace(before, after, 1), encoding="utf-8")
                with self.assertRaises(ValueError):
                    checks.check_tables(folder, self.smt, self.hand, self.fields)

    def test_reject_swapped_drain_source(self):
        old = {f.GetReference(): f for f in self.old.GetFootprints() if not f.GetAttributes() & pcb.FP_BOARD_ONLY}
        checks.circuit(old, self.components)
        q = self.components["Q1"]
        source, drain = q.FindPadByNumber("2"), q.FindPadByNumber("3")
        original = source.GetNet(), drain.GetNet()
        try:
            source.SetNet(original[1])
            drain.SetNet(original[0])
            with self.assertRaises(ValueError):
                checks.circuit(old, self.components)
        finally:
            source.SetNet(original[0])
            drain.SetNet(original[1])


if __name__ == "__main__":
    main()
