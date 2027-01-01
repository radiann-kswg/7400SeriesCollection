# UNI32 R5　再投入防止と監視時間の審査資料（2027-01-01 JST）

4系列共通の検討。回路図、main.cpp、rails.h は4系列で同一。実機は全件HOLD。装着・通電・実機書込み・発注不可。以下は設計審査の材料であり、部品変更や配線の指示を含まない。

## 瞬断後の扱い

**初版から独立して再投入を禁止する案Bを推す。採否はMuseと所有者の二者DR待ち。** 案AはPG低下を割込みで記録し、その後の更新を止める案。記録前やESP32停止中にPGが復帰すると、ARMが有効な間はENが再び上がり得る。[既存の模擬例](2027-01-01_uni32-restart.md)では新しいパルスなしでも再投入された。割込みを取りこぼせばファームが更新を続ける可能性もあり、「数十msだけ」とは限定できない。

U2はTPS2553DBVR-1。ENの切替や電源再投入で過負荷時のラッチを解除し得る。[TI SLVS841G 表4-1・9.1.1、pp.3,18](https://www.ti.com/lit/ds/symlink/tps2553.pdf)。繰返し短絡の総電荷をFAULTの遅延だけで限定しない。表4-1の認証上限210 kΩに関係するのはU2のR91（220 kΩ）。同じ抵抗値のR65はU12のタイミング用。

案Bの要件候補は、異常を保持して許可を消し、PGや3.3 Vの復帰だけでは戻さないこと。電源投入時も禁止から始める。手動確認の新しい操作、放電確認、U3/4の方向と出力の再設定・読戻し、U8〜11の照合、その後の新しいパルスを区別する。確認の押し続け、電源順序、故障時の抑止、短い異常の捕捉は要検証。**PGを落とさない過電圧と信号経由の給電は別問題。** [R72の比較](2027-01-01_uni32-voltage.md)も未採用。VFとVPは別の測定点であり、各しきい値の大小だけから動的な順序を保証しない。

## PGを記録できるか

[保存回路図](../pcb-demo/_uni/UNI32/UNI32.kicad_sch)の写しのkicad-happy解析結果を[生成元](../scripts/uni32_protection.py)と照合。PG_OKはU5.3、Q6ゲート、VP側R61（10 kΩ）、GND側R62（33 kΩ）だけ。U13の1・6番は同じUVに接続し、2出力を個別には読めない。いずれもFeatherへの記録配線はない。

PG解放時の無負荷近似は VP × R62 / (R61 + R62)。VP=5.10 Vで3.914 V。VP=4.75〜5.25 Vと各抵抗±1%で3.628〜4.048 V。漏れ・過渡を含めない。[ESP32-S3 v2.2 p.65 表5-4](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf)で3.3 V時のH入力上端は3.6 V。**PG_OKを直接つながない。** 読み出す場合は給電順序、無給電時の逆流、Q6の駆動を妨げない入力負荷を含めた変換・分離が必要。

- [Feather 5691の設計データ](https://github.com/adafruit/Adafruit-ESP32-S3-Reverse-TFT-Feather-PCB/tree/633459d74623227a18f7c4b1594db0840ba5592d)のJP1はJ2と番号が逆。J2.13＝JP1.4＝MISO（GPIO37）は表示器の端子に接続されていない。一方、Arduino-ESP32 2.0.17のSPI.cppではFSPI既定初期化でMISOを割り当てる。表示専用にMISOを外せるか、リセットからの端子状態を含めて再検査するまで候補に限る。
- J2.16＝JP1.1＝TXD0（GPIO43）は既定UART出力なので避ける。[ESP32-S3-MINI-1 v1.7 pp.11–12 表3-1](https://documentation.espressif.com/esp32-s3-mini-1_mini-1u_datasheet_en.pdf)。ほかの未配線端子には[操作部の9入力](../pcb-demo/_uni/README.md)と表示用SPIを含む。現状のまま独立した3入力は確保できない。

## I²Cの立上りと周期

[TI TCA9539PWR SCPS202C pp.7–8,28](https://www.ti.com/lit/ds/symlink/tca9539.pdf)と[NXP PCA9535CPW Rev.6 pp.20–21](https://www.nxp.com/docs/en/data-sheet/PCA9535_PCA9535C.pdf)で400 kHz・立上り上限300 nsを確認。端子容量の最大値を足すと、4個のTCAと2個のPCAでSCLは4×8＋2×10＝52 pF、SDAは4×9.5＋2×10＝58 pF。配線、Feather、ソケット、測定器などは別。上記PDFは2027-01-01に該当表を画像で目視、読取確度95%。

[Featherの各10 kΩ](https://learn.adafruit.com/esp32-s3-reverse-tft-feather/pinouts)はFeather側R13の2・3回路でVSENSORへ、UNI32のR5/R6各4.7 kΩはV33へつながる。両方が3.3 Vなら合成約3.197 kΩ。30〜70%の立上りを0.8473 RCとすると、300 nsに対応する総容量は公称110.7 pF。4.7 kΩだけなら75.3 pF。どちらも許容値の保証ではない。

[比較回路](2027-01-01_uni32-i2c.cir)を `ngspice -b 2027-01-01_uni32-i2c.cir` で実行。仮に100 pFのとき、両電源あり270.9 ns、10 kΩ側を開放すると398.2 ns。さらにVSENSORを0 Vに強制した別条件では線が2.245 Vまでしか上がらず、PCAのH下限2.31 Vに届かない。実際の停止時インピーダンスと逆流は不明。起動・停止の両順序で確認する。

[仮想処理](../pcb-demo/_uni/firmware/src/rails.h)の更新前後で、6個×2対×2回＝24読出し、各45クロックと仮定。バスのクロック分だけで100 kHz時10.8 ms、400 kHz時2.7 ms。実装の待ち、START/STOP、ADC、割込みと処理時間を含まない。

[表示処理](../pcb-demo/_uni/firmware/src/main.cpp)のpaintは240×135×16ビットを同期送信する。Adafruit ST7789 1.11.0のcommonInitからbeginの既定32 MHz、GFX 1.12.4のdrawRGBBitmapとArduino-ESP32 2.0.17のspiWritePixelsNLを照合。32 MHzをそのまま出せても全画面の画素だけで16.2 ms。400 kHzの読出しとloopのdelay(5)を同じ更新間隔に入れる試算で23.9 ms。描画計算・RGB・通信待ちを足す前に、U12の公称約22 msを超える。実機側に更新処理はまだない。

## 残課題

- 監視中の全画面更新やブロックする通信を避ける。期限を逃したら更新を打ち切り、復帰後も自走パルスで補わない。Wireの既定タイムアウト50 msを監視の待ち予算に使わない。
- beforeDeadlineは直前の実際のパルスからの経過時間で判定し、発行直前の遅延・クロック誤差を差し引く。[U12の定数](../pcb-demo/_uni/HARDWARE.md)に対する15〜31 msは概算。最短保証・実バスの最悪時間ともに未確定なので、期限の数値は決めない。
- 比較回路はngspice 47の受動模型。基板・ファーム・実装データに変更なし。ERC・DRC、製造データ再生成、見積もり、通電は実施していない。
