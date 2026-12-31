# BENCH R3　単体試験基板の電源比較

**比較試作・採用審査前。発注、通電、実機への接続は保留。** [D45](../REQUIREMENTS.md) の自己復帰ヒューズ、P チャネル FET、セラミックコンデンサ、φ2 mm 測定パッドを維持する。[R2 全 20 型番](../_preflight_pcba/README.md) のうち、[残る 18 型番の比較](APPLICATION.md) を経て下記の 3 枚に低抵抗 PTC とラッチ式電流制限を組み合わせた。ほかの型番への一括変更は行わない。

|確認票|U1 の電源対|R91|U2 の制限推定値 下側 / 中央 / 上側|外部電源の設定案|
|---|---|---|---|---|
|[CCP8　SN74S181NC](SN74S181NC/ORDER.md)|24–12|60.4 kΩ ±1%|387 / 436 / 491 mA|室温・無外部負荷で 350 mA を審査。実測前|
|[CCP8　SN74S124N](SN74S124N/ORDER.md)|16–9、15–8|82 kΩ ±1%|284 / 323 / 369 mA|室温・無外部負荷で 250 mA を審査。両出力有効時は未測定|
|[CCP16 候補　SN74ALS218](SN74ALS218/ORDER.md)|20–10|120 kΩ ±1%|193 / 223 / 258 mA|最大 ICC が不明のため保留|

上面 PCBA 候補は各フォルダの `bom.csv` と `cpl.csv`。同じフォルダの R3 ZIP と組み合わせる。端子台・ヘッダ・空の DIP ソケットは `hand.csv`。測定パッドにピンは載せない。R1、R2 の BOM・座標・製造 ZIP と混在させない。検査記録と保留事項は [181・218 の記録](../../work-in-progress/2026-12-31_bench_power.md) と [18 型番の判断と 124 の検査](../../work-in-progress/2026-12-31_bench_selection.md) にまとめた。

## 端子電圧の試算

以下は [保存配線からの計算](dc.csv) の 0.25 mm 格子の行。入力は J1 両端の負荷時電圧。ケーブルの降下は J1 に至るまでに別途生じる。電圧は U1 の電源端子対。**実測値・全条件での最小値ではない。**

|IC と版|DUT 仮定|全経路降下|J1 = 5.00 V|J1 = 4.95 V|J1 = 4.95 V・温度感度例|
|---|---:|---:|---:|---:|---:|
|181 R2|220 mA|226.6 mV|4.773 V|**4.723 V**|**4.705 V**|
|181 R3|220 mA|142.6 mV|4.857 V|4.807 V|4.778 V|
|124 R2、15–8|150 mA 出力無効|149.7 mV|4.850 V|4.800 V|4.788 V|
|124 R3、15–8|150 mA 出力無効|95.2 mV|4.905 V|4.855 V|4.835 V|
|218 R2|46 mA 標準のみ|56.5 mV|4.944 V|4.894 V|4.889 V|
|218 R3|46 mA 標準のみ|35.2 mV|4.965 V|4.915 V|4.907 V|

