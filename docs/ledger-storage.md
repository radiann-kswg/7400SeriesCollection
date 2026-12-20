# コレクション台帳と照合根拠の保存ルール（SSOT）

対象：7400SeriesCollection、4000SeriesCollection、VariousDIPSeriesCollection。

- 所持・発注・購入予定は、各コレクションの `getstarting/` に既存の該当 JSON があればそれを正本にする。既存のキー、型、並び、判定の意味を維持し、根拠を持たせるための新しいキーは足さない。必要なら既存の `Comments` に根拠ファイルへの参照だけを書く。
- 実物照合は各 `getstarting/photo-check/` に置く。構造化済みの記録（例：`Items` 形式）がある場合はそれを使い、CSV と重複管理しない。画像・HTML・Markdown は照合資料・閲覧用として置けるが、所持台帳の正本にはしない。
- レア度・ライフサイクル査定の表は各 `getstarting/rarity-evidence/` に置く。査定案・根拠は公開マスターや購入予定と区別する。
- 構造のない旧 CSV 表を移す場合は UTF-8 の JSON で `Source`（元ファイル名）、`Columns`（元の列順）、`Rows`（元の行順、各行は文字列の配列）を保存する。空欄・先頭ゼロ・改行・重複を保持し、`Source` は履歴名として扱う。表セル内の旧相対参照は元の `getstarting/` を基準に読む。
- CSV を廃止するときは元データを Git 管理外に退避し、全件の列・行・値と参照先を照合してから、対象の CSV だけを除く。基板の BOM/CPL や交換用 CSV には適用しない。
- `getstarting/` の実データを追跡・公開しない。エージェント間の共有には既存のローカル引き継ぎを使い、実データを別の台帳へ複製しない。
- 例外は入手ルートの公開用一覧（7400SeriesCollection の `sourcing/`、2026-12-20 所有者決定）。`scripts/build_sourcing.py` が 3 コレクションの入手履歴・注文履歴・キットの内訳から、[決めた粒度](../sourcing/README.md#公開する粒度)だけを書き出す。正本は台帳のままで、一覧は手で直さない。注文メールから拾った注文日・単価の控えは `getstarting/.wip/` に置き、台帳の正本にしない。

## ローカルの作業記録

- 非公開の台帳作業の進捗・調査メモは各 `getstarting/.wip/` に置く。公開リポジトリの開発ログ `work-in-progress/` とは分け、所持・発注・購入予定の正本や照合根拠を二重に管理しない。
- 使用済みの台帳整理用 `.patch` は各 `getstarting/.temp/` に退避する。保管済みのパッチは進捗ログや適用待ちに数えず、自動で再適用しない。
- 未入手品の真贋判定は、日付なしの `getstarting/<系列>_series_ic_unacquired_fake_caution.json` を継続更新する。系列接頭辞は `7400`、`4000`、`various_dip`。確認日は既存の記録欄（`CheckedOn` など）で管理し、日付別ファイルを正本に増やさない。未判定を真贋確定や所持品の判定に転記しない。
- VariousDIP の購入計画・希望は、既存の `various_dip_series_ic_purchase_plan_*.json` と `various_dip_series_ic_purchase_wishlist_*.json` を使う。空のオブジェクト `{}` は未入力を表し、他系列の配列形式 `[]` に統一しない。購入予定は持ち主管理、初買い・月次の取りまとめは Muse。指示なく要素を追加しない。

## 公開用の雛形

- 各 `getstarting.example/` には空の雛形か架空の記入例だけを置く。実データ・ログ・写真・パッチ・購入先は写さない。新規時のみ必要な雛形をコピーし、既存の `getstarting/` は上書きしない。
