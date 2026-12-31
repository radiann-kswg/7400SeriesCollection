# BENCH の電源と消費電流再検査　2026-12-31

## 目的と判断

CCP8 の SN74S181NC で電源端子の余裕を確認し、CCP16 候補 SN74ALS218 の ICC を切り分ける。単体試験用 PCBA の比較設計であり、CPU 本体、タイル、台帳、R1 と R2 の製造データは変更しない。

- [端子資料](../pcb-demo/_preflight/pins.json) の電流注記、[CCP16](../pcb-demo/_preflight/CCP16.md) と対応表を更新。TI SDLS136 p.8 で 181 の 220 mA は限定試験の最大。TI ALS/AL 1983 印刷 2-154（PDF 176）の 218 は典型 46 mA、最大欄は空白。2 件とも画像で行、列見出し、脚注を再読。数字の読み取り信頼度は各 95%。218 の量産仕様への適用は未確認。ほかの所蔵 TI 資料・公開情報でも量産品の最大値を確定できず。索引と文字検索には取りこぼしがあり得る。
- Claude の電流案と [R2 全 20 枚](../pcb-demo/_preflight_pcba/limits.csv) を照合。周辺電流は 0.1 mA 単位の切り上げで 20 件一致。未丸め合計から求めた候補も 19 件一致し、218 は保留。S124 の制御分圧は上側を計上、三態出力の対地負荷は別に計上。追加負荷・治具がある場合は別計算。3 点の入口部品の実装候補と手順は [D45 の外部電源と実装分担](../pcb-demo/_preflight_pcba/README.md#d45-の外部電源と実装分担) を参照。
- 途中で確定した D45 を反映。PTC を省く初期比較案を取り下げ、F1 を残し Q1 の後にラッチ式 U2、入力側に C9、負荷側に R94、DUT 分岐に R93 と測定パッドを追加。218 の制限抵抗は 181 と分けた。[R3 の配線、計算条件、治具、測定手順](../pcb-demo/_preflight_power/README.md) を参照。
- Claude は R2 の全 20 枚の結線を独立照合。R3 は最終部品値を渡して別計算を依頼し、J1 が 5 V のとき 181 は 4.857 V、218 は標準電流の場合のみ 4.965 V で一致。温度、突入、設定誤差、過渡時の OVP 応答の指摘を感度例と受入条件に反映。R3 の全配線を Claude が承認した記録はない。通電、発注、購入、部品決定は行っていない。

## 変更と再現

- `scripts/generate_preflight.py`、`generate_bench_pcba.py`、`audit_bench_pcba.py`、`export_bench_pcba.py` に別版のライブラリ、ラベル、面除外、版照合、検査関数の差し替えを追加。R2 は既定のまま。新しい `generate_bench_power.py`、`audit_bench_power.py`、`bench_voltage_drop.py`、`test_bench_power.py` は [R3 再生成と検査](../pcb-demo/_preflight_power/README.md#再生成と検査) のコマンドで実行する。保存された電源経路と部品番号を照合し、計算結果を同じ条件の dc.csv と比較する。
- [R2 再生成と検査](../pcb-demo/_preflight_pcba/README.md#再生成と検査) で `bench_supply_limits.py --check`、保存版の独立監査 20 件、R2 回帰 3 件、端子・ベクタ 15 件が成功。対応表は 82 番号（専用 20、既存のみ 47、未設計等 15）。R2 の 181 は一時再生成と ZIP 照合も実施。R2 の ERC・DRC は設計原本が同じため [前回の保存版結果](2026-12-31_bench_pcba.md) を参照。
- R3 の電源回帰 7 件成功。既知の長方形と断線、未知 ICC、電流制限、温度感度、電圧余裕、部品違いと誤結線を含む。[DC 計算](../pcb-demo/_preflight_power/dc.csv) は 2 型番 × 2 版 × 2 格子の 8 行が再計算で一致。初期案の結果は採用していない。

## 保存済み R3 の検査

kicad-engineering の probe 後に KiCad 10.0.9 を使用。Git 管理外の `.temp/bench-power-1231/` で、生成先 g5、検査用コピー t5/copy、製造出力用コピー final5/copy、保存版の計 24 ファイルをバイト照合。KiCad 設定の共有ファイル、ローカルライブラリ、BOM、座標を含む。検査報告はコピーの外に出した。両 ZIP は 9 Gerber と PTH・NPTH の計 11 ファイル。CRC、開口と部品の対応、ドリル、BOM・CPL と手実装の分離を検査した。

|型番|ERC・DRC エラー / 警告|未配線 / 回路図差|上面 / 手実装|ペースト開口|配線照合のサンプル数|
|---|---|---|---|---:|---:|
|SN74S181NC|0 / 0|0 / 0|57 / 18|189|14009|
|SN74ALS218|0 / 0|0 / 0|44 / 20|133|10662|

- 個別除外の追加なし。R2 と同じ ERC の single_global_label、four_way_junction、simulation_model_issue、footprint_filter、DRC の missing_courtyard、track_not_centered_on_via、tuning_profile_track_geometries、footprint_filters_mismatch、footprint_type_mismatch は共通の無視設定。ソケットは受動モデル。DUT の論理、実効容量、電流制限の動特性、温度と EMC は ERC・DRC では合格判定できない。
- kicad-happy 2.2.1 で最終 R3 各基板を analyze_schematic / analyze_pcb --full / cross_analysis / analyze_emc / analyze_gerbers に入力。Gerber と回路図・基板間照合はエラー・警告 0。以下はそれ以外の補助検査の合算。KiCad の結果と区別し、抑制はしていない。

|指摘|件数|判断|
|---|---:|---|
|KO-001|18|各板の H1〜4、TH1〜2、R93、TP92・93 が面の塗りつぶし除外域にある。穴・測定枝の短絡を避ける指定で部品禁止ではない|
|PP-001 / PU-001|2 / 2|U2.1 は Q1 後段 VP で、U2.3 は VP 直結。PMOS と受動コネクタを越えた給電と active high を端子表で確認|
|DC-002|2|U1 中心からの距離判定。C1 の供給側パッドから U1 電源パッドまで 4.7 mm。帰路を含む過渡特性は未測定|
|RS-001 / TE-001|4 / 2|J1、JP1 の受動給電と限られた専用 TP。JP1 開放時の動作や全内部ネットへのアクセスは保証しない|
|GP-001|56|181 は 30 件、218 は 26 件の帰路被覆の指摘。DC 導通は別確認。帰路の迂回・高速信号・放射・ノイズ耐性は実測待ち|
|DS-002 / SS-002|2 / 2|手実装分の個別部品と資料が未確定。Q1 汎用シンボルの警告もあり G/S/D を資料と再確認|

- ponytail の観点で R1・R2 の既存生成・製造検査を再利用。mattpocock の試験手順で異常入力、抵抗の入れ違い、電源迂回を回帰に含めた。emil-design-eng の観点で回路図と上面の出力を拡大し、電源、極性、nFAULT、S+、S−、版の識別を確認。jlcpcb の実装区分と kicad-happy の BOM・部品・製造検査を併用した。価格・在庫・発注プレビューの再確認は行っていない。

## 照合資料

2026-12-31 に照合。資料の URL は [R3 の説明](../pcb-demo/_preflight_power/README.md) と [R2 の説明](../pcb-demo/_preflight_pcba/README.md) を参照。抵抗値、ピン順、パッド寸法の読み取り信頼度は 95%。実装の適合性や温度保証の確率を表さない。

|資料|SHA-256|
|---|---|
|TI SDLS136、1988-03、SN74S181、N-24 候補|a0df36c5c7cc29e6670b81bc3cb9190ef25398c0abf46efb22a304f1fe24fc3e|
|TI ALS/AL 1983、SN74ALS218、N-20 候補|1cac5f4972ad7564facdf1fae069cf9411f6788997c6d4ffdae9b56245be6502|
|TI SLVS841G、2026-10、TPS2553DBVR-1、DBV 6 ピン|b6a2d18ce02fb21eafcc7e1f1d8c4d69074cac38fad44d496682f3393f26445e|
|Littelfuse Low Rho GD 05.07.21、1206L075SLYR|cf90c2405237b3579946b2616585e30d27757f1a10813d6bb7b89f52908a2ed7|
|DOWO M20333 Rev D、500mA/24V、1206|1edae30e032eb08755994c926792cf4673cd77c6e4c6541b865f5a8e15e59839|
|AOS AO3401A Rev 3.1、2023-12、SOT-23|0d8e3261ae280e007b5837fff60c55142f2d92af71edc4d02aee6f7a760a785c|

## 残課題

- 181 の PTC 実装後抵抗、接点、実際の電流と起動・負荷変化・遮断・逆給電の波形を確認。電源の保護条件と実装分担は所有者の判断へ。218 の量産型番、電気条件・最大 ICC と治具の排他は未解決。
- VCC、U1 端子での OVP 応答、外部電源の CC とラッチ、上流の保護、発熱、過渡、帰路を模擬負荷で審査。無通電の確認と通電承認を分離。基板データの一致は通電の根拠にしない。
- 製造前に実装区分、部品の手配性・向き、ソケット・治具との機械干渉、計器の確度を確認する。R2 への置換や他基板への展開は未決。
