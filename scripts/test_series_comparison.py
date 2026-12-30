import unittest

from series_comparison import match


class ComparisonTest(unittest.TestCase):
    def test_reference_only_and_multiple_targets(self):
        rows = {"74x00": {"CompatiblePartNumbers": ["133ЛА3"]}, "74x02": {},
                "74x4002": {"CompatiblePartNumbers": ["4002"]}}
        children = [[{"PartNumber": "133ЛА3", "CompatiblePartNumbers": ["74x00"]}],
                    [{"PartNumber": "MHB4002", "CompatiblePartNumbers": ["4002", "74x4002"]}], []]
        leads = [{"PartNumber": "D100D", "GenericPartNumber": "74x00"}]
        groups = match(rows, children, leads)
        self.assertEqual(groups["74x00"], [["133ЛА3"], [], [], ["D100D"]])
        self.assertEqual(groups["74x02"], [[], [], [], []])
        self.assertEqual(groups["74x4002"][1], ["MHB4002"])
        for invalid in [leads * 2, [dict(leads[0], GenericPartNumber="74x99")]]:
            with self.assertRaises(ValueError):
                match(rows, children, invalid)
        rows["74x00"].clear()
        with self.assertRaises(ValueError):
            match(rows, children, leads)
        children[0].clear()
        rows["74x00"]["CompatiblePartNumbers"] = ["133ЛА3"]
        with self.assertRaises(ValueError):
            match(rows, children, leads)
