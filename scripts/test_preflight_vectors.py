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

    def test_extra_boards(self):
        for part, count, first in [
            ("SN74ALS05AN", 64, "111111"), ("CD74HCT154E", 64, "0"+"1"*15),
            ("SN74ALS521N", 131072, "0"), ("SN74ALS760N", 1024, "00000000"),
            ("SN74HC193N", 97, "000011"), ("TC74HC173AP", 129, "0000"),
        ]:
            rows = vectors(part)
            self.assertEqual(next(rows)["expect"], first)
            self.assertEqual(1+sum(1 for _ in rows), count)

    def test_clock_sequences(self):
        state = None
        for row in vectors("SN74HC193N"):
            d = dict(zip(map(int, row["input_pins"].split()), map(int, row["drive"])))
            if d[14]:
                state = 0
            elif not d[11]:
                state = sum(d[k] << i for i, k in enumerate([15, 1, 10, 9]))
            elif not prev[5] and d[5]:
                state = (state + 1) % 16
            elif not prev[4] and d[4]:
                state = (state - 1) % 16
            prev = d
            self.assertTrue(d[4] or d[5])
            co = int(state != 15 or d[5])
            bo = int(bool(state) or d[4])
            self.assertEqual(row["expect"], "".join(str(state >> i & 1) for i in [1,0,2,3])+str(co)+str(bo))
        for row in vectors("TC74HC173AP"):
            d = dict(zip(map(int, row["input_pins"].split()), map(int, row["drive"])))
            if d[15]:
                state = "0000"
            elif d[7] and not prev[7] and not (d[9] or d[10]):
                state = "".join(str(d[k]) for k in [14,13,12,11])
            self.assertEqual(row["expect"], "ZZZZ" if d[1] or d[2] else state)
            prev = d

    def test_output_order_and_enable(self):
        decode = list(vectors("CD74HCT154E"))
        for i, row in enumerate(decode):
            self.assertEqual(row["expect"].count("0"), int(i < 16))
            if i < 16:
                self.assertEqual(row["expect"][i], "0")
        drivers = list(vectors("SN74ALS760N"))
        self.assertEqual(drivers[1]["expect"], "00000001")
        self.assertEqual(drivers[256]["expect"], "11110000")
        self.assertEqual(drivers[512]["expect"], "00001111")
        self.assertEqual(sum(r["expect"]=="0" for r in vectors("SN74ALS521N")), 256)

    def test_oscillator_and_decimal(self):
        osc = list(vectors("SN74S124N"))
        self.assertEqual([(r["drive"], r["expect"]) for r in osc],
                         [("11","11"), ("01","F1"), ("11","11"), ("10","1F"), ("00","FF"), ("11","11")])
        self.assertEqual(osc[0]["input_pins"], "6 11")
        self.assertEqual(osc[0]["output_pins"], "7 10")
        dec = list(vectors("SN74141N"))
        self.assertEqual(len(dec), 16)
        for d, row in enumerate(dec):
            self.assertEqual(row["drive"], "".join(str(d >> i & 1) for i in (0,3,1,2)))
            self.assertEqual(row["expect"].count("S"), int(d < 10))
            self.assertEqual(row["expect"].count("O"), 10-int(d < 10))
            if d < 10:
                self.assertEqual(row["output_pins"].split()[row["expect"].index("S")],
                                 "16 15 8 9 13 14 11 10 1 2".split()[d])

    def test_counter_and_register_pins(self):
        r = list(vectors("SN74LS93N"))
        self.assertEqual(r[0]["input_pins"], "1 2 3 14")
        self.assertEqual(r[0]["output_pins"], "8 9 11 12")
        self.assertEqual(r[2]["expect"], "0001")
        self.assertEqual(r[6]["expect"], "0100")
        self.assertEqual(r[-1]["expect"], "0000")
        r = list(vectors("SN74LS169BN"))
        self.assertEqual(r[0]["output_pins"], "11 12 13 14 15")
        self.assertEqual(r[0]["expect"], "00001")
        self.assertIn(("11110","00001"), list(zip([x["expect"] for x in r], [x["expect"] for x in r[1:]])))
        ram = list(vectors("CD74HC670E"))
        self.assertEqual(ram[0]["expect"], "ZZZZ")
        self.assertEqual(ram[0]["output_pins"], "6 7 9 10")
        self.assertEqual({v["expect"] for v in ram}, {f"{i:04b}" for i in range(16)} | {"ZZZZ"})
        memory = {}
        for row in ram:
            lv = dict(zip(row["input_pins"].split(), row["drive"]))
            if lv["12"] == "0":
                memory[lv["13"]+lv["14"]] = lv["3"]+lv["2"]+lv["1"]+lv["15"]
            self.assertEqual(row["expect"], "ZZZZ" if lv["11"]=="1" else memory[lv["4"]+lv["5"]])

    def test_one_shot_edges(self):
        r = list(vectors("SN74LS221N"))
        self.assertEqual(r[0]["input_pins"], "1 2 3 9 10 11")
        self.assertEqual(r[0]["output_pins"], "4 5 12 13")
        self.assertEqual([v["expect"] for v in r if "P" in v["expect"]],
                         ["N01P", "N01P", "1PN0", "1PN0", "NPNP"])

    def test_bus_direction_and_release(self):
        rows = list(vectors("SN74HC245N"))
        for forward in (0,1):
            transfers = [r for r in rows if r["drive"][0]==str(forward) and r["drive"][-1]=="0"]
            self.assertEqual(len(transfers), 256)
            for row in transfers:
                a, b = row["drive"][1:9], row["drive"][9:17][::-1]
                self.assertEqual(b if forward else a, "-"*8)
                self.assertEqual(row["expect"][:8], row["expect"][8:][::-1])
                self.assertEqual(row["expect"][:8], a if forward else b)
        for r in vectors("SN74LS299N"):
            driven = dict(zip(r["input_pins"].split(), r["drive"]))
            if any(driven[i] != "-" for i in "4 5 6 7 13 14 15 16".split()):
                self.assertTrue(all(driven[i]=="1" for i in ("1","2","3","19")))
    def test_comparison_options(self):
        r = list(vectors("74F582"))
        self.assertEqual(len(r), 406)
        self.assertEqual(r[0]["output_pins"], "13 14 16 17")
        self.assertEqual(r[-1]["expect"], "1001")  # 15 -> units 5, F2 F3 F1 F0
        for row in r[:400]:
            p = {int(i):int(v) for i,v in zip(row["input_pins"].split(),row["drive"])}
            a = sum(p[k]<<i for i,k in enumerate((19,20,21,4)))
            b = sum(p[k]<<i for i,k in enumerate((18,22,1,3)))
            f = (a-b-1+p[5] if p[2] else a+b+p[5]) % 10
            self.assertEqual(row["expect"], "".join(str(f>>i&1) for i in (2,3,1,0)))
        cells = {}
        for row in vectors("SN74ALS218"):
            p = dict(zip(map(int,row["input_pins"].split()),row["drive"]))
            word = row["drive"][-8:]
            addr = row["drive"][:5]
            if p[7]=="1":
                self.assertEqual(word, "--------")
            if p[8]==p[9]=="0":
                if p[7]=="0":
                    self.assertNotIn("-", word)
                    cells[addr] = word
                else:
                    self.assertEqual(row["expect"], cells[addr])
        self.assertEqual(len(cells), 32)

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
