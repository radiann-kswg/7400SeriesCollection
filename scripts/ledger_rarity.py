"""各 Collection の入手履歴にレア度と実型番・メーカー別の査定を同期する。"""
import argparse
from collections import Counter
from datetime import date, datetime
from html import escape
import json
from pathlib import Path
from string import Template
import tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = {"7400": ("CMOS", "TTL", "Other"), "4000": ("B", "UB", "Other"),
            "K1": ("CMOS", "TTL", "Other"), "various_dip": ("Other",),
            "tesla_mh": ("CMOS", "TTL", "Other")}
ENUM = json.loads((ROOT / "schemas/rarity.enum.json").read_text(encoding="utf-8"))
GRADES = ENUM["enum"]
UNKNOWN = "(未特定)"


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def index_evidence(entries):
    result = {}
    for e in entries:
        key = e["PartNumber"], e["MPN"], e["Manufacturer"]
        grade, links = e["SubRarity"], e["Sources"]
        if key in result or not all(map(nonempty, key)):
            raise ValueError("査定キーが重複または空です")
        if not nonempty(e["Package"]) or (grade is not None and
                                          (grade not in GRADES or e["Package"].strip() == "外形未照合")):
            raise ValueError("査定区分または外形が不正です")
        if grade == "Abolition(R+)" and e["Lifecycle"] != "obsolete":
            raise ValueError("Abolition(R+) には当該品の終息根拠が必要です")
        if (not isinstance(links, list) or (grade and not links) or
                any(urlsplit(u).scheme not in ("https", "http") or not urlsplit(u).hostname for u in links)):
            raise ValueError("根拠 URL を確認してください")
        if (date.fromisoformat(e["CheckedOnJST"]).isoformat() != e["CheckedOnJST"] or
                not nonempty(e["Reason"]) or e["Lifecycle"] not in ("active", "nrnd", "ltb", "obsolete", "unknown")):
            raise ValueError("調査日・理由・供給状態を確認してください")
        result[key] = e
    return result


def hold_reason(part, maker, check, catalog):
    if part in catalog and catalog[part] is None:
        return "機能不明"
    if maker.startswith("(未特定"):
        return "メーカー未特定"
    if check["ItemState"] not in ("photo", "owner"):
        return "現物の型番未確認"
    return ""


def project(rows, catalog, evidence, prefix):
    seen = set()
    if len(rows) != len({r["PartNumber"] for r in rows}):
        raise ValueError("汎用番号が重複しています")
    for row in rows:
        part = row["PartNumber"]
        if row.get("LedgerVersion", 1) not in (1, 2):
            raise ValueError("未対応の台帳版です")
        families = [row["GottenItemsMN_" + family] for family in FAMILIES[prefix]]
        if not all(isinstance(group, list) for group in families):
            raise ValueError("実型番一覧は配列で指定してください")
        names = [name for group in families for name in group]
        labels = row.get("GottenItemsMaker", {})
        if (len(set(names)) != len(names) or set(names) != set(row["GottenItemsCheck"])
                or not set(labels) <= set(names) or not all(map(nonempty, names))):
            raise ValueError("実型番・メーカー・照合欄の対応を確認してください")
        row["LedgerVersion"] = 2
        if part in catalog:
            row["Rarity"] = catalog[part]
        else:
            row.pop("Rarity", None)
        for mpn, check in row["GottenItemsCheck"].items():
            makers = labels.get(mpn, [UNKNOWN])
            if (not isinstance(makers, list) or not makers or not all(map(nonempty, makers))
                    or len(set(makers)) != len(makers)):
                raise ValueError("メーカー一覧に不正な値があります")
            grades = {}
            for maker in makers:
                key = part, mpn, maker
                seen.add(key)
                grade = evidence.get(key, {}).get("SubRarity")
                if grade and hold_reason(part, maker, check, catalog):
                    raise ValueError("未特定・未確認の品は保留してください")
                grades[maker] = grade
            for maker, previous in check.get("SubRarity", {}).items():
                if previous is not None and (part, mpn, maker) not in evidence:
                    raise ValueError("既存の査定に対応する根拠がありません")
            check["SubRarity"] = grades
    if evidence.keys() - seen:
        raise ValueError("入手履歴に一致しない査定があります")


