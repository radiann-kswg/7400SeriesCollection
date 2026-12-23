#!/usr/bin/env python3
"""DIP IC の入手ルート一覧（公開用の派生データ）を手元の台帳から作る。

公開マスターの互換番号と、各コレクションの Git 管理外の記録を照合する。
  - 入手履歴 *_acquisition_history.json（型番ごとの入手先・実型番・三値判定）
  - 注文履歴 7400_series_ic_collection_order_history.json
  - キットの内訳 7400_series_ic_collection_kit_inventory.json
  - 注文メールから拾った控え getstarting/.wip/*_sourcing_order_notes.json
  - 注文ごとの追加照合（任意） getstarting/.wip/sourcing_review.json
出力は sourcing/ に書く（公開してよい粒度だけ。決まりは sourcing/README.md）。
  - 店の名前（eBay は業者ストアまで。個人の出品者は「eBay 個人出品」）
  - 時期は年と季節まで。価格は 1 個あたりの価格帯だけ
  - 注文番号・日付・合計額・送料・台帳のコメントは書き出さない

台帳の無い環境では何も書かずに終わる。公開済みの sourcing/*.json をそのまま使う。
"""
from __future__ import annotations

import argparse
from datetime import date as calendar_date
import json
import re
import sys
from pathlib import Path

SCHEMA = 1
KIND_LABEL = {
    "single": "単品（型番を指定して購入）",
    "grabbag": "詰め合わせ（型番指定不可）",
    "kit": "キット・セットの同梱品（型番指定不可）",
    "unknown": "その他（種別未確認・注文名と刻印の相違）",
}
KIND_ORDER = ["single", "kit", "grabbag", "unknown"]
PRICE_BANDS = [(50, "〜50円"), (300, "50〜300円"), (None, "300円〜")]
SEASON_NAMES = ["春", "夏", "秋", "冬(年末～年始)"]
SERIES_ORDER = ["7400", "4000", "K1", "VariousDIP"]
K1_RE = re.compile(r"К[А-ЯЁ]*(?:1[0-9]*|555)[А-ЯЁ]+[0-9]+[А-ЯЁ0-9]*")
RECEIVED_STATES = {"photo", "owner", "received"}
EBAY_LEDGER = "eBay(国際通販)"
DATE_RE = re.compile(r"\d{4}[-/.年]\d{1,2}[-/.月]\d{1,2}|\d{2}-\d{5}-\d{5}|\d{3}-\d{7}-\d{7}")
MPN_RE = re.compile(r"(?=.*[A-Za-zА-Я])(?=.*\d)[A-Za-zА-Я0-9_-]+(?:/[A-Za-zА-Я0-9_-]+| ?\([A-Za-z0-9-]+\))?")


def season(date: str) -> str:
    """注文日（YYYY-MM-DD）を「2025春」の形にする。12〜2 月は始まった年の冬。"""
    day = calendar_date.fromisoformat(date)
    year, month = day.year, day.month
    if 3 <= month <= 5:
        return f"{year}{SEASON_NAMES[0]}"
    if 6 <= month <= 8:
        return f"{year}{SEASON_NAMES[1]}"
    if 9 <= month <= 11:
        return f"{year}{SEASON_NAMES[2]}"
    return f"{year if month == 12 else year - 1}{SEASON_NAMES[3]}"


def season_key(text: str):
    return (int(text[:4]), SEASON_NAMES.index(text[4:]))


def price_band(unit_jpy):
    """1 個あたりの円換算額を価格帯にする。分からなければ None。"""
    if unit_jpy is None:
        return None
    for limit, label in PRICE_BANDS:
        if limit is None or unit_jpy <= limit:
            return label
    return None


def norm_mpn(text: str) -> str:
    """照合用に、空白と (F) などの括弧書きを落として大文字にする。"""
    return re.sub(r"\(.*?\)|\s", "", text or "").upper()


def mpn_aliases(text: str):
    return {norm_mpn(part) for part in (text or "").split("/") if norm_mpn(part)}


ORDER_ONLY_SUFFIX = re.compile(r"(E4|NEWF|-D\d+)$")
CORE_RE = re.compile(r"^(.*?)74([A-Z]*?)(\d+)(.*)$")


def clean_mpn(text: str) -> str:
    """商品名にだけ付く末尾（E4・NEWF・-D14、東芝の鉛フリーの F）を落とす。"""
    name = ORDER_ONLY_SUFFIX.sub("", norm_mpn(text))
    return name[:-1] if name.endswith("APF") else name


def mpn_core(text: str):
    """(ファミリ, 番号, 末尾) を返す。接頭辞（SN・TC など）は比べない。"""
    match = CORE_RE.match(clean_mpn(text))
    return (match.group(2), match.group(3), match.group(4)) if match else None


def natural_key(text: str):
    return [int(tok) if tok.isdigit() else tok for tok in re.split(r"(\d+)", text)]


def part_key(series: str, part: str):
    order = SERIES_ORDER.index(series) if series in SERIES_ORDER else len(SERIES_ORDER)
    return (order, natural_key(part))


