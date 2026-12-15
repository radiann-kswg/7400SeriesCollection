"""端子図の範囲、照合記録、再生成を検査する。"""
import unittest
from xml.etree import ElementTree

from make_pin_diagrams import ROOT, check_package, draw, load, parse, update


class PinDiagramsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["part"]: r for r in load(ROOT / "docs/design/pinouts.json")}
        cls.gate = cls.rows["74x00"]
        cls.quip = cls.rows["74x481"]

    def test_all_sources_render(self):
        for row in self.rows.values():
            with self.subTest(part=row["part"]):
                svg = ElementTree.fromstring(draw(row))
                self.assertIn(row["variant"], svg.findtext("{*}title"))
                self.assertTrue(svg.findtext("{*}desc"))

    def test_reject_ambiguous_connections(self):
        for change in ({"pins": self.gate["pins"] + " 1:B:input"},
                       {"pins": "1:NC:nc 7:GND:ground 14:VCC:power", "wires": ["1|信号"]},
                       {"wires": ["1,1|重複"]}, {"wires": ["15|範囲外"]},
                       {"package": "SOIC-14"}, {"package": "TO-5-12"},
                       {"page": 0}, {"confidence": 84}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                parse(self.gate | change)

    def test_is_dip(self):
        check_package({}, self.gate)
        check_package({"isDIP": True}, self.gate)
        check_package({"isDIP": None}, self.quip)
        for value, row in ((None, self.gate), (False, self.quip), (False, self.gate), ("true", self.gate)):
            with self.assertRaises(ValueError):
                check_package({"isDIP": value}, row)

    def test_quip_stagger(self):
        svg = ElementTree.fromstring(draw(self.quip))
        pads = [c for c in svg.findall("{*}circle") if c.get("r") == "6"]
        self.assertEqual(len(pads), 48)
        self.assertEqual([pads[i].get("cx") for i in [0, 1, 47, 46]], ["204", "184", "412", "432"])
        self.assertEqual(pads[0].get("cy"), pads[47].get("cy"))
        self.assertEqual(pads[1].get("cy"), pads[46].get("cy"))

    def test_regenerate_and_hold(self):
        text = "# 例\n\n## 資料を開く\n\n出典\n\n## 動作\n\n- [ ] **ピン配置**（DIP/SOIC/TSSOP など）\n"
        result = update(text, self.gate)
        self.assertEqual(result, update(result, self.gate))
        self.assertIn("[x] **ピン配置**", result)
        pending = update(result, None, "照合待ち")
        self.assertNotIn("pinout.svg", pending)
        self.assertEqual(pending, update(text, None, "照合待ち"))
        partial = update(result, self.rows["74x334"])
        self.assertIn("入力記号の確定を保留", partial)
        self.assertIn("23 `IN*`", partial)
        with self.assertRaises(ValueError):
            parse(self.rows["74x334"] | {"wires": ["23|信号"]})
        self.assertIn("[ ] **ピン配置**", partial)