def render(rows, catalog, evidence, prefix):
    headers = ("汎用番号", "レアリティ", "実型番", "刻印メーカー", "サブレアリティ", "根拠・保留理由")
    counts = Counter()
    lines = []
    for row in rows:
        part = row["PartNumber"]
        parent = row.get("Rarity")
        missing = int(part not in catalog)
        label = "マスター未収録" if missing else "Unknown(-)" if parent is None else parent or "未判定"
        for mpn, check in row["GottenItemsCheck"].items():
            for maker, grade in check["SubRarity"].items():
                entry = evidence.get((part, mpn, maker))
                reason = hold_reason(part, maker, check, catalog)
                state = "査定済み" if grade else "保留" if reason or entry else "未査定"
                counts[state] += 1
                detail = reason or "未調査"
                if entry:
                    links = "".join(f'<a href="{escape(url)}" rel="noreferrer">{escape(urlsplit(url).hostname)}</a>'
                                    for url in entry["Sources"])
                    detail = (f'<details><summary>{entry["CheckedOnJST"]} · {escape(entry["Package"])}'
                              f' · {entry["Lifecycle"]}</summary><p>{escape(entry["Reason"])}</p>{links}</details>')
                values = (escape(part), escape(label), escape(mpn), escape(maker),
                          f"<strong>{escape(grade or state)}</strong>", detail)
                cells = "".join(f'<td data-label="{title}">{value}</td>' for title, value in zip(headers, values))
                search = escape(" ".join((part, mpn, maker)).lower())
                different = int(bool(grade and parent and grade != parent))
                lines.append(f'<tr data-status="{state}" data-different="{different}" '
                             f'data-missing="{missing}" data-search="{search}">{cells}</tr>')
    summary = "　".join(f"{key} {counts[key]} 件" for key in ("査定済み", "保留", "未査定"))
    page = Template(Path(__file__).with_suffix(".html").read_text(encoding="utf-8"))
    return page.substitute(series={"various_dip": "VariousDIP", "tesla_mh": "TeslaMH"}.get(prefix, prefix),
                           counts=summary, headers="".join(f"<th>{h}</th>" for h in headers),
                           options="".join(f"<option>{escape(g)}</option>" for g in GRADES),
                           body="\n".join(lines)).encode("utf-8")


def replace_private(path, original, content):
    if original == content:
        return
    if original is not None and path.suffix == ".json":
        folder = path.parent / ".temp" / datetime.now().strftime("rarity-%Y%m%d-%H%M%S-%f")
        folder.mkdir(parents=True)
        (folder / path.name).write_bytes(original)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        stream.write(content)
    try:
        if (path.read_bytes() if path.exists() else None) != original:
            raise ValueError(f"{path.name} が読み込み後に変更されました")
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def sync(root, *, apply=False):
    schema = root / "schemas/rarity.enum.json"
    if schema.is_file() and json.loads(schema.read_bytes()) != ENUM:
        raise ValueError("対象系列のレア度列挙定義が一致しません")
    directory = root / "getstarting"
    paths = [(key, directory / f"{key}_series_ic_collection_acquisition_history.json")
             for key in FAMILIES]
    found = [(k, p) for k, p in paths if p.is_file()]
    if len(found) != 1:
        raise ValueError("対象系列の入手履歴を1ファイルだけ用意してください")
    prefix, history = found[0]
    master = root / f"overview/{prefix}_series_ic_overview.json"
    proof = directory / "rarity-evidence/subrarity.json"
    original = history.read_bytes()
    rows = json.loads(original)
    master_bytes = master.read_bytes()
    proof_bytes = proof.read_bytes() if proof.exists() else None
    parts = json.loads(master_bytes)
    catalog = {r["PartNumber"]: r["Rarity"] for r in parts}
    entries = json.loads(proof_bytes) if proof_bytes is not None else []
    if len(parts) != len(catalog) or any(v not in GRADES and v not in (None, "") for v in catalog.values()):
        raise ValueError("マスターの重複または列挙値を確認してください")
    evidence = index_evidence(entries)
    project(rows, catalog, evidence, prefix)
    updated = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    if b"\r\n" in original:
        updated = updated.replace("\n", "\r\n")
    data = updated.encode("utf-8")
    view = directory / "rarity.html"
    old_view = view.read_bytes() if view.exists() else None
    html = render(rows, catalog, evidence, prefix)
    if apply:
        if (master.read_bytes() != master_bytes or history.read_bytes() != original
                or (proof.read_bytes() if proof.exists() else None) != proof_bytes):
            raise ValueError("読み込み後に台帳・マスター・根拠が変更されました")
        replace_private(history, original, data)
        replace_private(view, old_view, html)
    return data != original or old_view != html


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("collection", type=Path, nargs="?", default=ROOT, help="対象の作業コピー")
    parser.add_argument("--apply", action="store_true", help="退避して入手履歴と閲覧用一覧を更新")
    args = parser.parse_args()
    try:
        changed = sync(args.collection.resolve(), apply=args.apply)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print("更新済み" if changed and args.apply else "要更新" if changed else "整合")
    raise SystemExit(int(changed and not args.apply))
