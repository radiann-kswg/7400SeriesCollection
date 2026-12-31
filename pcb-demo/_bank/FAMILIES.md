# キリル型番と TESLA の比較試験

[候補一覧](family-index.csv) は K1 系の 927 型番を 77 番号、TESLA の 187 型番を 37 番号に関連付けた。複数の番号を指す型番があるため、count の合計は独立型番数とは限らない。所持数や電気的互換品数ではない。公開用の比較番号だけを用い、各台帳は変更しない。

## 第 1 組の座割り案

[6 座 × 2 系列](family-trials.csv) を別々に載せ替えて比較する。すべて HOLD。下表は資料への入口とゲート 1 組の期待動作。各リンクは兄弟リポジトリを同階層に置く場合のもの。ピン番号を 74 系から転写しない。

|座|キリル型番|TESLA|[Digital 参照回路](logic-reference.dig) で観測する列|
|---|---|---|---|
|A|[К155ЛА3](../../../K155SeriesCollection/usage/parts/К155ЛА3/К155ЛА3.md)|[MH7400](../../../TeslaMHSeriesCollection/usage/parts/MH7400/MH7400.md)|N2|
|B|[К155ЛИ1](../../../K155SeriesCollection/usage/parts/К155ЛИ1/К155ЛИ1.md)|[MH74ALS08](../../../TeslaMHSeriesCollection/usage/parts/MH74ALS08/MH74ALS08.md)|Y2|
|C|[К155ЛА4](../../../K155SeriesCollection/usage/parts/К155ЛА4/К155ЛА4.md)|[MH7410](../../../TeslaMHSeriesCollection/usage/parts/MH7410/MH7410.md)|N3|
|D|[К155ЛА1](../../../K155SeriesCollection/usage/parts/К155ЛА1/К155ЛА1.md)|[MH7420](../../../TeslaMHSeriesCollection/usage/parts/MH7420/MH7420.md)|N4|
|E|[К155ЛА2](../../../K155SeriesCollection/usage/parts/К155ЛА2/К155ЛА2.md)|[MH7430](../../../TeslaMHSeriesCollection/usage/parts/MH7430/MH7430.md)|N8|
|F|[К155ТЛ3](../../../K155SeriesCollection/usage/parts/К155ТЛ3/К155ТЛ3.md)|[MH74ALS00](../../../TeslaMHSeriesCollection/usage/parts/MH74ALS00/MH74ALS00.md)|N2（静的比較のみ。シュミット特性・入力しきい値は別）|

A〜H は論理ベクタ名。物理的な座や足番号とは独立。先頭 n ビットの全 H でだけ Nn が L。Y2 は A・B 両方 H でだけ H、X2 は 4030 等の比較用で不一致で H。Digital の埋込み試験で 256 組を照合する。実機試験では必要な 2、3、4、8 入力の 4、8、16、256 通りを各ゲートに適用し、未使用入力を規定電位に固定する。複数入力を手動で変える場合は静定後のみ判定する。

## 通電前に解決する条件

1. キリルの К とラテンの K を表示上だけで同定しない。メーカー、刻印、末尾、データブックの版とページ、パッケージ、正面・底面図、1 番を実物ごとに確認する。TESLA の DIL-14 記載だけでは足配置を決められない。
2. 列間隔、長手ピッチ、足断面を測定し、規格外の座には挿さない。例えば 2.50 mm と 2.54 mm は片側 7 本で端から端まで 0.24 mm 違う。合わないときは型番別変換台の設計審査に戻す。
3. 全足の機能、方向、VCC/GND、NC の扱いを当該メーカーの資料から起票。独立照合してから [接点変換規則](HARDWARE.md) を使う。電源範囲、ICC、入力・出力定格、OC・三態、未接続可否、局所バイパス、遅延を実型番で再審査し、現状の HOLD 表から直接給電しない。
4. [記録欄](record.csv) に資料の版、値と判定根拠を記す。機能が一致しても真贋を確定しない。

`python scripts/bank_family_index.py` が両 Collection の公開 overview と照合する。再作成時だけ `--write`。兄弟リポジトリが無い場合、既存 CSV は閲覧できるが照合は未実施とする。