- [TI SDLS136 p.8、1988-03](https://www.ti.com/lit/ds/symlink/sn54s181.pdf#page=8) の SN74S181 は 4.75〜5.25 V、0〜70 ℃。ICC は標準 120 mA、上限 220 mA は推奨 VCC 最大、Note 3 の指定 2 組、出力開放時。基板上の LED・プルアップや実動作は別条件。入力 L の吸込電流を同じ電源に二重加算しない。外部から供給される電流は別経路で点検する。
- [TI SDLS201A pp.1,3](https://www.ti.com/lit/ds/symlink/sn74s124.pdf#page=3) の SN74S124 は最大 150 mA が両出力無効・開放時の 2 電源の合計。出力を禁止しても内部発振は続く。16–9 と 15–8 にそれぞれ全負荷が集中した場合を別々に解いた。共通の R93 では系統別の電流は測れない。R3 は周辺 17.886 mA と仮枠 1 mA を含め 168.886 mA。温度感度例で直列計器 30 mV を追加した 15–8 は R2 4.758 V、R3 4.805 V。発振時の電圧変動・周波数・出力間の干渉は要実測。
- [TI ALS/AL 1983 印刷 2-154、PDF 176](https://ftpmirror.your.org/pub/misc/bitsavers/components/ti/_dataBooks/1983_TI_ALS_AL_Logic_Circuits_Data_Book.pdf#page=176) の SN74ALS218 は 1982-04 予備仕様。**標準 46 mA、最大欄は空白**。ICC の行は 5.5 V、標準値の共通脚注は 5 V・25 ℃。5 V 換算約 230 mW は参考。5.5 V を印加しない。短絡電流を ICC と読み替えない。[端子と出典](../_preflight/pins.json)・[機能試験保留条件](../_preflight/CCP16.md) も参照。
- 周辺電流は 5.25 V、抵抗 −1%、LED の順電圧ゼロで計算。181 は 3.3 kΩ ×15 と 4.7 kΩ ×8、218 は 3.3 kΩ ×8 と 10 kΩ ×8。R3 は R94 も加え、U2 と障害信号に共通経路全体で 1 mA を仮置き。181 の R3 は 254.661 mA、218 の R3 は 64.629 mA の計算例。治具・動的負荷は別。
- 保存版の配線長を線幅で割り、VCC 面（JP1.2 から U1 又は R93）と GND 面（U1 から J1.2）の塗りつぶしを等抵抗格子で近似。線幅の変化、サーマル、面の切れ目を反映し、分散負荷は主経路に集中させた。多端子の電流分布そのものは解いていない。格子 0.50 と 0.25 mm で常温降下の差は 0.06 mV 未満。実機精度は表さない。
- [銅の抵抗率と温度係数](https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular31e3.pdf) は 20 ℃で 0.017241 Ω mm²/m、0.00393/℃ と仮定。25 ℃・35 µm の 181 は R2 35.04 mΩ、R3 37.75 mΩ。端子、JP1、ソケット、ビア等の未測定分は往復合計 100 mΩ、直列計器は 0 mV。R3 の 181 の例は 254.661 mA × (0.180 + 0.060 + 0.095 + 0.100 + 0.03775) Ω + 220 mA × 0.101 Ω。R2 は U2・R93 がなく F1 に 0.70 Ω を置いた。
- 温度感度例は銅 70 ℃・30 µm、Q1 を仮に 120 mΩ、U2 を 135 mΩ、**PTC は同じ抵抗に据え置き**。181 の R3 で J1 が 4.95 V なら余裕は約 28 mV。さらに 120 mΩ 増えると約 4.748 V、計器負担 30 mV だけでも約 4.748 V で下限を割る。PTC 自己発熱、実装後抵抗、電圧変動、測定誤差も実測する。降下を補うための昇圧は禁止。

## どの異常に対応するか

1. J1.1 → F1 → Q1 の D（3）から S（2）→ VP。G（1）と J1.2 は GND。[Littelfuse 1206L075SLYR](https://jlcpcb.com/partdetail/Littelfuse-1206L075SLYR/C315894) は [Low Rho GD 05.07.21 pp.2〜6](https://xonstorage.z8.web.core.windows.net/pdf/littelfuse_0603l175slyrt_apr22_xonlink.pdf) の R1max 180 mΩ、上限 6 V、保持 0.75 A、トリップ 1.50 A の候補。0.30 秒は **8 A** の規定。R2 より低抵抗だが、保持電流が上がり、耐電圧が下がる。保持電流の参考値は 20 / 40 / 60 / 70 ℃で 750 / 580 / 380 / 310 mA。温度上昇を考慮し、350 mA 案を高温に拡張しない。[AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) の 60 mΩ は VGS = −4.5 V、25 ℃。Q1 は逆極性対策。過電圧やオン時の逆流には外部対策が要る。
2. U2 は [TI TPS2553DBVR-1、SLVS841G pp.4,6〜7,15〜18,37](https://www.ti.com/lit/ds/symlink/tps2553.pdf)。DBV の 1 IN と 3 EN を VP、2 GND、4 はオープンドレインの障害出力 TP91（R92 10 kΩ で VP に接続）、5 ILIM は R91 で接地、6 OUT は VM。C7 100 nF と C9 10 µF は入力、C8 100 nF は出力。**末尾 -1 のラッチ式**を使う。表の値は TI 近似式に抵抗許容差を含めた値で、瞬間ピークを保証しない。[U2](https://jlcpcb.com/partdetail/TexasInstruments-TPS2553DBVR1/C111738)、[181 用 R91](https://www.lcsc.com/product-detail/C23089.html)、[218 用 R91](https://jlcpcb.com/partdetail/26551-0603WAF1203T5E/C25808)、[C9](https://jlcpcb.com/partdetail/C15850) は各 MPN で再照合する。外部電源が先に制限すると入力低下や再起動が起こり、ラッチが働くとは限らない。
3. VM → JP1 → VCC。C2 47 µF、R94 10 kΩ の放電時定数は公称約 0.47 秒。VCC → R93 → VIC は U1・C1・測定点専用（124 は C3 も含む）。過電流による障害判定の遅延は 3〜11 ms。過電流が必ず 11 ms で消えるとは限らない。逆電位差の判定は 95〜190 mV、遮断まで 3〜7 ms。外部信号からの給電や並列給電を禁止。U2 上流の短絡は U2 で遮断できない。PTC の復帰や熱保護による再導通を想定し、障害後は出力を切り、原因確認まで再投入しない。
4. 181・218 の C8・C2・C1 をすべて +10% と置くと 51.92 µF。5.25 V までの電荷 273 µC を「U2 下側推定値 − 定常負荷」で割る単純例は 181 で約 2.05 ms、218 で約 2.11 ms。外部 350 mA を先に適用すると 181 は約 2.86 ms。124 は C3 も含め 52.03 µF、273 µC。下側推定 284 mA なら約 2.37 ms、外部 250 mA を先に適用すると約 3.37 ms。外部 CC が先なら U2 の過電流タイマが起動するとは限らない。いずれも起動や遮断の保証には使えない。入力側 C7・C9、電源制御遅れ、CC 動作、実効容量、IC 起動時電流、ケーブル共振は別。空ソケットでも低い電流制限で立ち上がりが遅くなり得る。無理に制限値を上げず、起動・停止・負荷変化時の波形を審査する。

## 承認後に測定する場合

1. 室温、既知の負荷、単一の安定化電源、外部 OVP と電流制限が前提。**活線接続禁止。** 電源・治具の出力を切り、放電確認後に J1、JP1、模擬負荷、測定器を接続し、接続後に出力を入れる。取り外しも出力 OFF・放電確認後。JP1 を抜いても VP・VM は活き得る。TP91 が H でも出力は保証されない。
2. DUT を挿す前に空ソケット、次に既知の抵抗負荷で J1、U1 の各電源対を直接測定し、起動・負荷変化・停止の波形も記録。無負荷時の上振れにも注意。U1 で 5.25 V 超、立ち上がり後 4.75 V 未満、CC 移行、TP91 の異常、電源の異常発振、温度上昇異常があれば出力を切る。DUT で故意の短絡試験をしない。
3. JP1 は原則短絡片。直列電流計に替えると下流の表示やバイアスも含み、U2 自体・R92 は含まない。電流計の負担電圧は別途確認。J1 入力電流、JP1 電流、DUT 枝電流を分けて扱う。
4. JP1 短絡で、フローティングの高入力抵抗計又は適合する差動プローブを TP92（S+）と TP93（S−）へ。**どちらも GND ではない。接地クリップ禁止。** [R93](https://jlcpcb.com/partdetail/26077-1206W4F100LT5E/C25334) は 100 mΩ ±1% の 2 端子品。公称 1 mV で 10 mA、181 の 220 mA で 22 mV、218 の 46 mA で 4.6 mV。100 µV のオフセットで 1 mA ずれる。部品表の温度係数 ±800 ppm/℃ では 45 ℃差でさらに最大約 3.6% 分変わり得る。温度感度例の R93 は 101 mΩ 固定。温度差と配線抵抗分は別に評価する。
5. 同じ温度・測定レンジで無負荷オフセットと既知の 2 負荷を測り、配線込みの傾き ΔV/ΔI で校正する。定常値は（測定差電圧 − オフセット）÷ 校正抵抗。C1（124 は C3 も含む）の充放電・測定器への分流、I/O 経由の注入は分離できない。IC 個体の電流をデータシートと比較する場合は同一の入力・負荷条件を用意する。218 の非選択・読出し・書込みは別記録とし、標準値の超過だけで不良としない。
6. [記入用 CSV](measurement-template.csv) は空欄のまま配布する。個体情報・写真・実測値は [台帳保存規則](../../docs/ledger-storage.md) に従い別に保存する。基板合否は真贋判定と独立。

## 再生成と検査

リポジトリ直下、KiCad 10.0.9 と同梱 Python 3.11 で確認。下の例の `$k` は使用する KiCad の bin ディレクトリ。保存原本に上書きせず、[R1 の検査手順](../_preflight/README.md#再生成と検査) に従い kicad-engineering の probe 後、型番ディレクトリに加え兄弟の BenchSMT.pretty と BenchPower.kicad_sym も写す。各コピーで ERC と回路図との一致を含む DRC を行い、報告はプロジェクト外へ。ZIP・CSV は再生成物で確認し、ORDER.md は版ごとに手で審査する。

```powershell
$k = Join-Path $env:ProgramFiles "KiCad/10.0/bin"
$run = ".temp/bench-power-" + [guid]::NewGuid()
& "$k/python.exe" -X utf8 scripts/generate_bench_power.py --out "$run/boards" SN74S181NC SN74S124N SN74ALS218
python scripts/export_bench_pcba.py --revision 3 --cli "$k/kicad-cli.exe" "$run/boards" "$run/fab"
& "$k/python.exe" -X utf8 scripts/audit_bench_power.py --root "$run/boards" --zip-root "$run/fab"
& "$k/python.exe" -X utf8 scripts/audit_bench_power.py
& "$k/python.exe" -X utf8 scripts/bench_supply_limits.py --check
```

DC の計算と試験には同梱 NumPy・Shapely のほかに SciPy を使用。下記は同梱環境を変更せず一時出力内に導入する例。再計算時は電流の根拠を表す ICC_basis 列を保持する。接点と直列計器を変更する場合は最後のコマンドに `--contact-mohm 100 --burden-mv 0` のように実測値を指定する。

```powershell
python -m pip install --only-binary=:all: --python-version 3.11 --no-deps --target "$run/math" scipy==1.17.1
$start = "import sys,runpy;sys.path[:0]=['scripts',r'$run/math'];runpy.run_path(sys.argv.pop(1),run_name='__main__')"
& "$k/python.exe" -X utf8 -c $start scripts/test_bench_power.py
& "$k/python.exe" -X utf8 -c $start scripts/bench_voltage_drop.py
```
