# #12 型番から Chip Hippo のモデルを探す

74LS 54 種が公開マスター 743 番号のうち 54 件と一致。 2026-12-19 に上流の `src/web/scripts/catalog/index.js` の組み込み 117 件を family と id で照合した。番号一致は機能を調べる入口に限る。

![型番から Chip Hippo のモデルを探した結果](images/2026-12-19_lookup7400.png)

## 試す

[Chip Hippo 1.5.10](https://github.com/jfigge/chiphippo/tree/ee307e1d04f2046d4be370dc641b4cef68d9ad76) の外部作業コピーを使用する。Node.js 24.16.0 で確認。次はリポジトリ直下で初回に実行する。既に同じ版がある場合は、そのディレクトリを指定できる。指定先の JavaScript を実行するので、出所と版を確認する。

```sh
git clone https://github.com/jfigge/chiphippo ../chiphippo
git -C ../chiphippo checkout --detach ee307e1d04f2046d4be370dc641b4cef68d9ad76
```

```sh
node scripts/chiphippo.mjs ../chiphippo
node scripts/chiphippo.mjs ../chiphippo SN74LS86AN 74x08 74HC86 74x508
```

型番を省くと収録一覧を表示する。手元の刻印を一つずつ入力できる。台帳 JSON が所持情報の正本で、照合は公開マスターと引数だけを使う。所持品をまとめて外部へ送信せず、照合結果を台帳・マスターに保存しない。

汎用番号 74x と 74LS（接頭辞 SN・DM、末尾 A・N・AN も可）に限定。SN74LS86AN は 74LS86 の候補。改訂・外形・メーカー差は別途確認する。74HC86 は要確認、74x508 は未収録。 未収録はこの版の組み込みに限る。未対応表記は汎用番号を確認して引き直す。

## 図鑑から試作へ

[74x86](../usage/04_xor_xnor_gates/74x86/74x86.md) と [74x08](../usage/02_nand_and_gates/74x08/74x08.md) の使い方から、[半加算器](../structures/patterns/10_arithmetic/README.md) に進む。 `structures/` はサブモジュールの初期化が必要。全候補の usage と parts のパスを確認した。

Emulator #1 の試作で 74LS86・74LS08 に同じ A、B を与えた。片方だけ 1 なら和、両方 1 なら桁上がりが点灯し、00 では消灯。モデル上の 4 通りを確認した。実物の端子・電源・駆動能力は実型番の資料で確認する。

GitHub の 7400SeriesStructure への改名も反映。structures の URL、資料リンクと検査を更新。scripts/test_usage_references.py の 4 試験に合格。

## 残課題

任意の検索補助に限定する案。外部カタログの版変更時は再照合する。メーカー表記の拡大、常設導入、公開・再配布は未決定。
