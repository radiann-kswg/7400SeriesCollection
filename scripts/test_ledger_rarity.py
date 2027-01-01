"""非公開の入手履歴と同型の架空データで v2 の出力を検査する。"""
import json
from pathlib import Path
import tempfile
import unittest

from ledger_rarity import sync


class LedgerTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.private = self.root / "getstarting"
        self.history = self.private / "7400_series_ic_collection_acquisition_history.json"
        self.master = self.root / "overview/7400_series_ic_overview.json"
        self.proof = self.private / "rarity-evidence/subrarity.json"
        self.view = self.private / "rarity.html"
        self.item = {"ItemState": "photo", "PhotoCount": 3, "FakeCaution": None, "isConfirmated": None}
        self.old = [{"PartNumber": "74x00", "Comments": ["private-note"],
                     "GottenItemsMN_CMOS": [], "GottenItemsMN_TTL": ["DEMO-N"],
                     "GottenItemsMN_Other": [], "GottenItemsMaker": {"DEMO-N": ["A", "B"]},
                     "GottenItemsCheck": {"DEMO-N": self.item}}]
        self.assessment = {"PartNumber": "74x00", "MPN": "DEMO-N", "Manufacturer": "A",
                           "Package": "PDIP", "Lifecycle": "obsolete", "CheckedOnJST": "2026-12-16",
                           "Sources": ["https://example.org/notice"], "Reason": "終息通知",
                           "SubRarity": "Abolition(R+)"}
        self.put(self.master, [{"PartNumber": "74x00", "Rarity": "Rare"}])
        self.put(self.history, self.old)
        self.put(self.proof, [self.assessment])

    def put(self, file, value):
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def test_conditional_master_and_archived_maker(self):
        self.put(self.master, [{"PartNumber": "74x00", "Rarity": "LegendaryNerd(LU)"}])
        self.put(self.proof, [dict(self.assessment, SubRarity="Archived(XU)", Reason="廃盤・世界的に入手不能（テスト）")])
        sync(self.root, apply=True)
        row, = json.loads(self.history.read_bytes())
        self.assertEqual(row["Rarity"], "LegendaryNerd(LU)")
        self.assertEqual(row["GottenItemsCheck"]["DEMO-N"]["SubRarity"], {"A": "Archived(XU)", "B": None})
        self.assertFalse(sync(self.root))

    def test_tesla_uses_exact_number(self):
        self.history = self.history.rename(self.private / "tesla_mh_series_ic_collection_acquisition_history.json")
        self.master = self.master.rename(self.master.parent / "tesla_mh_series_ic_overview.json")
        self.old[0]["PartNumber"] = self.assessment["PartNumber"] = "MH74ALS00"
        self.put(self.history, self.old)
        self.put(self.proof, [self.assessment])
        self.put(self.master, [{"PartNumber": "MH74ALS00", "LogicNumber": "74x00", "Rarity": "Rare"}])
        sync(self.root, apply=True)
        row, = json.loads(self.history.read_bytes())
        self.assertEqual(row["Rarity"], "Rare")
        self.assertIn("TeslaMH", self.view.read_text(encoding="utf-8"))
        self.assertFalse(sync(self.root))

    def test_migration_keeps_old_fields_and_separates_makers(self):
        before = self.history.read_bytes()
        self.assertTrue(sync(self.root))
        self.assertEqual(before, self.history.read_bytes())
        self.assertFalse(self.view.exists())
        sync(self.root, apply=True)
        row, = json.loads(self.history.read_text(encoding="utf-8"))
        self.assertEqual(row.pop("LedgerVersion"), 2)
        self.assertEqual(row.pop("Rarity"), "Rare")
        self.assertEqual(row["GottenItemsCheck"]["DEMO-N"].pop("SubRarity"),
                         {"A": "Abolition(R+)", "B": None})
        self.assertEqual(row, self.old[0])
        backup, = (self.private / ".temp").rglob(self.history.name)
        self.assertEqual(backup.read_bytes(), before)
        self.assertFalse(sync(self.root))

    def test_invalid_evidence_rejected_before_writing(self):
        for change in ({"SubRarity": "Common"}, {"SubRarity": "Rare+"}, {"MPN": "DEMO-N.A"}, {"Sources": []},
                       {"Manufacturer": "C"}, {"Sources": ["javascript:alert(1)"]},
                       {"CheckedOnJST": "yesterday"}, {"Package": ""}, {"Reason": ""},
                       {"SubRarity": None, "Package": ""}, {"Package": "外形未照合"},
                       {"SubRarity": "Abolition(R+)", "Lifecycle": "active"}):
            with self.subTest(change=change):
                self.put(self.proof, [{**self.assessment, **change}])
                with self.assertRaises(ValueError):
                    sync(self.root, apply=True)
        self.put(self.proof, [self.assessment, self.assessment])
        with self.assertRaises(ValueError):
            sync(self.root, apply=True)
        self.assertEqual(json.loads(self.history.read_bytes()), self.old)

    def test_html_separates_unassessed_held_and_graded_without_private_notes(self):
        self.old[0]["GottenItemsMaker"]["DEMO-N"].append("(未特定:<logo>)")
        self.put(self.history, self.old)
        sync(self.root, apply=True)
        html = self.view.read_text(encoding="utf-8")
        for word in ("Rare", "Abolition(R+)", "未査定", "保留", "終息通知", "&lt;logo&gt;", "メーカー未特定"):
            self.assertIn(word, html)
        self.assertNotIn("private-note", html)
        self.assertNotIn("<logo>", html)
        self.view.write_text("old", encoding="utf-8")
        self.assertTrue(sync(self.root))

    def test_unidentified_held_and_missing_master_distinct_from_unknown(self):
        self.old[0].pop("GottenItemsMaker")
        self.put(self.history, self.old)
        self.put(self.proof, [])
        self.put(self.master, [])
        sync(self.root, apply=True)
        row, = json.loads(self.history.read_bytes())
        self.assertNotIn("Rarity", row)
        self.assertEqual(row["GottenItemsCheck"]["DEMO-N"]["SubRarity"], {"(未特定)": None})
        self.assertIn("マスター未収録", self.view.read_text(encoding="utf-8"))
        self.put(self.master, [{"PartNumber": "74x00", "Rarity": None}])
        sync(self.root, apply=True)
        self.assertIn("Unknown(-)", self.view.read_text(encoding="utf-8"))
        self.assertIsNone(json.loads(self.history.read_bytes())[0]["Rarity"])

    def test_rejects_stale_enum(self):
        self.put(self.root / "schemas/rarity.enum.json", {"enum": ["Common"]})
        with self.assertRaises(ValueError):
            sync(self.root, apply=True)
        self.assertEqual(json.loads(self.history.read_bytes()), self.old)

    def test_other_series_use_their_own_family_names_and_empty_grades(self):
        for series, families in (("4000", ("B", "UB", "Other")), ("various_dip", ("Other",)),
                                 ("K1", ("CMOS", "TTL", "Other"))):
            with self.subTest(series=series):
                folder = self.root / series
                key = f"{series}_series_ic"
                history = folder / f"getstarting/{key}_collection_acquisition_history.json"
                number = "К199ЛА9" if series == "K1" else "4001"
                row = {"PartNumber": number, "GottenItemsCheck": {"DEMO": self.item}}
                for family in families:
                    row["GottenItemsMN_" + family] = ["DEMO"] if family == families[0] else []
                self.put(history, [row])
                self.put(folder / f"overview/{key}_overview.json", [{"PartNumber": number, "Rarity": ""}])
                self.assertTrue(sync(folder, apply=True))
                self.assertFalse(sync(folder))
                migrated, = json.loads(history.read_bytes())
                self.assertEqual(migrated["Rarity"], "")
                self.assertEqual(migrated["GottenItemsCheck"]["DEMO"]["SubRarity"], {"(未特定)": None})

    def test_lost_evidence_and_unidentified_makers_cannot_override_a_grade(self):
        sync(self.root, apply=True)
        saved = self.history.read_bytes()
        self.put(self.proof, [])
        with self.assertRaises(ValueError):
            sync(self.root, apply=True)
        self.assertEqual(self.history.read_bytes(), saved)
        self.old[0]["GottenItemsMaker"] = {}
        self.put(self.history, self.old)
        self.put(self.proof, [{**self.assessment, "Manufacturer": "(未特定)"}])
        with self.assertRaises(ValueError):
            sync(self.root, apply=True)

    def test_enum_identifiers_are_zero_loss(self):
        from ledger_rarity import ENUM
        from enum import Enum
        names, values = ENUM["x-enumNames"], ENUM["enum"]
        self.assertEqual(len(set(names)), 11)
        self.assertTrue(all(name.isidentifier() for name in names))
        rarity = Enum("Rarity", dict(zip(names, values, strict=True)))
        self.assertEqual(len(rarity), 11)
        self.assertEqual(rarity.NormalPlus.value, "Normal+")
        self.assertEqual(rarity.Abolition.value, "Abolition(R+)")
        self.assertEqual(rarity.LegendaryNerd.value, "LegendaryNerd(LU)")
        self.assertEqual(rarity.Archived.value, "Archived(XU)")

    def test_explicit_order_code_evidence_is_independent_of_master_coverage(self):
        self.put(self.master, [])
        sync(self.root, apply=True)
        row, = json.loads(self.history.read_bytes())
        self.assertNotIn("Rarity", row)
        self.assertEqual(row["GottenItemsCheck"]["DEMO-N"]["SubRarity"]["A"], "Abolition(R+)")
        page = self.view.read_text(encoding="utf-8")
        self.assertIn("マスター未収録", page)
        self.assertNotIn('data-different="1"', page)
        self.assertIn('data-missing="1"', page)

    def test_unconfirmed_and_unknown_cannot_receive_grades(self):
        self.item["ItemState"] = "received"
        self.put(self.history, self.old)
        with self.assertRaises(ValueError):
            sync(self.root, apply=True)
        self.item["ItemState"] = "owner"
        self.put(self.history, self.old)
        self.put(self.master, [{"PartNumber": "74x00", "Rarity": None}])
        with self.assertRaises(ValueError):
            sync(self.root, apply=True)
        self.assertEqual(json.loads(self.history.read_bytes()), self.old)
