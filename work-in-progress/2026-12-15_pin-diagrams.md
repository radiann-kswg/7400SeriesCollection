# 2026-12-15　型番から端子と信号の経路を調べる

## 目的と変更点

[使用例](../usage/index.md)の各ページに「ピン配置と配線」を設けた。実型番、外形、端子番号、信号名と方向、配線例を同じ図で引ける。上面図は拡大可能で、文字版と資料の該当頁を併記した。配線例は対象の機能を調べる手順の一部。電源条件、未使用入力の処理、必要な外付け部品は個別の仕様に従う。

- [端子記録](../docs/design/pinouts.json) は DIP 711 件と QUIP 1 件、計 14,036 端子。主資料の PDF は URL 単位で 246 件。版・参照日・頁・読み取り信頼度を記録。図ごとに同じ資料の別品種と区別した。
- [未掲載の理由](../docs/design/pinout_pending.json) は 31 件。[読み方と型番一覧](../usage/datasheets.md#端子図の読み方)から個別の確認範囲に移れる。外形の存在と、端子表を照合できたかを分けて扱う。
- 74x281 は記憶時の演算選択と A 入力を動作図にも反映した。74x819 は SDAS105A の機能表を追加。26 型番から構造図を案内した。

## 再生成と検査

[生成処理](../scripts/make_pin_diagrams.py)は両 Collection で共用する。既定は検査。更新時は対象リポジトリを確認して --write を加える。4000 系の Markdown は同リポジトリの scripts/sync_collection.py で生成する。

~~~sh
python scripts/make_pin_diagrams.py --check
python scripts/make_pin_diagrams.py --root ../4000SeriesCollection --check
python -m unittest discover -s scripts
python ../7400SeriesStructures/scripts/check_part_references.py --collection .
~~~

端子番号の重複、範囲外、電源・基準端子の欠落、NC や名称保留中の端子を配線例に使う誤りを検査する。公開マスターに isDIP がある場合は外形と照合する。74x481 は DIP と QUIP の併売のため true と QUIP の図が両立する。

## 残課題

74x694・695 は選択表で DIP を確認できたが、各端子の役割は未確認。74x334・336 は端子表と接続図の入力名が食い違う 10 本ずつを IN* と表示し、配線例には使用していない。74x933 は予備仕様とシリーズ共通の注文表に基づき、個別の発注記号は未確認。掲載図は下書き。実機試験は行っていない。