def guess_series(part: str) -> str:
    if K1_RE.fullmatch(part):
        return "K1"
    if part.startswith("74x"):
        return "7400"
    if re.fullmatch(r"4\d{3,4}", part):
        return "4000"
    return "VariousDIP"


def load_json(path):
    path = Path(path)
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def clean_makers(values):
    out = []
    for value in values or []:
        name = value if re.fullmatch(r"[A-Z][A-Z0-9-]{0,24}", str(value)) else "未特定"
        if name not in out:
            out.append(name)
    return out


class Builder:
    def __init__(self, vendors_doc, review=None, overview_7400=()):
        self.related = {r["PartNumber"]: r["CompatiblePartNumbers"] for r in overview_7400
                        if r.get("CompatiblePartNumbers")}
        self.vendor_defs = {v["Id"]: dict(v) for v in vendors_doc["Vendors"]}
        for fixed in vendors_doc.get("Fixed", []):
            self.vendor_defs[fixed["Id"]] = dict(fixed)
        self.business = {}
        for store in vendors_doc.get("Business", []):
            self.business[store["Name"]] = store["Id"]
            self.vendor_defs[store["Id"]] = dict(store, Channel="eBay の業者ストア")
        self.review = {(r["OrderDateJST"], r["Vendor"], r["PartNumber"], r["OrderedMPN"]): r
                       for r in (review or {}).get("Items", [])}
        self.by_ledger = {}
        for vendor in vendors_doc["Vendors"]:
            for name in vendor.get("Ledger", []):
                self.by_ledger[name] = vendor
        self.comment_rules = vendors_doc.get("CommentRules", [])
        self.parts = {}      # (series, part) -> dict
        self.series_of = {}  # part -> series
        self.grab = {}       # vendor id -> {"seasons": set, "bands": set}
        self.kit_seasons = {}  # (店, 製品の型番) -> set(season)
        self.report = {"order_part_missing": [], "order_mpn_missing": [],
                       "order_mpn_ambiguous": [], "order_mpn_differs": [],
                       "store_without_order": [], "mpn_without_route": [], "unlinked": []}

    # ---- 型番と経路 ----
    def part(self, series, number):
        key = (series, number)
        if key not in self.parts:
            self.parts[key] = {"Series": series, "PartNumber": number, "routes": {},
                               "owned": [], "ledger_stores": [], "comments": [],
                               "seen_stores": set()}
            if self.series_of.setdefault(number, series) != series:
                raise SystemExit("系列間で型番が重複しています。")
        return self.parts[key]

    def route(self, part, vendor_id, kind, product=None, basis="order", ledger_name=None):
        key = (vendor_id, kind, product or "")
        if key not in part["routes"]:
            part["routes"][key] = {"Vendor": vendor_id, "Kind": kind, "Product": product,
                                   "seasons": set(), "items": {}, "band": None,
                                   "basis": basis, "ledger": ledger_name}
        route = part["routes"][key]
        if basis == "order":
            route["basis"] = "order"
        return route

    def owned_entry(self, part, mpn):
        """一致の強い順に照合。同じ段階に複数の候補があれば保留する。"""
        wanted = mpn_aliases(mpn)
        full = {clean_mpn(a) for a in wanted}
        cores = {mpn_core(a) for a in wanted} - {None}
        groups = {"exact": [], "notation": [], "family": []}
        for entry in part["owned"]:
            aliases = mpn_aliases(entry["MPN"])
            if aliases & wanted:
                groups["exact"].append(entry)
                continue
            actual = {clean_mpn(a) for a in aliases}
            same_core = any(mpn_core(a) is not None and mpn_core(a) == mpn_core(b)
                            and (a.startswith("74") or b.startswith("74"))
                            for a in actual for b in full)
            if actual & full or same_core:
                groups["notation"].append(entry)
            elif any(c[2] == "" and d and c[:2] == d[:2]
                     for c in cores for d in map(mpn_core, actual)):
                groups["family"].append(entry)
        for match, hits in groups.items():
            if hits:
                return (hits[0], match) if len(hits) == 1 else (None, hits)
        return None, []

    # ---- 入力 ----
    def add_ledger(self, series, entries):
        for entry in entries:
            if entry.get("isDIP", True) is not True:
                continue
            part = self.part(series, entry["PartNumber"])
            part["ledger_stores"] = list(entry.get("GetStartingECS_JP") or [])
            part["comments"] = [c for c in (entry.get("Comments") or []) if isinstance(c, str)]
            makers = entry.get("GottenItemsMaker") or {}
            checks = entry.get("GottenItemsCheck") or {}
            for field, values in entry.items():
                if not field.startswith("GottenItemsMN_"):
                    continue
                for mpn in values or []:
                    check = checks.get(mpn) or {}
                    if check.get("ItemState") not in RECEIVED_STATES:
                        continue
                    part["owned"].append({
                        "MPN": mpn,
                        "Family": field[len("GottenItemsMN_"):],
                        "Makers": clean_makers(makers.get(mpn)),
                        "ItemState": check.get("ItemState"),
                        "FakeCaution": check.get("FakeCaution"),
                        "isConfirmated": check.get("isConfirmated"),
                        "routes": set(),
                    })

    def ebay_vendor(self, order):
        kind = order.get("SellerKind")
        if kind == "business":
            return self.business.get(order.get("Store"), "ebay-withheld")
        if kind == "individual":
            return "ebay-individual"
        return "ebay-unconfirmed"

    def order_number(self, number, mpn):
        """旧控えの74系番号は、対応先が実型番の完全一致で一意になるときだけ読み替える。"""
        matches = []
        for other in self.related.get(number, []):
            part = self.parts.get(("K1", other))
            if part and self.owned_entry(part, mpn)[1] == "exact":
                matches.append(other)
        return matches[0] if len(matches) == 1 else number

    def add_order(self, order):
        """注文 1 件を足す。order は控えの形（OrderDateJST・Vendor・Kind・Items）。"""
        if order.get("ItemState", "received") not in RECEIVED_STATES:
            return
        ledger_name = order["Vendor"]
        vendor = self.by_ledger.get(ledger_name)
        if vendor is None:
            raise SystemExit("sourcing/vendors.json に未登録の入手先があります。")
        when = season(order["OrderDateJST"])
        fx = order.get("FxJPY") or 1
        kind = order.get("Kind", "single")
        items = [i for i in order["Items"] if i.get("ItemState", "received") in RECEIVED_STATES]
        if not items:
            return
        if kind == "grabbag":
            if vendor.get("Unlinked"):
                return
            vendor_id = vendor["Id"] if vendor["Id"] != "ebay" else None
            if vendor_id is None:
                return  # 出品者の分からない詰め合わせは、型番との対応が無いので載せない
            info = self.grab.setdefault(vendor_id, {"seasons": set(), "bands": set()})
            info["seasons"].add(when)
            for item in items:
                if item.get("UnitPrice") is not None and item.get("LotSize"):
                    info["bands"].add(price_band(item["UnitPrice"] * fx / item["LotSize"]))
                else:
                    info["bands"].add(None)
            return
        if kind == "kit":
            for item in items:
                self.kit_seasons.setdefault((ledger_name, item.get("OrderedMPN")), set()).add(when)
            return
        if kind != "single":
            return
        for item in items:
            original, mpn = item.get("PartNumber"), item.get("OrderedMPN")
            number = self.order_number(original, mpn)
            if not number or not mpn:
                continue
            label = f"{number} {mpn}（{ledger_name}）"
            series = self.series_of.get(number)
            if series is None:
                self.report["order_part_missing"].append(label)
                continue
            part = self.parts[series, number]
            part["seen_stores"].add(ledger_name)
            review = self.review.get((order["OrderDateJST"], ledger_name, original, mpn), {})
            owned, match = self.owned_entry(part, mpn)
            # 同じ番号で一つだけ残った実型番を、注文に結び付けない。
            if review.get("Marking"):
                owned = next((o for o in part["owned"] if o["MPN"] == review["Marking"]
                              and o["ItemState"] in {"owner", "photo"}), None)
                match = "differs" if owned else []
            if not owned:
                self.report["order_mpn_ambiguous" if match else "order_mpn_missing"].append(label)
                continue
            if ledger_name not in part["ledger_stores"]:
                self.report["unlinked"].append(label)
                continue
            verified = owned["ItemState"] in {"owner", "photo"}
            if not verified and match != "exact":
                self.report["unlinked"].append(label)
                continue
            vendor_id = vendor["Id"]
            if ledger_name == EBAY_LEDGER:
                vendor_id = self.ebay_vendor({**order, **review})
                if (owned["FakeCaution"] is True or item.get("FakeCaution") is True or
                        match == "differs") and vendor_id in self.business.values():
                    vendor_id = "ebay-withheld"
            unit = review.get("UnitPrice", item.get("UnitPrice"))
            band = price_band(unit * fx) if unit is not None else None
            result = {"MPN": mpn, "Season": when, "PriceBand": band}
            if match == "differs":
                self.report["order_mpn_differs"].append(f"{label} → {owned['MPN']}")
            if verified and match != "family":
                result.update(Marking=owned["MPN"], Match=match)
            else:
                result["Match"] = "family" if verified else "received"
            if match not in ("family", "differs"):
                owned["routes"].add(vendor_id)
            route = self.route(part, vendor_id, "unknown" if match == "differs" else "single",
                               ledger_name=ledger_name)
            route["seasons"].add(when)
            route["items"][(mpn, when, band or "")] = result

    def add_order_history(self, doc):
        for order in doc.get("Orders", []):
            items = [{"PartNumber": i.get("PartNumber"), "OrderedMPN": i.get("OrderedMPN"),
                      "UnitPrice": i.get("UnitPriceJPY"), "FakeCaution": i.get("FakeCaution")}
                     for i in order.get("Items", []) if i.get("ItemState") in RECEIVED_STATES]
            if items:
                self.add_order({**order, "Kind": "single", "FxJPY": 1, "Items": items})

    def add_orders(self, history, notes):
        """同日の同じ明細は注文履歴を優先する。未着分をメールから復活させない。"""
        def key(order, item):
            store = self.by_ledger.get(order["Vendor"], {}).get("Id", order["Vendor"])
            mpn = item.get("OrderedMPN")
            number = self.order_number(item.get("PartNumber"), mpn)
            part = self.parts.get(("K1", number))
            if part:
                # 原綴りとラテン転写が同じ現物に一意に結び付く場合だけ同じ明細とする。
                owned, match = self.owned_entry(part, mpn)
                if match == "exact":
                    return order["OrderDateJST"], store, number, owned["MPN"]
            return order["OrderDateJST"], store, number, clean_mpn(mpn)

        recorded = {key(order, item) for order in history.get("Orders", []) for item in order["Items"]}
        for order in notes.get("Orders", []):
            items = [i for i in order["Items"] if key(order, i) not in recorded]
            if items:
                self.add_order({**order, "Items": items})
        self.add_order_history(history)

    def add_kits(self, doc):
        for kit in doc.get("Kits", []):
            vendor = self.by_ledger.get(kit.get("Vendor"))
            if vendor is None:
                continue
            model = kit.get("ProductModel")
            product = vendor.get("Kits", {}).get(model)
            seasons = self.kit_seasons.get((kit.get("Vendor"), model), set())
            for ic in kit.get("IncludedICs", []):
                number, mpn = ic.get("PartNumber"), ic.get("ConfirmedMPN")
                if not number or not mpn:
                    continue  # 説明書の構成だけでは、入手した現物の刻印は分からない。
                if number.startswith("40x"):
                    number = "40" + number[3:]
                number = self.order_number(number, mpn)
                part = self.parts.get((self.series_of.get(number), number))
                if not part or kit["Vendor"] not in part["ledger_stores"]:
                    continue
                owned, match = self.owned_entry(part, mpn)
                if not owned or match != "exact" or owned["ItemState"] not in {"photo", "owner"}:
                    continue
                route = self.route(part, vendor["Id"], "kit", product,
                                   basis="order" if seasons else "ledger", ledger_name=kit["Vendor"])
                route["seasons"] |= seasons
                route["items"][(mpn, "", "")] = {"MPN": mpn, "Season": None, "PriceBand": None}

    # ---- 台帳の店名だけが手がかりの経路 ----
    def add_ledger_only_routes(self):
        for part in self.parts.values():
            # 受領だけの記録は同じ実型番・店の注文と結び付くものに限る。
            part["owned"] = [o for o in part["owned"] if o["ItemState"] != "received" or o["routes"]]
            if not part["owned"]:
                continue
            comments = part["comments"]
            for store in part["ledger_stores"]:
                vendor = self.by_ledger.get(store)
                if vendor is None:
                    raise SystemExit("sourcing/vendors.json に未登録の入手先があります。")
                kind = vendor.get("Kind", "unknown")
                vendor_id = vendor["Id"]
                if kind == "grabbag":
                    product = vendor.get("Product")
                    if vendor_id.startswith("ebay-") and any(o["FakeCaution"] is True for o in part["owned"]):
                        vendor_id, product = "ebay-withheld", None
                    route = self.route(part, vendor_id, kind, product, basis="ledger", ledger_name=store)
                    info = self.grab.get(vendor_id)
                    if info and len(info["seasons"]) == 1:
                        route["seasons"] |= info["seasons"]
                        route["basis"] = "order"
                        if len(info["bands"]) == 1:
                            route["band"] = next(iter(info["bands"]))
                    continue
                if any(r["ledger"] == store for r in part["routes"].values()):
                    continue
                rule = next((r for r in vendor.get("Rules", [])
                             if any(r["Comment"] in c for c in comments)), None)
                if rule:
                    self.route(part, vendor_id, rule["Kind"], rule.get("Product"),
                               basis="ledger", ledger_name=store)
                elif store not in part["seen_stores"] and not (
                        vendor_id == "ebay" and any(self.by_ledger.get(v, {}).get("Unlinked")
                                                   for v in part["ledger_stores"])):
                    self.report["store_without_order"].append(f"{part['PartNumber']}（{store}）")
            for rule in self.comment_rules:
                if any(rule["Comment"] in c for c in comments):
                    self.route(part, rule["Vendor"], rule["Kind"], rule.get("Product"),
                               basis="ledger")
            if {r["Kind"] for r in part["routes"].values()} == {"single"}:
                for owned in part["owned"]:
                    if not owned["routes"]:
                        self.report["mpn_without_route"].append(f"{part['PartNumber']} {owned['MPN']}")

    # ---- 出力 ----
    def export(self):
        parts_out = []
        for key in sorted(self.parts, key=lambda k: part_key(*k)):
            part = self.parts[key]
            routes = []
            for route in part["routes"].values():
                out = {"Vendor": route["Vendor"], "Kind": route["Kind"]}
                if route["Product"]:
                    out["Product"] = route["Product"]
                out["Seasons"] = sorted(route["seasons"], key=season_key)
                if route["band"]:
                    out["PriceBand"] = route["band"]
                out["Basis"] = route["basis"]
                items = sorted(route["items"].values(),
                               key=lambda i: (natural_key(i["MPN"]), i["Season"] or ""))
                if items:
                    out["Items"] = items
                routes.append(out)
            routes.sort(key=lambda r: (KIND_ORDER.index(r["Kind"]), r["Vendor"], r.get("Product", "")))
            owned = [{"MPN": o["MPN"], "Family": o["Family"], "Makers": o["Makers"],
                      "ItemState": o["ItemState"], "FakeCaution": o["FakeCaution"],
                      "isConfirmated": o["isConfirmated"],
                      "SingleRoutes": sorted(o["routes"])} for o in part["owned"]]
            if not owned:
                continue
            number = part["PartNumber"]
            if not (len(number) <= 40 and (K1_RE.fullmatch(number) if part["Series"] == "K1"
                                           else re.fullmatch(r"[A-Za-z0-9_-]+", number))):
                raise SystemExit("公開用の汎用型番を確認してください。")
            for item in owned + [i for r in routes for i in r.get("Items", [])]:
                if not MPN_RE.fullmatch(item["MPN"]):
                    raise SystemExit("公開用の実型番に型番以外の文字があります。")
            for item in owned:
                if (item["Family"] not in {"TTL", "CMOS", "B", "UB", "Other"}
                        or any(v is not None and type(v) is not bool
                               for v in (item["FakeCaution"], item["isConfirmated"]))):
                    raise SystemExit("台帳の分類または三値判定を確認してください。")
            parts_out.append({"Series": part["Series"], "PartNumber": part["PartNumber"],
                              "Routes": routes, "Owned": owned})
        vendors = []
        for vendor_id in sorted({r["Vendor"] for p in parts_out for r in p["Routes"]}):
            definition = self.vendor_defs[vendor_id]
            vendors.append({k: definition[k] for k in ("Id", "Name", "Region", "Channel")
                            if definition.get(k)})
        return {
            "Schema": SCHEMA,
            "Note": "DIP IC を実際に入手できた経路の一覧。scripts/build_sourcing.py の生成物で、"
                    "読み方と公開の粒度は sourcing/README.md にある。在庫・価格・真贋を保証するものではない。",
            "Legend": {
                "Kind": KIND_LABEL,
                "Season": "注文した時期。春 3〜5 月、夏 6〜8 月、秋 9〜11 月、冬(年末～年始) 12〜2 月（始まった年で数える）。",
                "PriceBand": "1 個あたりの目安（" + "／".join(b for _, b in PRICE_BANDS) + "）。税と送料の扱いは店ごとに違う。",
                "Match": {"exact": "注文名と刻印が同じ", "notation": "表記の差（接頭辞・商品名だけの末尾など）",
                          "family": "注文は系列まで。実型番との対応は未確認",
                          "received": "台帳に同じ型番の受領記録あり。刻印は未照合",
                          "differs": "注文名と現物の刻印が違う。指定品の単品実績には含めない"},
                "Basis": {"order": "注文の控えで確かめた経路", "ledger": "台帳の入手先だけが手がかりの経路（時期は不明）"},
                "ItemState": {"photo": "写真の刻印で型番を特定", "owner": "本人が現物で型番を特定",
                              "received": "受領済み、現物の照合は未了"},
                "FakeCaution": "true=注意が必要、false=注意不要、null=未判定。真贋の断定ではない。",
                "isConfirmated": "true は、型番を現物で特定し、注意不要と判定した入手分だけ。",
            },
            "Vendors": vendors,
            "Parts": parts_out,
        }


