# 7400 シリーズの台帳雛形

入手履歴・購入計画／希望は空配列、発注履歴・キット在庫は空の明細を持つオブジェクトから始めます。所持・発注の詳しい項目は [AGENTS.md](../AGENTS.md) を参照してください。

## 配置の雛形

必要な雛形だけを `getstarting/` にコピーし、ファイル名から `.example` を外します。既存ファイルは上書きせず、実データは入れません。サブフォルダと真贋記録の置き場所は[共通の保存ルール](../docs/ledger-storage.md)に従います。

## 入手履歴 v2 とレアリティ

入手履歴は配列のまま、各行に `LedgerVersion`（2）と汎用番号の `Rarity`（マスター未収録は省略）を持たせます。実型番別の値は `GottenItemsCheck[実型番].SubRarity[刻印メーカー]` に置きます。値は[共通の列挙値](../schemas/rarity.enum.json)または null です。メーカーごとの差を保ち、未特定分は `(未特定)` をキーにして保留します。

[査定手順](../docs/rarity-appraisal.md)に従い、`getstarting/rarity-evidence/subrarity.json` に査定を記録します。[共通ツール](../scripts/ledger_rarity.py)と同じフォルダの HTML テンプレートを使います。このリポジトリのルートから次を実行します。

```sh
python scripts/ledger_rarity.py
python scripts/ledger_rarity.py --apply
python scripts/ledger_rarity.py
```

最初と最後は差分検査です。更新時は元の入手履歴を退避し、`getstarting/rarity.html` に検索・絞り込みできる非公開の一覧を生成します。購入計画・注文履歴や公開マスターに変更は加えません。
