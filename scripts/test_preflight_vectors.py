"""公開する端子レベルの例と、不完全な測定記録の拒否を検査する。"""
import unittest
from preflight_vectors import alu, cla, product, vectors, score


class PreflightTests(unittest.TestCase):
    def test_positive_data_and_carry(self):
        self.assertEqual(alu(3, 5, 9, 0, 1)["F"], 8)
        self.assertEqual(alu(3, 5, 9, 0, 0)["F"], 9)
        self.assertEqual(alu(15, 1, 9, 0, 1)["nCO"], 0)
        self.assertEqual(alu(3, 5, 6, 1, 0)["F"], 6)
        self.assertEqual(alu(3, 5, 14, 1, 0)["F"], 7)
        self.assertEqual(alu(3, 5, 11, 1, 0)["F"], 1)
        self.assertEqual(alu(3, 3, 6, 0, 1)["EQ"], 1)
        self.assertEqual(alu(3, 3, 6, 0, 0)["EQ"], 0)

    def test_carry_levels(self):
        self.assertEqual(cla(0, 15, 0), dict(CX=0, CY=0, CZ=0, X=0, Y=1))
        self.assertEqual(cla(0, 15, 1), dict(CX=1, CY=1, CZ=1, X=0, Y=1))
        self.assertEqual(cla(15, 14, 0), dict(CX=1, CY=0, CZ=0, X=1, Y=1))

    def test_linked_addition(self):
        for a in range(16):
            for b in range(16):
                for n in (0, 1):
                    low = alu(a, b, 9, 0, n)
                    cx = cla(low["X"], low["Y"], n)["CX"]
                    self.assertEqual(cx, low["nCO"])
                    self.assertEqual(low["F"] + 16*(1-cx), a+b+1-n)

    def test_product(self):
        self.assertEqual(product(15, 15), (14, 1))
        self.assertEqual(product(3, 5), (0, 15))
        for a in range(16):
            for b in range(16):
                hi, lo = product(a, b)
                self.assertEqual(hi*16 + lo, a*b)

    def test_pin_order(self):
        row = next(vectors("SN74S182N"))
        self.assertEqual(row["input_pins"], "1 2 3 4 5 6 13 14 15")
        self.assertEqual(row["output_pins"], "7 9 10 11 12")
        self.assertEqual(row["expect"], "01011")
        for part, expected in (("SN74284N", "1110"), ("SN74285N", "0001")):
            row = list(vectors(part))[-1]
            self.assertEqual(row["input_pins"], "1 2 3 4 5 6 7 13 14 15")
            self.assertEqual(row["drive"], "1111111001")
            self.assertEqual(row["output_pins"], "9 10 11 12")
            self.assertEqual(row["expect"], expected)

    def test_all_alu_selections(self):
        # SDLS136 Table 2 の正論理の機能から F を別計算する。
        for a in range(16):
            for b in range(16):
                logic = [~a, ~(a|b), ~a & b, 0, ~(a&b), ~b, a^b, a & ~b,
                         ~a | b, ~(a^b), b, a&b, 15, a | ~b, a|b, a]
                arith = [a, a|b, a|(15-b), -1, a+(a & ~b), (a|b)+(a & ~b),
                         a-b-1, (a & ~b)-1, a+(a&b), a+b, (a|(15-b))+(a&b),
                         (a&b)-1, a+a, (a|b)+a, (a|(15-b))+a, a-1]
                for s in range(16):
                    for n in (0, 1):
                        self.assertEqual(alu(a,b,s,1,n)["F"], logic[s] & 15)
                        low = alu(a,b,s,0,n)
                        self.assertEqual(low["F"], (arith[s]+1-n) & 15)
                        self.assertEqual(low["nCO"], cla(low["X"],low["Y"],n)["CX"])

    def test_capture(self):
        rows = list(vectors("SN74284N"))
        self.assertEqual(len(rows), 256)
        self.assertFalse(score("SN74284N", rows))
        for row in rows:
            row["measured"] = row["expect"]
        self.assertTrue(score("SN74284N", rows))
        self.assertFalse(score("SN74284N", rows[:-1]))
        self.assertFalse(score("SN74284N", rows + rows[:1]))
        rows[0]["measured"] = rows[0]["expect"] = "1111"
        self.assertFalse(score("SN74284N", rows))


if __name__ == "__main__":
    unittest.main()