def build_bom(processor_root: Path, data, related=None):
    """7400sCCP8 の部品表（hw/cards/*/card.json）から、行ごとの入手実績を引く。"""
    system = load_json(processor_root / "hw" / "system.json") or {}
    parts = {(p["Series"], p["PartNumber"]): p for p in data["Parts"]}
    cards, summary = [], {"single": 0, "owned": 0, "other": 0, "none": 0}
    for card_file in sorted((processor_root / "hw" / "cards").glob("*/card.json")):
        card = json.loads(card_file.read_text(encoding="utf-8"))
        rows = {}
        for comp in card.get("components", []):
            number, device = comp.get("part"), comp.get("device")
            if not number or not device:
                continue
            row = rows.setdefault((number, device), {"Part": number, "Device": device, "Count": 0})
            row["Count"] += 1
        out_rows = []
        for (number, device), row in sorted(rows.items(), key=lambda kv: (natural_key(kv[0][0]), kv[0][1])):
            part = parts.get((guess_series(number), number))
            wanted = clean_mpn(device)
            status, device_routes, alternatives, part_routes = "none", [], [], []
            if part:
                owned = [o["MPN"] for o in part["Owned"]]
                matching = {m for m in owned if wanted in {clean_mpn(a) for a in mpn_aliases(m)}}
                for route in part["Routes"]:
                    for item in route.get("Items", []):
                        if route["Kind"] == "kit" and item["MPN"] in matching:
                            part_routes.append({"Vendor": route["Vendor"], "Kind": "kit"})
                        if (route["Kind"] == "single" and item.get("Match") in ("exact", "notation")
                                and item.get("Marking") in matching and clean_mpn(item["MPN"]) == wanted):
                            device_routes.append({"Vendor": route["Vendor"], "MPN": item["MPN"],
                                                  "Season": item["Season"], "PriceBand": item["PriceBand"]})
                if device_routes:
                    status = "single"
                elif matching:
                    status = "owned"
                elif owned:
                    status = "other"
                    alternatives = owned
            summary[status] += 1
            row.update({"Status": status, "DeviceRoutes": device_routes,
                        "PartRoutes": part_routes, "OwnedAlternatives": alternatives})
            # 別系列のリンクは入手実績や同一番号の代替品に含めない。
            links = [n for n in (related or {}).get(number, []) if (guess_series(n), n) in parts]
            if links:
                row["CompatiblePartNumbers"] = links
            out_rows.append(row)
        if out_rows:
            cards.append({"Card": card.get("card", card_file.parent.name),
                          "Title": card.get("title"), "Parts": out_rows})
    return {
        "Schema": SCHEMA,
        "Note": "7400sCCP8 の部品表の行ごとに、実際の入手実績を引いた表。scripts/build_sourcing.py の生成物。"
                "店の名前と凡例は dip_ic_sourcing.json を参照。",
        "Source": {"Repository": "radiann-kswg/7400SeriesProcessor", "SystemVersion": system.get("version"),
                   "Files": "hw/cards/*/card.json"},
        "Legend": {"Status": {
            "single": "部品表の実型番を、型番を指定して買えた経路がある",
            "owned": "部品表と同じ型番の入手記録あり。単品注文と刻印の対応は未確認（キット・刻印未照合など）",
            "other": "同じ汎用型番の別品のみ記録あり。置き換え可否は未確認",
            "none": "公開できる入手記録なし"}},
        "Summary": summary,
        "Cards": cards,
    }


