# 7400 入手履歴 v2 と実型番の査定（2026-12-22）

## 目的と変更点

汎用番号のレア度を保ち、完全型番・刻印メーカーごとの入手性を別に表示する。[共通手順](../docs/rarity-appraisal.md)と [JSON Schema の列挙定義](../schemas/rarity.enum.json)を使う。メーカーを特定できないものは保留とし、接頭辞で補完しない。

[保存ルール](../docs/ledger-storage.md)に v2 と移行方法を追記。`scripts/ledger_rarity.py` が各系列の入手履歴と査定根拠を照合し、同名 HTML テンプレートから非公開の検索一覧を生成する。旧データは原本のまま退避。`getstarting.example/` の配列は空のまま維持。 私物の台帳・根拠・一覧・退避ファイルは Git 管理外。

## 再現と検査

```sh
python -m unittest discover -s scripts
npm --prefix tools/ledger test
npm --prefix tools/ledger run check
python scripts/build_sourcing.py --check
python scripts/ledger_rarity.py
git diff --check
```

- Python 61件合格。台帳の Node.js 試験4件に合格し、入手・注文の検査も整合。Issue #3 の再発防止として、公開マスター743番号に旧値 `Rare+` は0件、74x1244 は `Rare` で1件。新規の査定でも旧値を拒否する。
- 雛形の一時コピーで移行と再実行を確認。実データでの実行は各系列の非公開作業域内に限定した。更新前後で旧項目が一致し、再実行で差分なし。購入計画と公開マスターの更新なし。
- TDD で複数メーカー、未確認品、根拠欠落、未知の番号、未収録、未判定、再実行を検査。一覧の表示は emil-design-eng を参照。Chromium で幅320～1440ピクセルの横幅、検索・保留・未査定・未収録・汎用評価との差とクリア動作を確認。
- `build_sourcing.py --check` は `dip_ic_sourcing.md` と `ccp8_bom_routes.json` に既存差分。退避した旧台帳と v2 を同じ条件で読み、生成内容のハッシュが4ファイルとも一致した。入手ルートの出力は変更していない。

## 残課題

- メーカー、外形、供給状態や小口条件を確認できない場合は保留を維持し、根拠がそろった組ごとに再査定する。掲載在庫の確約、実機動作、現物の真贋は検査対象外。
- 入手ルートの既存差分は、部品表と入力の版を確認して別途扱う。
