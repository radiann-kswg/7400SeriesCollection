# BENCH R2　DIP IC 単体試験の上面実装案

**発注・通電保留**　試作比較用。各行から専用確認票を開く。基板の電源入口は案 B の評価用で、採用は未決。最初の審査対象は [SN74S182N](SN74S182N/ORDER.md)。[R1 の端子資料](../_preflight/pins.json) と [試験手順](../_preflight/README.md#代表試験と相互接続) を共用する。R1 の入口・手実装 BOM と R2 のデータは混ぜない。

[設計要件 D43・D44](../REQUIREMENTS.md) ｜ [3 機種との対応](../_preflight/CPU_DIP.md) ｜ [発振器・表示](../_preflight/CLOCK_DISPLAY.md) ｜ [CCP16](../_preflight/CCP16.md) ｜ [検査結果と未確認事項](../../work-in-progress/2026-12-31_bench_pcba.md)

## どのデータを使うか

- 一つのフォルダが 1 型番・1 設計。KiCad プロジェクトと隣の `BenchSMT.pretty` を一緒に保持。製造候補は `型番-R2.zip`（Gerber 9 ファイルと PTH・NPTH 別のドリル）、`bom.csv` と `cpl.csv`。1 枚の表面のみ。価格・発注枚数は別管理。個別の `ORDER.md` で [共通チェックリスト](../ORDER_CHECKLIST.md) と併せて管理する。
- **JLCPCB 実装候補**　抵抗、MLCC、スライドスイッチ、青 LED、F1 と Q1。LCSC 番号とメーカー型番を回路図・基板・BOM に持つ。CPL は mm、左上を原点に右が +X、下が −Y、KiCad の角度を 0〜360° 未満で記録。実装機の部品原点と角度は各品番のプレビューで照合する。
- **手はんだ**　`hand.csv` の U1 は空の DIP ソケット、J1 は端子台、J2・JP1・入力切離し用または EXT 用の J はピンヘッダ。D44 に従い反復挿抜やソケット選定を手元で扱う。試験 IC、ZIF 変換、短絡片、連結線、スペーサは別。ZIF 直付けを保証しない。TP は φ2 mm の露出銅箔で実装品なし。ポスト用の穴はない。
- **単体仕様**　幅 140 mm、2 層、FR-4、1.6 mm、外層 1 oz、緑、白文字、鉛フリー HASL、Economic 候補。[対応条件](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) に従い確認。4 隅の M3 用穴と対角 2 個の [工具穴](https://jlcpcb.com/help/article/how-to-add-tooling-holes-for-pcb-assembly-order) は別。工具穴は非めっき φ1.152 mm、マスク片側 +0.148 mm。文字高 1 mm 以上、線幅 0.16 mm、パッドとのシルク離隔 0.15 mm。単体用で V カット・パネル・共通キャリアは対象外。

## 20 設計の照合表

CCP8 を先に掲載。CCP16 追加は比較候補を含む。X は X5Y2DP。高さは mm、実装と手作業は部品点数、開口は上面ペーストの数。単位はすべて 1 枚あたり。

|用途|確認票|高さ|実装|手作業|開口|ICC 試験値 mA|周辺 mA|降下 mV|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|CCP8|[SN74S182N](SN74S182N/ORDER.md)|104|32|13|110|109|20.2|99|
|CCP8|[SN74S181NC](SN74S181NC/ORDER.md)|140|49|18|169|220|33.2|193|
|CCP8|[SN74284N](SN74284N/ORDER.md)|104|36|14|123|130|27.1|120|
|CCP8|[SN74285N](SN74285N/ORDER.md)|104|36|14|123|130|27.1|120|
|CCP8|[SN74ALS05AN](SN74ALS05AN/ORDER.md)|104|34|10|99|4.2|26.1|23|
|CCP8|[CD74HCT154E](CD74HCT154E/ORDER.md)|140|48|10|127|0.16|27.7|22|
|CCP8|[SN74ALS521N](SN74ALS521N/ORDER.md)|122|40|21|166|19|28.5|37|
|CCP8|[SN74ALS760N](SN74ALS760N/ORDER.md)|122|48|14|147|19|38.0|44|
|CCP8|[SN74S124N](SN74S124N/ORDER.md)|104|19|6|49|150|17.4|128|
|CCP8|[SN74141N](SN74141N/ORDER.md)|104|22|8|65|25|22.5|37|
|CCP16追加|[74F582](74F582/ORDER.md)|140|41|14|133|80|26.8|82|
|CCP16追加|[CD74HC670E](CD74HC670E/ORDER.md)|104|32|14|115|0.16|29.0|23|
|CCP16追加|[SN74ALS218](SN74ALS218/ORDER.md)|122|36|20|113|未確定|17.1|保留|
|CCP16追加|[SN74HC193N](SN74HC193N/ORDER.md)|104|32|12|105|0.08|19.7|15|
|CCP16追加|[SN74HC245N](SN74HC245N/ORDER.md)|122|40|22|91|0.08|29.0|23|
|CCP16追加|[SN74LS169BN](SN74LS169BN/ORDER.md)|104|32|13|110|45|20.2|50|
|CCP16追加|[SN74LS221N](SN74LS221N/ORDER.md)|104|20|10|71|27|10.7|29|
|CCP16追加|[SN74LS299N](SN74LS299N/ORDER.md)|122|40|20|121|53|19.4|55|
|CCP16追加|[SN74LS93N](SN74LS93N/ORDER.md)|104|20|8|61|15|11.0|20|
|X|[TC74HC173AP](TC74HC173AP/ORDER.md)|104|32|14|115|0.04|29.0|23|

周辺電流は上側の 3.3 kΩ・10 kΩ、FC/RNG の 1.5 kΩ、タイミング用 7.5 kΩ・20 kΩ、表示用 4.7 kΩ を各 5.25 V ÷ (0.99 × 抵抗値) として合算。三態分圧の下側 3.3 kΩ も別に加算して多めに見積もった。LED の順電圧はゼロと仮定。ICC は [資料別の試験条件](../_preflight/pins.json) の値。降下は丸め前の合計 mA × 0.76 Ω を mV に切り上げた参考値。外部治具、動的負荷、突入、温度、端子・計器・銅箔の降下は別。**定常最大電流の保証や電流制限の設定値には使えない。** SN74ALS218 は ICC 未確定のため合計を出さない。

## 電源入口の判断

|検討点|案 A　R1 の入口を維持|案 B　この R2 で試算|
|---|---|---|
|配線|J1.1 → T500 mA → 1N5822 の A から K → JP1|J1.1 → [F1](https://jlcpcb.com/partdetail/DOWO-500mA24V/C2984676) → Q1 の D から S → JP1。J1.2 と G は GND|
|降下|順電圧 + ヒューズの降下。例として [Vishay 1N5822](https://www.vishay.com/docs/88526/1n5820.pdf) の 0.525 V は 3 A 時。今回の低電流での保証には使えない|[AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) の 25 ℃、VGS = −4.5 V で最大 60 mΩ。PTC の R1max 0.70 Ω と合わせた常温目安。Q1 は 1=G、2=S、3=D|
|保護|溶断後は交換。型式・遮断容量・時間電流曲線の確定が必要|PTC 24 V、保持 0.5 A、トリップ 1 A。保持と動作は温度・時間に依存。冷却後に再導通し得る。精密な遮断器ではない|
|蓄電|有極性 47 µF / 10 V|[47 µF / 16 V X5R](https://jlcpcb.com/partdetail/C77101)。5 V 印加時の実効容量、温度・経時変化、低 ESR での突入とケーブル共振を測る|
|作業|入口 3 点追加の手実装。R2 のランドに差替不可|入口も上面実装候補。PTC と C2 は品種追加による費用が生じる|

J1 が 5.00 V なら 4.75 V までの全経路の余裕は 250 mV。181 の例では案 B の計算分 193 mV を引くと約 57 mV。電流計を含む残りの経路や温度で簡単に不足し得る。案 A も案 B も無負荷から最大負荷まで実測が必要。Q1 は逆極性対策で、オン時の逆流、外部 I/O 経由の給電、過電圧を遮断しない。電源を並列接続しない。**外部の電流制限・過電圧保護を必須とし、入口採用・発注・通電は所有者の確認まで保留。**

## 承認後の受入試験

1. 無通電で部品照合。U1 空、J1.1 正、J1.2 と J2 両端は GND。Q1 の 1 番、青 LED の K、SW の 1・2・3 と固定脚を確認。SW は 1・2 同電位、3 が GND。リンク装着時に L 側だけ GND に落ち、H 側では 3.3 kΩ で上がることを導通・抵抗で検査。H/L の実際の倒し方向も初品で確認。外部治具を外し、電源間の短絡がないことを確認する。
2. 空ソケット、模擬負荷の順で、外部安定化電源を使用。J1 の設定 5 V、上限 5.25 V。U1 各電源対を測り、4.75〜5.25 V 外、過渡超過、発熱や異常電流で中止。181 は 24–12、182 は 16–8、S124 は 16–9 と 15–8、141 は 5–12、93 は 5–10。電流計は電源を切り JP1 短絡片の代わりに直列に入れる。表示・バイアスも含む基板負荷の測定であり、DUT 単体の ICC と区別する。計器の負担電圧も測り直す。
3. IC の挿抜・配線変更は全電源を切り放電後。手動入力は J(k+10) を短絡して SWk を操作。**外部から駆動するときは該当リンクを外し、1 番ピンを使用。** リンクを残すと L 側で外部出力が GND に短絡する。EXT は 1 番が直列抵抗経由、2 番が GND。短絡片禁止。出力有効と治具の駆動を相互排他にし、方向反転時は両方とも解放。機械接点はクロックや単発パルスに使わない。
4. LED 点灯は L の目安。4.7 kΩ の表示枝は最大約 1.13 mA。低電流時の視認性と VOH/VOL は別に測る。開放コレクタの 3.3 kΩ 枝は最大約 1.61 mA。三態は LED を付けず、高インピーダンスで中間電位と解放を確認。141 は **5 V 模擬負荷だけ**。高圧・管の接続は禁止。試験は R1 の型番別ベクタを使い、結果・波形・基板版を [台帳の保存先](../../docs/ledger-storage.md) に従って記録。真贋は別判断。

## 再生成と検査

リポジトリ直下で実行。KiCad の Python と CLI を同じ版で使う。出力先は毎回新設し、保存版を上書きしない。

```powershell
$k = "C:/Program Files/KiCad/10.0/bin"
$run = ".temp/bench-" + [guid]::NewGuid()
& "$k/python.exe" -X utf8 scripts/generate_bench_pcba.py --out "$run/rebuild" all
python scripts/export_bench_pcba.py --cli "$k/kicad-cli.exe" "$run/rebuild" "$run/export"
& "$k/python.exe" -X utf8 scripts/audit_bench_pcba.py --root "$run/rebuild" --zip-root "$run/export"
& "$k/python.exe" -X utf8 scripts/audit_bench_pcba.py
& "$k/python.exe" -X utf8 scripts/test_bench_pcba.py
python scripts/test_preflight_vectors.py
python scripts/preflight_coverage.py --check
```

生成は `ccp8`、`others`、個別型番にも対応。部分生成時は監査にも同じ型番を列挙する。ERC と回路図一致を含む DRC は別に、[R1 の検査方法](../_preflight/README.md#再生成と検査) に従い `kicad-engineering` の probe 後、兄弟ライブラリを含む保存版コピーで全設計を実行する。変更時は ZIP・BOM・CPL と個別確認票も作り直し、承認履歴は版ごとに保存。

ライブラリは [KiCad 標準フットプリント](https://gitlab.com/kicad/libraries/kicad-footprints) の工具穴とテストパッドからマスク余白とシルク半径を調整したもの（[ライセンス](https://www.kicad.org/libraries/license/)）および [既存スイッチ](../_carrier/Specimen.pretty) のモデル参照を調整したもの。実物の機械寸法は別に照合する。
