# コレクション台帳と照合根拠の保存ルール（SSOT）

対象：7400SeriesCollection、4000SeriesCollection、K155SeriesCollection、VariousDIPSeriesCollection、TeslaMHSeriesCollection。

- 所持・発注・購入予定は、各コレクションの `getstarting/` に既存の該当 JSON があればそれを正本にする。既存のキー、型、並び、判定の意味を維持し、根拠を持たせるための新しいキーは足さない。必要なら既存の `Comments` に根拠ファイルへの参照だけを書く。
- 実物照合は各 `getstarting/photo-check/` に置く。構造化済みの記録（例：`Items` 形式）がある場合はそれを使い、CSV と重複管理しない。画像・HTML・Markdown は照合資料・閲覧用として置けるが、所持台帳の正本にはしない。
- レア度・ライフサイクル査定の表は各 `getstarting/rarity-evidence/` に置く。査定案・根拠は公開マスターや購入予定と区別する。
- 構造のない旧 CSV 表を移す場合は UTF-8 の JSON で `Source`（元ファイル名）、`Columns`（元の列順）、`Rows`（元の行順、各行は文字列の配列）を保存する。空欄・先頭ゼロ・改行・重複を保持し、`Source` は履歴名として扱う。表セル内の旧相対参照は元の `getstarting/` を基準に読む。
- CSV を廃止するときは元データを Git 管理外に退避し、全件の列・行・値と参照先を照合してから、対象の CSV だけを除く。基板の BOM/CPL や交換用 CSV には適用しない。
- `getstarting/` の実データを追跡・公開しない。エージェント間の共有には既存のローカル引き継ぎを使い、実データを別の台帳へ複製しない。
- 例外は入手ルートの公開用一覧（7400SeriesCollection の `sourcing/`、2026-12-20 所有者決定）。`scripts/build_sourcing.py` が各コレクションの入手履歴・注文履歴・キットの内訳から、[決めた粒度](../sourcing/README.md#公開する粒度)だけを書き出す。正本は台帳のままで、一覧は手で直さない。注文メールから拾った注文日・単価の控えは `getstarting/.wip/` に置き、台帳の正本にしない。

## 入手履歴 v2

従来の配列と各行の既存項目を保つ。版のない入手履歴は旧版として読み、各行に `LedgerVersion: 2` を付ける。注文履歴、購入計画・希望、キットの形式は変えない。

| 保存先 | 意味 |
|---|---|
| 行の `Rarity` | 公開マスターの汎用番号の値。未収録はキーを省略し、空文字の未判定、null の機能不明と区別する。 |
| `GottenItemsCheck[完全型番].SubRarity[刻印メーカー]` | [10区分](../schemas/rarity.enum.json)の値または null。実型番とメーカーの組を別々に表示する。同じ型番の複数メーカーは各1件。メーカー記録なしは表示用キー `(未特定)` に null を置き、刻印の記録自体は補わない。 |
| `getstarting/rarity-evidence/subrarity.json` | [査定手順](rarity-appraisal.md)に従って判断した根拠と区分の正本。入手履歴と HTML の評価欄をここから同期する。旧調査、補助担当の調査メモは別に保存する。 |
| `getstarting/rarity.html` | 私物の閲覧用一覧。型番・メーカーを検索し、状態や区分で絞り込める。「汎用と異なる」は両方に評価がある組だけを対象にする。番号の欠落は「マスター未収録」で探す。共有・公開しない。 |

判定のない新着品は「未査定」。調査済みの null、刻印メーカー・現物の型番未確認、機能不明は「保留」。真贋判定と個数は集計に使わない。未収録でも実型番を独立に照合できる。実型番とメーカーが確定したら元の照合記録を更新し、保留の根拠も対応する組に合わせる。

根拠は UTF-8 JSON 配列で、汎用番号・完全型番・メーカーを一意にする。下記は架空の行。全行に調査日・理由・外形が必要。外形が未確認なら `Package` に「外形未照合」と記して保留する。根拠がない保留は `Sources` を空配列にできる。確定には資料の URL が必要。供給状態は `active`、`nrnd`、`ltb`、`obsolete`、`unknown` のいずれか。`Abolition(R+)` には `obsolete` の根拠が必要。

```json
[
  {
    "PartNumber": "74x00",
    "MPN": "DEMO00-N",
    "Manufacturer": "EXAMPLE",
    "Package": "PDIP-14",
    "Lifecycle": "unknown",
    "CheckedOnJST": "2026-12-22",
    "Sources": [],
    "Reason": "同じ刻印の別メーカー品しか確認できず、当該品の供給状態を保留。",
    "SubRarity": null
  }
]
```

### 確認・更新

7400SeriesCollection のルートから Python 3.10 以上で系列ごとに実行する。対象は独立した作業コピー。引数の既定値は 7400。4000、K1、VariousDIP、TeslaMH は隣の作業コピーを指定する。

```sh
python scripts/ledger_rarity.py
python scripts/ledger_rarity.py ../4000SeriesCollection
python scripts/ledger_rarity.py ../K155SeriesCollection
python scripts/ledger_rarity.py ../VariousDIPSeriesCollection
python scripts/ledger_rarity.py ../TeslaMHSeriesCollection
```

既定は確認のみ（整合 0、要更新 1、入力不正 2）。対象と根拠を確認後、同じコマンドに `--apply` を付ける。変更する入手履歴を同じ系列の `getstarting/.temp/rarity-日時/` に退避する。再度確認し、差分がないことを確認する。過去の査定を削除する場合も、根拠行を残して null と理由を記入する。古い雛形に照合欄がない場合は現物の照合手順に従い、実型番ごとの照合欄を先に整える。

列挙定義の `enum` は保存文字列、同じ位置の `x-enumNames` は宣言用識別子。例えば Python では `Enum("Rarity", dict(zip(schema["x-enumNames"], schema["enum"], strict=True)))` として利用できる。未査定・保留・機能不明は列挙値に含めない。定義の変更時は全系列の同名ファイルと検査を同時に更新する。

## ローカルの作業記録

- 非公開の台帳作業の進捗・調査メモは各 `getstarting/.wip/` に置く。公開リポジトリの開発ログ `work-in-progress/` とは分け、所持・発注・購入予定の正本や照合根拠を二重に管理しない。
- 使用済みの台帳整理用 `.patch` は各 `getstarting/.temp/` に退避する。保管済みのパッチは進捗ログや適用待ちに数えず、自動で再適用しない。
- 未入手品の真贋判定は、日付なしの `getstarting/<系列>_series_ic_unacquired_fake_caution.json` を継続更新する。系列接頭辞は `7400`、`4000`、`K1`、`various_dip`、`tesla_mh`。確認日は既存の記録欄（`CheckedOn` など）で管理し、日付別ファイルを正本に増やさない。未判定を真贋確定や所持品の判定に転記しない。
- Tesla MH は `tesla_mh_series_ic_collection_acquisition_history.json` で TESLA の `PartNumber` を使う。比較用の `LogicNumber` に変換しない。
- K1 系は `K1_series_ic_collection_acquisition_history.json` に原綴りを主キーとして記録する。ラテン転写と原綴りを併記した実型番は1件。照合記録が複数系列にまたがる場合は元の記録を相対パスで参照する。74 系の汎用レア度・外形は K1 系に引き継がない。
- VariousDIP の購入計画・希望は、既存の `various_dip_series_ic_purchase_plan_*.json` と `various_dip_series_ic_purchase_wishlist_*.json` を使う。空のオブジェクト `{}` は未入力を表し、他系列の配列形式 `[]` に統一しない。購入予定は持ち主管理、初買い・月次の取りまとめは Muse。指示なく要素を追加しない。

## 公開用の雛形

- 各 `getstarting.example/` には空の雛形か架空の記入例だけを置く。実データ・ログ・写真・パッチ・購入先は写さない。新規時のみ必要な雛形をコピーし、既存の `getstarting/` は上書きしない。