# ---- Markdown ----
def check_mark(owned):
    if owned["FakeCaution"] is True:
        return "注意"
    if owned["isConfirmated"] is True:
        return "確認済み"
    return {"photo": "刻印照合済み", "owner": "刻印照合済み", "received": "照合待ち"}.get(owned["ItemState"], "未照合")


def render_markdown(data, bom):
    names = {v["Id"]: v["Name"] for v in data["Vendors"]}
    lines = ["# DIP IC の入手ルート一覧", "",
             "`scripts/build_sourcing.py` の生成物です。手で直さず、台帳を直して作り直します。"
             "読み方と公開の粒度は [README](README.md) にあります。", "",
             "注文時期を季節で示します。現在の在庫・価格・真贋を保証するものではありません。", "",
             "[7400sCCP8 の部品表から引く](#ccp8)" if bom else "", "",
             "## 店の一覧", "", "| 店 | 種類 | 地域 | 単品で買えた型番 | 詰め合わせ・キットで出た型番 | その他 | 注文時期 |",
             "|---|---|---|---:|---:|---:|---|"]
    stats = {}
    for part in data["Parts"]:
        for route in part["Routes"]:
            stat = stats.setdefault(route["Vendor"], {"single": set(), "other": set(), "unknown": set(), "seasons": set()})
            stat["other" if route["Kind"] in {"kit", "grabbag"} else route["Kind"]].add((part["Series"], part["PartNumber"]))
            stat["seasons"] |= set(route["Seasons"])
    for vendor in data["Vendors"]:
        stat = stats[vendor["Id"]]
        name = vendor["Name"]
        seasons = "、".join(sorted(stat["seasons"], key=season_key)) or "不明"
        lines.append(f"| {name} | {vendor.get('Channel', '')} | {vendor.get('Region', '')} | "
                     f"{len(stat['single'])} | {len(stat['other'])} | {len(stat['unknown'])} | {seasons} |")
    for series in SERIES_ORDER:
        rows = [p for p in data["Parts"] if p["Series"] == series]
        if not rows:
            continue
        lines += ["", f"## 型番別（{series}）", "",
                  "| 型番 | 単品（注文名・時期・1 個の価格帯） | 型番指定不可（詰め合わせ・キット） | その他の記録 | 入手品（照合） |",
                  "|---|---|---|---|---|"]
        for part in rows:
            single, other, unknown = [], [], []
            for route in part["Routes"]:
                name = names[route["Vendor"]]
                if route["Kind"] == "single":
                    for item in route["Items"]:
                        details = [item["MPN"], item["Season"], item["PriceBand"]]
                        if item["Match"] == "notation":
                            details.append("刻印 " + item["Marking"])
                        if item["Match"] in {"family", "received"}:
                            details.append("系列のみ" if item["Match"] == "family" else "刻印未照合")
                        single.append(name + "（" + "、".join(filter(None, details)) + "）")
                elif route["Kind"] == "unknown":
                    for item in route.get("Items", []):
                        unknown.append(f"{name}（{item['Season']}、注文 {item['MPN']} → 刻印 {item['Marking']}）")
                    if not route.get("Items"):
                        unknown.append(name + "（購入形態・時期未確認）")
                else:
                    label = name + (f"「{route['Product']}」" if route.get("Product") else "")
                    extra = "・".join(route["Seasons"]) or "時期不明"
                    if route.get("PriceBand"):
                        extra += f"、{route['PriceBand']}"
                    other.append(f"{label}（{extra}）")
            owned = "、".join(f"{o['MPN']}（{check_mark(o)}）" for o in part["Owned"])
            lines.append(f"| <a name=\"part-{part['PartNumber']}\"></a>{part['PartNumber']} | {'<br>'.join(single) or '—'} | "
                         f"{'<br>'.join(other) or '—'} | {'<br>'.join(unknown) or '—'} | {owned or '—'} |")
    if bom:
        status = bom["Legend"]["Status"]
        lines += ["", '<a name="ccp8"></a>', "", "## 7400sCCP8 の部品表から引く", "",
                  f"部品表は 7400SeriesProcessor の `hw/cards/*/card.json`（system {bom['Source']['SystemVersion']}）。", ""]
        lines += [f"- **{key}**　{text}（{bom['Summary'][key]} 行）" for key, text in status.items()]
        lines += ["", "汎用型番のリンクから同じ番号の記録を参照できます。設計数はカード 1 枚あたりです。", "",
                  "| カード | 汎用型番 | 部品表の実型番 | 設計数 | 入手実績 | 経路 |", "|---|---|---|---:|---|---|"]
        for card in bom["Cards"]:
            for row in card["Parts"]:
                if row["DeviceRoutes"]:
                    where = "<br>".join(
                        f"{names[r['Vendor']]}（{r['Season'] or '時期不明'}" + (f"、{r['PriceBand']}" if r.get("PriceBand") else "") + "）"
                        for r in row["DeviceRoutes"])
                elif row["Status"] == "other":
                    where = "別の型番 " + "、".join(row["OwnedAlternatives"])
                elif row["Status"] == "owned":
                    where = "、".join(sorted({names[r["Vendor"]] + "（" + KIND_LABEL[r["Kind"]].split("（")[0] + "）"
                                              for r in row["PartRoutes"] if r["Kind"] != "single"})) or "単品と刻印の対応未確認"
                else:
                    where = "—"
                if row.get("CompatiblePartNumbers"):
                    links = "、".join(f"[{n}](#part-{n})" for n in row["CompatiblePartNumbers"])
                    where = (where + "<br>" if where != "—" else "") + f"互換ロジック（置換未確認） {links}"
                number = row["Part"]
                if row["Status"] != "none":
                    number = f"[{number}](#part-{number})"
                lines.append(f"| {card['Card']} | {number} | {row['Device']} | {row['Count']} | "
                             f"{row['Status']} | {where} |")
    return "\n".join(lines) + "\n"


