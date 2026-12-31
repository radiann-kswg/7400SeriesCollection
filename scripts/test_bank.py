"""多座試験基板の給電分離と設定表の回帰試験。"""
import unittest
from generate_bank import design, bank_nets


class TestBank(unittest.TestCase):
    def test_sites(self):
        for count in (6, 10):
            parts, traces, vias, labels, flags = design(count)
            bank_nets(parts, count)
            for i in range(count):
                p = chr(65+i)
                self.assertEqual(parts[f"J{i+1}01"][2], [p+"VIN", p+"GND"])
                self.assertEqual(parts[f"J{i+1}06"][2], [p+f"P{k}" for k in range(24,12,-1)])
                self.assertEqual(parts[f"J{i+1}05"][2],parts[f"J{i+1}06"][2])
                for k in range(1,25):
                    self.assertEqual(parts[f"TP{i+1}{k:02}"][2],[p+f"P{k}"])
            parts["J201"][2][1]="AGND"
            with self.assertRaises(ValueError):
                bank_nets(parts,count)

    def test_nonstandard(self):
        for count in (1, 5, 8, 11):
            with self.assertRaises(ValueError):
                design(count)


if __name__=="__main__":
    unittest.main()
