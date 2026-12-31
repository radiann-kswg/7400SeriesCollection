# 液晶用の書体

[ShapoFont](https://github.com/shapoco/shapofont) の GFX 向け 1 bpp 埋め込み方式を参考にした。src/font.h は独自にラスタライズした 8 × 12 の字形列。GFX の drawBitmap と整数倍描画を使い、UTF-8 をグリフ番号へ変換する。ShapoFont のコードやフォント本体は含めない。

- UI記号・数字・英字は [x8y12pxDenkiChip](https://github.com/hicchicc/x8y12pxDenkiChip)。Copyright 2026 The x8y12pxDenkiChip Project Authors。配布条件は [SIL OFL 1.1](OFL.txt)。生成したUI用部分集合は uiFont と呼ぶ。元TTF SHA-256 は 766635893584b34b9a35e1ca70598e05ff1a703ec4f962ca2feb1d990c93f990。
- 型番欄は [門真 なむ（Num Kadoma）/ Little Limit の k8x12](https://littlelimit.net/k8x12.htm) 2021-05-05版。原本の [利用条件](https://littlelimit.net/font.htm) に従い、無保証で再配布。k8x12.ttf SHA-256 は f810d41373e7f1dcb7c7adaafba2dd8b018ecba49182463b5a9601ffafafe6d5。英数字は等幅にするため全角字形を使用。原綴りは保持。А〜я、Ё、ёの字形が含まれ、カタログの文字集合を検査する。英字とキリルの同形文字は系列表示も照合する。
- フォント見本や別書体のTTFは配布しない。型番欄の2倍表示は16×24。基板上の固定文字とは別管理。