def dump(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def private_ids(doc):
    """注文控えの識別子は照合専用。例外やログにも値を含めない。"""
    if isinstance(doc, dict):
        for key, value in doc.items():
            if key.casefold() in {"storeid", "ebayid", "sellerid", "accountid", "ordernumber"} and value:
                yield str(value).strip().casefold()
            else:
                yield from private_ids(value)
    elif isinstance(doc, list):
        for value in doc:
            yield from private_ids(value)


def guard(texts, identifiers=()):
    """表示名、公開用の管理キー、出力の全項目を検査する。"""
    for name, text in texts.items():
        folded = text.casefold()
        if any(key and key in folded for key in identifiers):
            raise SystemExit(f"{name}: 注文控えの識別子が含まれています。")
        if DATE_RE.search(text):
            raise SystemExit(f"{name}: 日付または注文番号の形が出力に含まれています。")
        for word in ("OrderNumber", "OrderTotal", "Shipping", "StoreId", "EbayId", "SellerId", "AccountId", "Comments", "@"):
            if word.casefold() in folded:
                raise SystemExit(f"{name}: 公開しない項目（{word}）が出力に含まれています。")


def main(argv=None):
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=root, help="7400SeriesCollection の場所")
    parser.add_argument("--ledger", action="append", default=[], metavar="SERIES=PATH",
                        help="入手履歴を足す（例 4000=../4000SeriesCollection/getstarting/…json）")
    parser.add_argument("--notes", type=Path, help="注文メールの控え（既定は getstarting/.wip の最新）")
    parser.add_argument("--bom", type=Path, help="7400SeriesProcessor の場所（既定は隣のフォルダ）")
    parser.add_argument("--out", type=Path, help="出力先（既定は sourcing/）")
    parser.add_argument("--report", type=Path, help="非公開の getstarting/.wip/*_sourcing_mismatch.md")
    parser.add_argument("--check", action="store_true", help="書き出さず、今の出力と同じかだけ確かめる")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    private = root / "getstarting"
    out_dir = (args.out or root / "sourcing").resolve()
    vendors_doc = load_json(root / "sourcing" / "vendors.json")
    if vendors_doc is None:
        raise SystemExit("sourcing/vendors.json がありません。")
    ledgers = {"7400": private / "7400_series_ic_collection_acquisition_history.json",
               "4000": root.parent / "4000SeriesCollection" / "getstarting" / "4000_series_ic_collection_acquisition_history.json",
               "K1": root.parent / "K155SeriesCollection" / "getstarting" / "K1_series_ic_collection_acquisition_history.json",
               "VariousDIP": root.parent / "VariousDIPSeriesCollection" / "getstarting" / "various_dip_series_ic_collection_acquisition_history.json"}
    for spec in args.ledger:
        series, _, path = spec.partition("=")
        ledgers[series] = Path(path)
    main_ledger = load_json(ledgers["7400"])
    if main_ledger is None:
        print("台帳（getstarting/）が無いので何も書きません。公開済みの sourcing/*.json をそのまま使ってください。")
        return 0

    review = load_json(private / ".wip" / "sourcing_review.json")
    overview_7400 = load_json(root / "overview/7400_series_ic_overview.json")
    builder = Builder(vendors_doc, review, overview_7400 or [])
    used_ledgers = []
    for series, path in ledgers.items():
        entries = load_json(path)
        if entries is not None:
            builder.add_ledger(series, entries)
            used_ledgers.append(series)
    found = sorted((private / ".wip").glob("*_sourcing_order_notes.json"))
    notes_path = args.notes or (found[-1] if found else None)
    notes = load_json(notes_path) if notes_path else None
    history = load_json(private / "7400_series_ic_collection_order_history.json")
    builder.add_orders(history or {}, notes or {})
    kits = load_json(private / "7400_series_ic_collection_kit_inventory.json")
    if kits:
        builder.add_kits(kits)
    builder.add_ledger_only_routes()

    data = builder.export()
    bom_root = args.bom or root.parent / "7400SeriesProcessor"
    bom = build_bom(bom_root, data, builder.related) if (bom_root / "hw" / "cards").is_dir() else None
    if (out_dir / "ccp8_bom_routes.json").exists() and (
            not overview_7400 or not bom or not bom["Cards"] or not bom["Source"]["SystemVersion"]
            or not notes or not history or not kits or set(SERIES_ORDER) - set(used_ledgers)):
        raise SystemExit("入力が不足しています。既存の一覧と逆引きは更新しません。")
    outputs = {"dip_ic_sourcing.json": dump(data), "dip_ic_sourcing.md": render_markdown(data, bom)}
    if bom:
        outputs["ccp8_bom_routes.json"] = dump(bom)
    identifiers = set(private_ids([notes, history, review, kits]))
    for path in found:
        if path != notes_path:
            identifiers.update(private_ids(load_json(path)))
    guard({"vendors.json": dump(vendors_doc), **outputs}, identifiers)

    if args.report:
        if (args.check or args.report.resolve().parent != private / ".wip"
                or not args.report.name.endswith("_sourcing_mismatch.md") or args.report.is_symlink()):
            raise SystemExit("--report は getstarting/.wip/*_sourcing_mismatch.md 専用です。--check とは併用できません。")
        titles = {"order_part_missing": "注文の控えにあるが、どの入手履歴にも無い型番",
                  "order_mpn_missing": "注文と対応する実型番を特定できないもの",
                  "unlinked": "入手先または実型番の対応を保留した注文",
                  "order_mpn_ambiguous": "注文名に当たる実型番の候補が 2 つ以上ある品目",
                  "order_mpn_differs": "注文名と刻印が違うものとして対応づけた品目（確認してほしい）",
                  "store_without_order": "入手履歴に店名があるが、対応する注文の控えが無い型番",
                  "mpn_without_route": "単品の店しか無い型番で、どの注文にも対応しない実型番"}
        lines = ["# 入手ルート一覧の食い違い（非公開の作業メモ）", "",
                 "scripts/build_sourcing.py --report の出力。台帳の判定は変えていない。", ""]
        for key, title in titles.items():
            rows = sorted(set(builder.report[key]), key=natural_key)
            lines += [f"## {title}（{len(rows)} 件）", ""] + [f"- {row}" for row in rows] + [""]
        args.report.write_text("\n".join(lines), encoding="utf-8")

    changed = []
    for name, text in outputs.items():
        target = out_dir / name
        if not target.is_file() or target.read_text(encoding="utf-8") != text:
            changed.append(name)
            if not args.check:
                out_dir.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8", newline="\n")
    counts = {key: len(set(value)) for key, value in builder.report.items()}
    print(f"台帳: {'・'.join(used_ledgers)}　型番 {len(data['Parts'])}　店 {len(data['Vendors'])}　"
          f"部品表 {bom['Summary'] if bom else 'なし'}")
    print(f"食い違い: {counts}")
    if args.check and changed:
        print("今の出力と違います: " + "、".join(changed))
        return 1
    print(("変更なし" if not changed else "書き出し: " + "、".join(changed)) if not args.check else "今の出力と同じです")
    return 0


if __name__ == "__main__":
    sys.exit(main())
