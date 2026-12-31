"""BENCH R3 での電源路切り分け、制限抵抗の取り違え、DC 近似の回帰。"""
import unittest

import numpy as np
import pcbnew as pcb

import audit_bench_power as checks
import bench_voltage_drop as dc
import bench_supply_limits as supply
import bench_r3_screen as screen
from generate_bench_power import PARTS


class ElectricalTests(unittest.TestCase):
    def test_plane_against_rectangle_and_open(self):
        mask = np.ones((3, 7), bool)
        a, b = np.zeros_like(mask), np.zeros_like(mask)
        a[:, 0], b[:, -1] = True, True
        self.assertAlmostEqual(dc.effective(mask, a, b), 6/3)
        mask[:, 3] = False
        with self.assertRaises(ValueError):
            dc.effective(mask, a, b)

    def test_reject_unknown_ICC_and_invalid_measurements(self):
        for unknown in (None, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                dc.estimate(3, unknown, 18, 78)
        self.assertIsNone(dc.SPECS["SN74ALS218"]["icc_max_test_mA"])
        self.assertEqual(dc.SPECS["SN74ALS218"]["icc_typ_mA"], 46)

    def test_room_temperature_candidates(self):
        self.assertEqual(supply.candidate(None, 17.098), "HOLD")
        self.assertEqual(supply.candidate(220, 33.131), 350)
        self.assertEqual(supply.candidate(400, 1), "HOLD")
        self.assertEqual(supply.candidate(20, 20), 50)
        self.assertEqual(supply.candidate(20, 20.01), 100)

    def test_current_limit(self):
        for r, expected in [(60.4, (387, 436, 491)), (82, (284, 323, 369)), (120, (193, 223, 258))]:
            self.assertEqual(tuple(round(i) for i in dc.threshold(r)), expected)
        with self.assertRaises(ValueError):
            dc.threshold(0)

    def test_voltage_budget(self):
        old = dc.estimate(2, 220, 33.131, 69.763)
        new = dc.estimate(3, 220, 33.661, 75.150)
        self.assertAlmostEqual(old[1], 226.56, places=2)
        self.assertAlmostEqual(new[1], 142.61, places=2)
        self.assertLess(old[3], 4750)
        self.assertGreater(new[3], 4750)
        self.assertLess(dc.estimate(3, 220, 33.661, 75.150, burden=120)[3], 4750)
        self.assertLess(dc.estimate(3, 220, 33.661, 75.150, contact=.6)[3], 4750)

    def test_high_temperature_sensitivity(self):
        # 接点又は PTC に 120 mΩ の増分を置くと 4.95 V 入力で余裕が尽きる。
        base = dc.estimate(3, 220, 33.661, 75.150, hot=True)
        self.assertAlmostEqual(base[3], 4778.38, places=2)
        self.assertLess(dc.estimate(3, 220, 33.661, 75.150, hot=True, contact=.22)[3], 4750)
        self.assertLess(dc.estimate(3, 220, 33.661, 75.150, hot=True, burden=30)[3], 4750)

    def test_screen_includes_dual_and_noncorner_pins(self):
        names = screen.CCP8 + screen.OTHERS
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(len(names), 18)
        self.assertEqual(screen.pairs("SN74141N"), ((5, 12),))
        self.assertEqual(screen.pairs("SN74LS93N"), ((5, 10),))
        self.assertEqual(screen.pairs("SN74S124N"), ((16, 9), (15, 8)))
        self.assertTrue(7 < screen.margins(150, 17.355, 69.4)[-2] < 9)
        self.assertLess(screen.margins(160, 17.355, 69.4)[-2], 0)

    def test_vco_supply_and_sense(self):
        from generate_bench_power import design
        _, parts, _, _, _, _ = design("SN74S124N")
        self.assertEqual(parts["U1"][2][14:], ["VIC", "VIC"])
        for ref in ("TP15", "TP16", "C1", "C3"):
            self.assertEqual(parts[ref][2][0], "VIC")
        self.assertEqual(parts["R91"][1], "82k 1%")
        # A3 frame, 1.27 mm grid. Leave room for reference and value.
        for ref, part in parts.items():
            x, y = part[4]
            self.assertLessEqual(x * 1.27 + 15, 407, ref)
            self.assertLessEqual(y * 1.27 + 10, 284, ref)

    def test_dut_and_switch(self):
        for name in PARTS:
            with self.subTest(part=name):
                boards = [pcb.LoadBoard(str(base/name/(name+".kicad_pcb")))
                          for base in (checks.r2.ROOT, checks.ROOT)]
                old, new = [{f.GetReference(): f for f in board.GetFootprints()
                             if not f.GetAttributes() & pcb.FP_BOARD_ONLY} for board in boards]
                checks.circuit(old, new)
                dc.check_parts(new, name, 3)
                with self.assertRaises(ValueError):
                    dc.check_parts(new, name, 2)
                resistor = new["R91"]
                saved = resistor.GetValue()
                resistor.SetValue("120k 1%" if saved == "60k4 1%" else "60k4 1%")
                with self.assertRaises(ValueError):
                    checks.circuit(old, new)
                resistor.SetValue(saved)
                faults = [("F1", "2"), ("Q1", "3"), ("R93", "2"), ("U2", "3"), ("U2", "6"), ("TP93", "1")]
                if name == "SN74S124N":
                    faults.extend([("U1", "15"), ("C3", "1"), ("TP15", "1")])
                    delta = dc.tracks(boards[1], 3, 15) - dc.tracks(boards[1], 3, 16)
                    self.assertAlmostEqual(delta, 2.54/.85)
                    self.assertAlmostEqual(dc.auxiliary(boards[1]), 17.886, places=3)
                for ref, pin in faults:
                    p = new[ref].FindPadByNumber(pin)
                    original = p.GetNet()
                    p.SetNet(new["R93"].FindPadByNumber("1").GetNet())
                    with self.assertRaises(ValueError):
                        checks.circuit(old, new)
                    p.SetNet(original)


if __name__ == "__main__":
    unittest.main()
