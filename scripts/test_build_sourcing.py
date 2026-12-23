"""build_sourcing.py の検査。架空の台帳で、公開の粒度（季節・価格帯・店名の伏せ方）を確かめる。"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import build_sourcing as bs

VENDORS = {
    "Vendors": [
        {"Id": "shop", "Ledger": ["架空電子"], "Name": "架空電子", "Region": "日本", "Channel": "部品店", "Kind": "single"},
        {"Id": "ebay", "Ledger": ["eBay(国際通販)"], "Name": "eBay（出品者との対応は未確認）", "Channel": "eBay", "Kind": "unknown"},
        {"Id": "ebay-bag", "Ledger": ["架空の袋"], "Name": "Bag Store", "Channel": "eBay の業者ストア", "Kind": "grabbag"},
    ],
    "Business": [{"Id": "ebay-shop", "Name": "Chip Shop"}],
    "Fixed": [
        {"Id": "ebay-individual", "Name": "eBay 個人出品"},
        {"Id": "ebay-unconfirmed", "Name": "eBay（出品者の区分は未確認）"},
        {"Id": "ebay-withheld", "Name": "eBay の業者ストア（店名は載せない）"},
    ],
}


def check(state="photo", caution=None, confirmed=None):
    return {"ItemState": state, "FakeCaution": caution, "isConfirmated": confirmed}


LEDGER = [
    {"PartNumber": "74x00", "GetStartingECS_JP": ["架空電子", "架空の袋"], "Comments": ["個人的なメモ 2025-08-01"],
     "GottenItemsMN_CMOS": ["74HC00AP"], "GottenItemsMN_TTL": ["SN74LS00N"],
     "GottenItemsMaker": {"74HC00AP": ["TOSHIBA"], "SN74LS00N": ["(未特定:ロゴ不鮮明)"]},
     "GottenItemsCheck": {"74HC00AP": check(caution=False, confirmed=True), "SN74LS00N": check()}},
    {"PartNumber": "74x34", "GetStartingECS_JP": ["eBay(国際通販)"], "Comments": None,
     "GottenItemsMN_TTL": ["SN74LS34N"], "GottenItemsCheck": {"SN74LS34N": check(caution=True)}},
    {"PartNumber": "74x82", "GetStartingECS_JP": ["eBay(国際通販)"], "Comments": None,
     "GottenItemsMN_TTL": ["SN7482N"], "GottenItemsCheck": {"SN7482N": check()}},
    {"PartNumber": "74x93", "GetStartingECS_JP": ["eBay(国際通販)"], "Comments": None,
     "GottenItemsMN_TTL": ["SN74LS93N"], "GottenItemsCheck": {"SN74LS93N": check()}},
]
NOTES = {"Orders": [
    {"OrderDateJST": "2025-08-17", "Vendor": "架空電子", "Kind": "single", "FxJPY": 1,
     "Items": [{"PartNumber": "74x00", "OrderedMPN": "TC74HC00AP(F)", "UnitPrice": 40}]},
    {"OrderDateJST": "2026-01-05", "Vendor": "eBay(国際通販)", "Kind": "single", "FxJPY": 150,
     "Store": "Chip Shop", "StoreId": "chip_shop", "StoreRegion": "架空国", "SellerKind": "business",
     "Items": [{"PartNumber": "74x34", "OrderedMPN": "SN74LS34N", "UnitPrice": 1.0},
               {"PartNumber": "74x82", "OrderedMPN": "SN74LS82N", "UnitPrice": 3.0}]},
    {"OrderDateJST": "2025-12-01", "Vendor": "eBay(国際通販)", "Kind": "single", "FxJPY": 150,
     "SellerKind": "individual", "Items": [{"PartNumber": "74x93", "OrderedMPN": "74LS93N", "UnitPrice": 0.3}]},
    {"OrderDateJST": "2025-09-04", "Vendor": "架空の袋", "Kind": "grabbag", "FxJPY": 150,
     "Items": [{"PartNumber": None, "OrderedMPN": "GRAB BAG", "UnitPrice": 50, "LotSize": 400}]},
]}
HISTORY = {"Orders": [
    {"OrderDateJST": "2026-12-17", "Vendor": "架空電子", "OrderNumber": "A-123",
     "Items": [{"PartNumber": "74x00", "OrderedMPN": "SN74LS00N", "UnitPriceJPY": 120, "ItemState": "unreceived"}]},
]}


def run(args):
    with contextlib.redirect_stdout(io.StringIO()):
        return bs.main(args)


class SeasonAndPrice(unittest.TestCase):
    def test_season(self):
        self.assertEqual(bs.season("2025-03-01"), "2025春")
        self.assertEqual(bs.season("2025-08-31"), "2025夏")
        self.assertEqual(bs.season("2025-11-30"), "2025秋")
        self.assertEqual(bs.season("2025-12-01"), "2025冬(年末～年始)")
        self.assertEqual(bs.season("2026-02-28"), "2025冬(年末～年始)")

    def test_price_band(self):
        self.assertEqual(bs.price_band(50), "〜50円")
        self.assertEqual(bs.price_band(51), "50〜300円")
        self.assertEqual(bs.price_band(301), "300円〜")
        self.assertIsNone(bs.price_band(None))


class Build(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name) / "repo"
        (root / "getstarting" / ".wip").mkdir(parents=True)
        (root / "sourcing").mkdir()
        (root / "sourcing" / "vendors.json").write_text(json.dumps(VENDORS, ensure_ascii=False), encoding="utf-8")
        private = root / "getstarting"
        (private / "7400_series_ic_collection_acquisition_history.json").write_text(
            json.dumps(LEDGER, ensure_ascii=False), encoding="utf-8")
        (private / "7400_series_ic_collection_order_history.json").write_text(
            json.dumps(HISTORY, ensure_ascii=False), encoding="utf-8")
        (private / ".wip" / "2026-01-01_sourcing_order_notes.json").write_text(
            json.dumps(NOTES, ensure_ascii=False), encoding="utf-8")
        (private / ".wip" / "sourcing_review.json").write_text(json.dumps({"Items": [{
            "Vendor": "eBay(国際通販)", "OrderDateJST": "2026-01-05", "PartNumber": "74x82",
            "OrderedMPN": "SN74LS82N", "Marking": "SN7482N"}]}), encoding="utf-8")
        self.root = root
        self.assertEqual(run(["--root", str(root)]), 0)
        self.text = (root / "sourcing" / "dip_ic_sourcing.json").read_text(encoding="utf-8")
        self.parts = {p["PartNumber"]: p for p in json.loads(self.text)["Parts"]}

    def tearDown(self):
        self.tmp.cleanup()

    def route(self, part, vendor):
        return next(r for r in self.parts[part]["Routes"] if r["Vendor"] == vendor)

    def test_single_order_gets_season_band_and_marking(self):
        item = self.route("74x00", "shop")["Items"][0]
        self.assertEqual(item, {"MPN": "TC74HC00AP(F)", "Season": "2025夏", "PriceBand": "〜50円",
                                "Marking": "74HC00AP", "Match": "notation"})

    def test_k1_preserves_old_order_only_with_exact_mpn_and_corresponding_number(self):
        original = NOTES["Orders"][0]
        old = {"PartNumber": "74x00", "OrderedMPN": "К199ЛА9 (K199LA9)"}
        row = {"PartNumber": "К199ЛА9", "GetStartingECS_JP": ["架空電子"],
               "GottenItemsMN_Other": ["K199LA9/К199ЛА9"],
               "GottenItemsCheck": {"K199LA9/К199ЛА9": check()}}
        b = bs.Builder(VENDORS, overview_7400=[dict(PartNumber="74x00", CompatiblePartNumbers=["К199ЛА9"])])
        b.add_ledger("7400", LEDGER)
        b.add_ledger("K1", [row])
        b.add_order(dict(original, Items=[old, dict(old, PartNumber="74x34"), *original["Items"]]))
        parts = {p["PartNumber"]: p for p in b.export()["Parts"]}
        self.assertEqual(parts["К199ЛА9"]["Series"], "K1")
        self.assertEqual(parts["К199ЛА9"]["Routes"][0]["Items"][0]["Marking"], "K199LA9/К199ЛА9")
        self.assertEqual(parts["74x00"]["Routes"][0]["Items"][0]["Marking"], "74HC00AP")
        self.assertEqual(len(b.report["order_mpn_missing"]), 1)
        self.assertEqual(bs.guess_series("К199ЛА9"), "K1")
        self.assertEqual(bs.guess_series("К555ЛА3"), "K1")
        self.assertEqual(bs.guess_series("КМ155ЛП8"), "K1")
        self.assertNotEqual(bs.guess_series("К5550ЛА3"), "K1")
        self.assertIn("# 型番別（K1）", bs.render_markdown(b.export(), None))
        card = self.root / "hw/cards/test/card.json"
        card.parent.mkdir(parents=True)
        card.write_text(json.dumps({"components": [{"part": "74x00", "device": "SN7400N"}]}), encoding="utf8")
        data = dict(b.export(), Parts=[parts["К199ЛА9"]])
        bom = bs.build_bom(self.root, data, b.related)
        part = bom["Cards"][0]["Parts"][0]
        self.assertEqual((part["Status"], part["OwnedAlternatives"]), ("none", []))
        self.assertEqual(part["CompatiblePartNumbers"], ["К199ЛА9"])
        self.assertIn("[К199ЛА9](#part-К199ЛА9)", bs.render_markdown(data, bom))
        b.add_ledger("K1", [dict(row, PartNumber="K199ЛА9")])
        with self.assertRaises(SystemExit):
            b.export()

    def test_unreceived_order_is_left_out(self):
        self.assertEqual(len(self.route("74x00", "shop")["Items"]), 1)

    def test_unreceived_repeat_cannot_return_through_notes(self):
        b = bs.Builder(VENDORS)
        b.add_ledger("7400", LEDGER)
        repeat = {**HISTORY["Orders"][0], "Items": [{"PartNumber": "74x00", "OrderedMPN": "SN74LS00NE4"}]}
        earlier = {**repeat, "OrderDateJST": "2025-04-10"}
        b.add_orders(HISTORY, {"Orders": [earlier, repeat]})
        items = b.export()["Parts"][0]["Routes"][0]["Items"]
        self.assertEqual([i["Season"] for i in items], ["2025春"])

    def test_unreceived_k1_repeat_blocks_old_number_and_alternate_script(self):
        b = bs.Builder(VENDORS, overview_7400=[dict(PartNumber="74x00", CompatiblePartNumbers=["К199ЛА9"])])
        marking = "K199LA9/К199ЛА9"
        b.add_ledger("K1", [{"PartNumber": "К199ЛА9", "GetStartingECS_JP": ["架空電子"],
                             "GottenItemsMN_Other": [marking], "GottenItemsCheck": {marking: check()}}])
        order = HISTORY["Orders"][0]
        pending = dict(PartNumber="К199ЛА9", OrderedMPN="K199LA9", ItemState="unreceived")
        note = dict(order, Items=[dict(PartNumber="74x00", OrderedMPN="К199ЛА9 (K199LA9)")])
        earlier = dict(note, OrderDateJST="2025-04-10")
        b.add_orders({"Orders": [dict(order, Items=[pending])]}, {"Orders": [earlier, note]})
        items = b.export()["Parts"][0]["Routes"][0]["Items"]
        self.assertEqual([i["Season"] for i in items], ["2025春"])

    def test_order_without_receipt_and_unrelated_package_are_omitted(self):
        b = bs.Builder(VENDORS)
        b.add_ledger("7400", [dict(LEDGER[0], isDIP=False),
                              dict(LEDGER[1], GottenItemsCheck={"SN74LS34N": check("unreceived")})])
        b.add_orders({}, NOTES)
        b.add_ledger_only_routes()
        self.assertEqual(b.export()["Parts"], [])

    def test_grabbag_has_store_season_and_no_items(self):
        route = self.route("74x00", "ebay-bag")
        self.assertEqual((route["Kind"], route["Seasons"], route["PriceBand"]), ("grabbag", ["2025秋"], "〜50円"))
        self.assertNotIn("Items", route)

    def test_three_valued_check_is_copied(self):
        owned = {o["MPN"]: o for o in self.parts["74x00"]["Owned"]}
        self.assertIs(owned["74HC00AP"]["isConfirmated"], True)
        self.assertIsNone(owned["SN74LS00N"]["isConfirmated"])
        self.assertEqual(owned["SN74LS00N"]["Makers"], ["未特定"])

    def test_store_name_is_withheld_for_caution_and_mismatch(self):
        self.assertEqual([r["Vendor"] for r in self.parts["74x34"]["Routes"]], ["ebay-withheld"])
        item = self.route("74x82", "ebay-withheld")["Items"][0]
        self.assertEqual((item["Marking"], item["Match"]), ("SN7482N", "differs"))
        self.assertNotIn("Chip Shop", self.text)
        self.assertEqual(self.route("74x82", "ebay-withheld")["Kind"], "unknown")
        self.assertEqual(self.parts["74x82"]["Owned"][0]["SingleRoutes"], [])

    def test_notes_do_not_prove_receipt_or_substitution(self):
        b = bs.Builder(VENDORS)
        b.add_ledger("7400", LEDGER)
        for state in [None, "unreceived"]:
            b.add_order(dict(NOTES["Orders"][0], ItemState=state))
            b.add_order(dict(NOTES["Orders"][0], Items=[dict(NOTES["Orders"][0]["Items"][0], ItemState=state)]))
        b.add_order(dict(NOTES["Orders"][1], Items=[NOTES["Orders"][1]["Items"][1],
                    {"PartNumber": "74x88", "OrderedMPN": "SN7488N"}]))
        b.add_ledger_only_routes()
        self.assertFalse(any(r["Kind"] == "single" for p in b.export()["Parts"] for r in p["Routes"]))
        self.assertEqual(len(b.report["order_mpn_missing"]), 1)
        self.assertEqual(len(b.report["order_part_missing"]), 1)

    def test_no_elimination_or_substitution_across_makers(self):
        b = bs.Builder(VENDORS)
        p = {"owned": [{"MPN": "SN74HC00N"}, {"MPN": "TC74HC00AP"}]}
        hit, candidates = b.owned_entry(p, "74HC00")
        self.assertIsNone(hit)
        self.assertEqual(len(candidates), 2)
        self.assertEqual(b.owned_entry(p, "DM74HC00N"), (None, []))
        self.assertEqual(b.owned_entry(p, "SN74AHC00N"), (None, []))

    def test_received_without_marking_and_different_store(self):
        b = bs.Builder(VENDORS)
        b.add_ledger("7400", [dict(LEDGER[0], GottenItemsCheck={"SN74LS00N": check("received")})])
        item = {"PartNumber": "74x00", "OrderedMPN": "SN74LS00N"}
        b.add_order(dict(NOTES["Orders"][1], Items=[item]))
        b.add_order(dict(NOTES["Orders"][0], Items=[item]))
        b.add_ledger_only_routes()
        entries = [r for r in b.export()["Parts"][0]["Routes"] if r["Kind"] == "single"]
        self.assertEqual([r["Vendor"] for r in entries], ["shop"])
        self.assertEqual(entries[0]["Items"][0]["Match"], "received")
        self.assertNotIn("Marking", entries[0]["Items"][0])

    def test_kit_does_not_create_single_route_or_unconfirmed_part(self):
        b = bs.Builder(VENDORS)
        b.add_ledger("7400", LEDGER)
        b.add_kits({"Kits": [{"Vendor": "架空電子", "ProductName": "個人情報", "IncludedICs": [
            {"PartNumber": "74x00", "ConfirmedMPN": "74HC00AP"}, {"PartNumber": "74x77"}]}]})
        b.add_ledger_only_routes()
        parts = b.export()["Parts"]
        self.assertNotIn("個人情報", bs.dump(parts))
        self.assertNotIn("74x77", bs.dump(parts))
        self.assertEqual(parts[0]["Routes"][0]["Kind"], "kit")
        self.assertEqual(parts[0]["Owned"][0]["SingleRoutes"], [])

    def test_ebay_caution_and_bag_seasons(self):
        b = bs.Builder(VENDORS)
        b.add_ledger("7400", [LEDGER[0], dict(LEDGER[1], GetStartingECS_JP=["架空の袋", bs.EBAY_LEDGER])])
        b.add_order(NOTES["Orders"][3])
        b.add_order(dict(NOTES["Orders"][3], OrderDateJST="2026-01-01"))
        b.add_order(dict(NOTES["Orders"][1], SellerKind="individual", Store="個人名"))
        b.add_ledger_only_routes()
        parts = b.export()["Parts"]
        self.assertEqual(parts[0]["Routes"][0]["Seasons"], [])
        self.assertNotIn("PriceBand", parts[0]["Routes"][0])
        self.assertEqual([r["Vendor"] for r in parts[1]["Routes"]], ["ebay-individual", "ebay-withheld"])
        self.assertNotIn("個人名", bs.dump(b.export()))

    def test_bom_requires_full_device_and_linked_marking(self):
        card = self.root / "hw/cards/test/card.json"
        card.parent.mkdir(parents=True)
        pairs = [("74x82", "SN74LS82N"), ("74x82", "SN7482N"), ("74x93", "SN74LS93"),
                 ("74x00", "SN74LS00N"), ("74x00", "74HC00AP"), ("74x34", "SN74LS34N")]
        card.write_text(json.dumps({"components": [{"part": p, "device": d} for p, d in pairs]}), encoding="utf8")
        bom = bs.build_bom(self.root, json.loads(self.text))
        rows = {r["Device"]: r for r in bom["Cards"][0]["Parts"]}
        self.assertEqual([rows[d]["Status"] for _, d in pairs],
                         ["other", "owned", "other", "owned", "owned", "single"])
        self.assertFalse(rows["SN74LS00N"]["PartRoutes"])

    def test_report_cannot_overwrite_public_or_ledger_files(self):
        for path in ["sourcing/private_sourcing_mismatch.md", "getstarting/history.json", "getstarting/.wip/notes.json"]:
            with self.assertRaises(SystemExit):
                run(["--root", str(self.root), "--report", str(self.root / path)])
            self.assertFalse((self.root / path).exists())

    def test_account_ids_and_nonpublic_strings(self):
        b = bs.Builder(VENDORS)
        b.add_ledger("7400", [dict(LEDGER[1], GottenItemsCheck={"SN74LS34N": check()})])
        b.add_order(NOTES["Orders"][1])
        result = bs.dump(b.export())
        self.assertIn("Chip Shop", result)
        self.assertNotIn("chip_shop", result)
        self.assertNotIn("EbayId", result)
        for value in ("2025/08/01", "01-12345-67890", "a@b.example", "2025年8月1日", "ebayID", "SellerID"):
            with self.assertRaises(SystemExit):
                bs.guard({"sample": value})

    def test_public_files_reject_private_ids_even_in_unused_display_fields(self):
        path = self.root / "sourcing/vendors.json"
        public = self.root / "sourcing/dip_ic_sourcing.json"
        for field, value in [("Id", "ebay-CHIP_SHOP"), ("Name", "Chip_Shop"), ("Region", "A-123")]:
            with self.subTest(field=field):
                doc = json.loads(json.dumps(VENDORS))
                doc["Business"].append({"Id": "unused", "Name": "Unused", field: value})
                path.write_text(bs.dump(doc), encoding="utf-8")
                with self.assertRaises(SystemExit) as error:
                    run(["--root", str(self.root), "--check"])
                self.assertNotIn(value.casefold(), str(error.exception).casefold())
                self.assertEqual(public.read_text(encoding="utf-8"), self.text)

    def test_previous_notes_protect_current_output_without_adding_orders(self):
        older = self.root / "getstarting/.wip/2025-12-01_sourcing_order_notes.json"
        older.write_text(bs.dump({"Orders": [{"StoreId": "EBAY-BAG"}]}), encoding="utf-8")
        with self.assertRaises(SystemExit) as error:
            run(["--root", str(self.root)])
        self.assertNotIn("ebay-bag", str(error.exception).casefold())
        self.assertEqual((self.root / "sourcing/dip_ic_sourcing.json").read_text(encoding="utf-8"), self.text)

    def test_individual_seller_and_notation(self):
        item = self.route("74x93", "ebay-individual")["Items"][0]
        self.assertEqual((item["Season"], item["Match"]), ("2025冬(年末～年始)", "notation"))

    def test_no_private_detail_in_output(self):
        for name in ("dip_ic_sourcing.json", "dip_ic_sourcing.md"):
            text = (self.root / "sourcing" / name).read_text(encoding="utf-8")
            self.assertIsNone(bs.DATE_RE.search(text))
            for word in ("A-123", "個人的なメモ", "ロゴ不鮮明", "OrderNumber"):
                self.assertNotIn(word, text)

    def test_check_mode_and_missing_ledger(self):
        self.assertEqual(run(["--root", str(self.root), "--check"]), 0)
        empty = Path(self.tmp.name) / "empty"
        (empty / "sourcing").mkdir(parents=True)
        (empty / "sourcing" / "vendors.json").write_text(json.dumps(VENDORS), encoding="utf-8")
        self.assertEqual(run(["--root", str(empty)]), 0)
        self.assertFalse((empty / "sourcing" / "dip_ic_sourcing.json").exists())


if __name__ == "__main__":
    unittest.main()
