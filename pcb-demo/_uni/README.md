# UNI32　DIPロジックの参照・単体試験板

[基板と電源審査](HARDWARE.md) ｜ [KiCad](UNI32/UNI32.kicad_pro) ｜ [収録番号](firmware/catalog.csv) ｜ [試験モデル](firmware/models.csv) ｜ [表示フォント](firmware/FONTS.md)

**試作 R2、発注とDUT通電は保留。** 1枚につき1個を切電して差し替える。R2 はVCCが最終ピン、GNDが左列最下端の14/16/20/24/28/32ピン専用。画面のピン表示は特殊電源や参考品も含む。装着可否は[電源選択表](HARDWARE.md#電源選択)を参照する。4系列は同一基板に異なる型番表を書き込む。発注を4種類に分ける必要はない。表示・照合は単独の5691で実行できる構成。標準版ではENをLに固定し、DUTの自動駆動を含めない。2026-12-31時点で実機未試験。

## 画面と切替入力

1. [PlatformIO](firmware/platformio.ini) で firmware ディレクトリから `pio run -j 1`。ESP32-S3 **Reverse TFT** Feather #5691 専用。Adafruit GFXとST7789、横240×135。書込みは別工程。
2. D1 / D2で前後、長押しで25件ずつ移動。D0長押しで系列を切替。電源投入時はD0を押さない。D0短押しで詳細と一覧を往復。詳細ではD1 / D2で試験番号を変更。USBシリアルから原綴りの型番をUTF-8・LFで送っても選択できる。
3. 上段は1番から、下段は末尾から。1はH、0はL、下線は入力、+と−は電源、ドットは判定対象外。RCは発振・パルス、LOADは外部負荷、BUSは方向・解放、SEQは順序、PARTは部分照合を伴う。FやZ、開放、極性の変化を二値の合格に読み替えない。NO PROFILE時に既定の別型番へ置き換えない。
4. 一覧のREFは共通の参考型番。互換候補の詳細は比較先モデルのピン順で、現物への結線指示には使えない。真理値の参照、外部記録との比較、実際の自動試験は別扱い。カタログの全行がHOLD。

## PCとの照合

115200 bps、STX (02 hex) ＋UTF-8 JSON＋ETX (03 hex)、本文は192バイトまで。1応答ごとに次を送る。型番名は完全一致。以前の試作案に合わせた set と run の例を示す。mapや電源切替は受け付けない。

```json
{"cmd":"set","ic":"SN74HC151N"}
{"cmd":"run","case":1}
{"cmd":"check","case":1,"actual":32}
```

- set の ok は選択成功。run は1始まりの行を表示し、入力対象 drive、出力対象 sense、Hのビット集合 high を返す。実機の成功判定と区別するため常に power=false、ok=false。数値はDIPの1番をbit0とする符号なし十進マスク。001番ベクタで151の全入力Lなら6番のみHで32。
- check は外部で取得済みの actual を表示。diff は drive と sense の範囲で不一致のあるビット。差0は入力と照合対象の二値が一致した意味に限る。画面の IMPORT は外部記録。実測の有無・状態を記録者が確認する。
- 固定モデルのない番号も、選択後に既知のテスト行を vector で設定し check できる。例は1・2番にL、3番にHを期待する14ピンの一行。ピン数は2〜32の偶数、driveとsenseは互いに素でsenseは空不可。電源や非対象ピンは含めない。USER 行はRAMのみ。原資料と照合済みの行を使用する。シリアル経由で実出力は変更できない。

```json
{"cmd":"vector","pins":14,"drive":3,"sense":4,"high":4}
{"cmd":"check","actual":4}
```

## 検査と更新

- 基板と同じディレクトリ構成で作業用コピーを作る。KiCad 10.0.9 と kicad-engineering の probe 後に、コピーに対し ERC と DRC（schematic parityを含む）を直列実行。KiCad付属Pythonで `audit_io.py`、通常のPythonで `test_uni.py` を実行する。`engine_test.cpp` はPCのC++11用、同フォルダを作業ディレクトリにして実行。試験中も実機不要。
- `python export_review.py <新しい出力先> --cli <kicad-cli>` が製造確認用コピー、9層、PTH・NPTH、ZIP、表面PDF、BOM・CPL・手実装一覧を作成。ZIPに部品表やソフトを混在させない。電源・実装・所有者の承認前に提出しない。
- 74系正本の scripts/generate_uni32.py に空の出力先を渡して設計を再生成する。scripts/check_uni32_fab.py は検査用ZIPを受け取る。KiCadのPythonから74系のscriptsをimport可能にし、3種のシルク用フォントと Pillow が必要。scripts/uni32_catalog.py は4リポジトリを横に並べ、新しい出力先と k8x12_ttf_2021-05-05.zip を渡す。Pillow・fontTools と74系のフォント原本が必要。マスター更新後は catalog.csv、models.csv、frames.bin、src/catalog.h、src/font.h とライセンス・版名を同時更新する。各版の通常ビルドと検査は単独で可能。
- 45モデルのうち44モデルの行はframes.binに格納。1行12バイト、リトルエンディアンのdrive・sense・high。521は組合せ131,072行をengine.hで算出。74系の pinspec、BANK の pins.csv、BENCH の pins.json と preflight_vectors.py、4000系の4030 pinspecが参照元。74x02の1/4/10/13番出力、139の1/15番禁止、148の10〜13・1〜4番入力、157の1番選択/15番禁止、164の3〜6・10〜13番出力を旧案から修正。根拠は各メーカー資料のピン表を優先。
- 物理駆動の審査用分岐は完全型番 SN74ALS521N と SN74LS00N の静的一行だけが候補。通常ビルドには入らない。キーを抜き、外部CC/OVP、方向、全入力プルアップ、残電圧、EN遮断、VIC実測、接触確認が済むまで実機使用禁止。交換時の放電待ちをソフトでは保証しない。基準は [TI SDAS224B pp.2,4,6,7](https://www.ti.com/lit/ds/symlink/sn74als521.pdf) と [TI SDLS025D pp.3,5,6](https://www.ti.com/lit/ds/symlink/sn74ls00.pdf)、Nパッケージ。2026-12-31照合。合否の確定や部品の採用は行っていない。
