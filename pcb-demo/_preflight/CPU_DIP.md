# 3 機種の DIP IC と試験基板の対応

[試験基板](README.md)・[対象の読み方と別治具](CPU_SCOPE.md)・[高度 IC の要件](PLAN.md)

設計元は `7400SeriesProcessor 8cd09954`、`7400SeriesDecimalistProcessor 0286746d`、`BiQuinaryDecimalistStructure 47e6ab4d`。`python scripts/preflight_coverage.py --check` で照合する。生成元の設計判断を確認した後で `--write` を使う。

- 調査対象 **82 番号**の内訳は専用基板あり 20、既存タイルのみ 47、いずれもなし 15。機種をまたぐ同じ番号は一度だけ数える。比較・非 DIP・未確定も含む。個体の合否や、使用可能な実型番数を示す集計ではない。
- **8** は 7400sCCP8 のカード 33 番号に加えて未実装の役割・表示案を記載。**16** は 7400sCCP16 の継承・換装・比較 53 番号。**X** は X5Y2DP の out と基底 5 カードで 13 番号、ほかに表示候補がある。括弧内はカード名。周辺案は採用の有無を表さない。
- 専用基板はリンクの実型番だけが対象。「試験候補」は CPU 採用品や既存カードとの適合未確認。タイル列はリンク先に保存基板・回路図・BOM があり、一覧と端子方向が対応したもの。8 と X の後の「名称」は CPU 側の端子名・方向が一致、「方向」は方向のみ一致。「未照合」は比較元がない。「差異」は使用保留。CPU 側の採用メーカーと同じか、負荷・速度が合うかは別に確認する。

|汎用番号|8 カード・役割|16 候補|X カード・役割|8 周辺案・比較|専用基板|タイル照合|試験項目案|
|---|---|---|---|---|---|---|---|
|74x00|SN74ALS00AN (ctrl)<br>SN74AS00N (ctrl)<br>loader 案|制御|—|HCT 級 (loader)<br>SN74HCT00N (操作・転送案)<br>番号のみ (pmem_sdp)|—|[8名称](../_carrier/tiles/74x00/)|各ゲートの全入力、他ゲート保持|
|74x02|—|—|SN74HC02N (cell, digit, out, show)|HCT 級 (loader)|—|[X名称](../_carrier/tiles/74x02/)|各ゲートの全入力、他ゲート保持|
|74x04|—|—|—|番号のみ (sram_seq)|—|[未照合](../_carrier/tiles/74x04/)|各ゲートの全入力、他ゲート保持|
|74x05|SN74ALS05AN (clk, ctrl)|状態表示|—|—|[SN74ALS05AN](SN74ALS05AN/)|—|6 出力の吸込み・開放|
|74x08|—|—|SN74HC08N (common, digit)|ACT 級 (loader)<br>HCT 級 (loader)<br>番号のみ (pmem_sdp)|—|[X名称](../_carrier/tiles/74x08/)|各ゲートの全入力、他ゲート保持|
|74x10|loader|ローダ|—|番号のみ (pmem_sdp)|—|[未照合](../_carrier/tiles/74x10/)|各ゲートの全入力、他ゲート保持|
|74x11|CD74HCT11E (pmem)<br>SN74ALS11AN (ctrl)|制御|—|HCT 級 (loader)<br>SN74HC11N (nixie_scan, power_entry, power_entry2)|—|[8名称](../_carrier/tiles/74x11/)|各ゲートの全入力、他ゲート保持|
|74x14|loader|キー走査|SN74HC14N (common)|74HC14AP (hex_view, hex_view2)<br>HC14 (loader)<br>SN74HC14N (nixie_scan)<br>型番未定 (boost_stop, nixie_iso)|—|[X名称](../_carrier/tiles/74x14/)|両方向のしきい値と波形整形|
|74x17|—|—|—|CDB417E (hex_view, hex_view2)|—|—|出力の開放と電流。別型番の同定が先|
|74x20|—|—|—|番号のみ (loader_mark16)|—|[未照合](../_carrier/tiles/74x20/)|各ゲートの全入力、他ゲート保持|
|74x21|—|—|—|番号のみ (pmem_sdp)|—|[未照合](../_carrier/tiles/74x21/)|各ゲートの全入力、他ゲート保持|
|74x27|—|—|—|HCT 級 (loader)|—|[未照合](../_carrier/tiles/74x27/)|各ゲートの全入力、他ゲート保持|
|74x30|SN74ALS30AN (ctrl)|制御|—|—|—|[8名称](../_carrier/tiles/74x30/)|各ゲートの全入力、他ゲート保持|
|74x32|SN74ALS32N (ctrl)<br>SN74AS32N (ctrl)<br>SN74HCT32N (pmem)|制御|SN74HC32N (digit, out)|HCT 級 (loader)<br>番号のみ (pmem_sdp)|—|[8名称・X名称](../_carrier/tiles/74x32/)|各ゲートの全入力、他ゲート保持|
|74x74|SN74ALS74AN (clk, ctrl)<br>SN74HCT74N (pmem)|状態保持|—|HCT 級 (loader)<br>HCT74 (hex_view2)<br>SN74HCT74N (nixie_scan)<br>番号のみ (pmem_sdp)|—|[8方向](../_carrier/tiles/74x74/)|初期化・取込み・保持、許可と出力解放の有無|
|74x75|—|—|—|番号のみ (entry3_dr)|—|—|初期化・取込み・保持、許可と出力解放の有無|
|74x86|—|—|SN74HC86N (check, digit)|—|—|[X名称](../_carrier/tiles/74x86/)|各ゲートの全入力、他ゲート保持|
|74x89|SN7489N (ram)|部分積記憶・換装|—|—|—|[8名称](../_carrier/tiles/74x89/)|全番地の交互パターン・隣接保持・極性|
|74x93|loader|キー走査|—|—|[SN74LS93N](SN74LS93N/)（試験候補）|—|外部単発・分周・桁境界・リセット|
|74x109|SN74F109N (clk)|操作|—|—|—|[8方向](../_carrier/tiles/74x109/)|初期化・取込み・保持、許可と出力解放の有無|
|74x112|—|—|—|番号のみ (pmem_sdp)|—|[未照合](../_carrier/tiles/74x112/)|初期化・取込み・保持、許可と出力解放の有無|
|74x124|SN74S124N (clk)|発振|—|—|[SN74S124N](SN74S124N/)|—|専用の外付け定数で周波数・幅を測る|
|74x132|CD74HCT132E (pmem)<br>SN74HC132N (clk)|操作|—|SN74HC132N (resume_hold)|—|[8名称](../_carrier/tiles/74x132/)|両方向のしきい値と波形整形|
|74x138|SN74ALS138AN (io)<br>SN74F138N (io)|並列 I/O|SN74HC138N (cell, check, show)|AHCT 級 (loader)<br>HCT 級 (loader)<br>SN74HC138N (hex_view, hex_view2)|—|[8方向・X名称](../_carrier/tiles/74x138/)|全番地と禁止、単独選択と解除|
|74x139|SN74LS139AN (clk)|制御|SN74HC139N (cell, show)|74F139PC (nixie_scan)<br>AHCT 級 (loader)<br>HCT 級 (loader)|—|[8方向・X名称](../_carrier/tiles/74x139/)|全番地と禁止、単独選択と解除|
|74x141|SN74141N (nixie_141)|数字表示・換装|表示候補|—|[SN74141N](SN74141N/)|—|低圧専用。0〜9 と無効入力。高圧禁止|
|74x148|—|—|SN74HC148N (check)|—|—|[X名称](../_carrier/tiles/74x148/)|全入力の優先順位・連結信号|
|74x151|SN74ALS151N (ctrl)<br>SN74F151BN (ctrl)|ALU|—|74F151 (nixie_scan)|—|[8方向](../_carrier/tiles/74x151/)|各入力単独選択・禁止・出力解放の有無|
|74x153|loader|キー走査|—|HCT 級 (loader)|—|[未照合](../_carrier/tiles/74x153/)|各入力単独選択・禁止・出力解放の有無|
|74x154|CD74HCT154E (ctrl)|制御|—|CD74HC154EN (hex_view, hex_view2)|[CD74HCT154E](CD74HCT154E/)|—|全番地と禁止、単独選択と解除|
|74x155|—|—|—|SN74LS155AN (nixie_scan)|—|[未照合](../_carrier/tiles/74x155/)|全番地と禁止、単独選択と解除|
|74x156|loader|キー走査|—|SN74LS156N (loader)|—|[未照合](../_carrier/tiles/74x156/)|全番地と禁止、単独選択と解除|
|74x157|CD74ACT157E (pmem)<br>SN74AS157N (bsel)<br>SN74F157AN (bsel, clk)<br>SN74HCT157N (pmem)|オペランド選択|—|AHCT 級 (loader)<br>HCT 級 (loader)<br>SN74ALS157AN (nixie_scan)|—|[8方向](../_carrier/tiles/74x157/)|各入力単独選択・禁止・出力解放の有無|
|74x161|SN74F161AN (pc)<br>SN74HC161N (pc)|命令番地|—|HCT 級 (loader)|—|[8方向](../_carrier/tiles/74x161/)|外部単発・分周・桁境界・リセット|
|74x163|—|—|—|SN74HC163N (hex_view, hex_view2)|—|[未照合](../_carrier/tiles/74x163/)|外部単発・分周・桁境界・リセット|
|74x164|—|—|—|番号のみ (sram_seq)|—|[未照合](../_carrier/tiles/74x164/)|シリアル取込み、リセット、各段出力|
|74x169|—|スタック・追加|—|—|[SN74LS169BN](SN74LS169BN/)（試験候補）|—|同期ロード・上下計数・保持・桁上がり|
|74x170|表示案 D35|—|—|SN74LS170N (nixie_scan)|—|—|全番地の交互パターン・隣接保持・極性|
|74x173|—|—|TC74HC173AP (cell, out)|—|[TC74HC173AP](TC74HC173AP/)|—|初期化・取込み・保持、許可と出力解放の有無|
|74x174|パネル案|—|—|SN74HC174N (操作・転送案)|—|[未照合](../_carrier/tiles/74x174/)|初期化・取込み・保持、許可と出力解放の有無|
|74x175|—|—|TC74HC175AP (common)|74F175 (nixie_scan)<br>HD74LS175P (nixie_scan)|—|[X名称](../_carrier/tiles/74x175/)|初期化・取込み・保持、許可と出力解放の有無|
|74x181|SN74S181NC (alu8)|ALU|—|—|[SN74S181NC](SN74S181NC/)|—|全選択と 4・8・12 bit 桁上がり|
|74x182|SN74S182N (alu8)|ALU|—|—|[SN74S182N](SN74S182N/)|[8方向](../_carrier/tiles/74x182/)|全選択と 4・8・12 bit 桁上がり|
|74x189|SN74LS189AN (ram)|部分積記憶・換装|—|—|—|[8名称](../_carrier/tiles/74x189/)|全番地の交互パターン・隣接保持・極性|
|74x193|loader|ローダ|—|SN74HC193N (loader)<br>SN74LS193N (loader)|[SN74HC193N](SN74HC193N/)|—|外部単発・分周・桁境界・リセット|
|74x218|—|演算比較案|—|—|[SN74ALS218](SN74ALS218/)（試験候補）|—|全番地の交互パターン・隣接保持・極性|
|74x221|loader|キー走査|—|—|[SN74LS221N](SN74LS221N/)（試験候補）|—|専用の外付け定数で周波数・幅を測る|
|74x240|SN74ALS240AN (acc, pmem)<br>SN74LS240N (pmem, ram)|部分積記憶・換装|—|MC74F240N (nixie_scan)<br>MC74HCT240AN (hex_view, hex_view2)<br>MD74HCT240RE (hex_view, hex_view2)<br>SN74ABT240AN (boost_stop, nixie_iso)<br>SN74ACT240N (boost_stop, nixie_iso)|—|[8名称](../_carrier/tiles/74x240/)|群ごとの許可・極性・解放と表示負荷|
|74x241|SN74LS241N (ctrl)|状態表示|—|—|—|[8方向](../_carrier/tiles/74x241/)|群ごとの許可・極性・解放と表示負荷|
|74x244|SN74ALS244CN (bsel, io, pmem)<br>SN74LS244N (pmem)|並列 I/O|—|—|—|[8名称](../_carrier/tiles/74x244/)|群ごとの許可・極性・解放と表示負荷|
|74x245|—|CPU 側への移設案|—|—|[SN74HC245N](SN74HC245N/)（試験候補）|—|方向・出力解放・切替中の競合。専用治具|
|74x251|—|—|—|SN74LS251N (nixie_scan)|—|—|各入力単独選択・禁止・出力解放の有無|
|74x257|SN74ALS257AN (rsel)<br>SN74F257N (rsel)|結果選択|—|—|—|[8方向](../_carrier/tiles/74x257/)|各入力単独選択・禁止・出力解放の有無|
|74x259|—|—|—|番号のみ (loader_mark16)|—|—|各番地書込みと非選択出力の保持|
|74x273|loader|手入力・換装|—|74LS273N (nixie_scan)<br>HCT273 (hex_view2)<br>SN74AHCT273N (loader)<br>SN74HCT273N (loader)|—|[未照合](../_carrier/tiles/74x273/)|初期化・取込み・保持、許可と出力解放の有無|
|74x283|—|—|CD74HC283E (digit)|—|—|[X名称](../_carrier/tiles/74x283/)|両加数とキャリー全組、桁境界|
|74x284|SN74284N (mul)|部分積|—|—|[SN74284N](SN74284N/)|[8名称](../_carrier/tiles/74x284/)|各 256 組と上下の積を結合|
|74x285|SN74285N (mul)|部分積|—|—|[SN74285N](SN74285N/)|[8名称](../_carrier/tiles/74x285/)|各 256 組と上下の積を結合|
|74x299|—|シフト・追加|—|—|[SN74LS299N](SN74LS299N/)（試験候補）|—|方向・出力解放・切替中の競合。専用治具|
|74x374|SN74ALS374AN (acc)|入力保持|—|SN74HC374N (resume_hold)|—|[8名称](../_carrier/tiles/74x374/)|初期化・取込み・保持、許可と出力解放の有無|
|74x377|—|—|—|番号のみ (resume_hold)|—|[未照合](../_carrier/tiles/74x377/)|初期化・取込み・保持、許可と出力解放の有無|
|74x385|—|演算比較案|—|—|—|[未照合](../_carrier/tiles/74x385/)|採用・外形確定後に演算列と境界を確定|
|74x393|SN74LS393N (clk)|発振|—|HCT 級 (loader)<br>SN74HC393N (nixie_scan)|—|[8方向](../_carrier/tiles/74x393/)|外部単発・分周・桁境界・リセット|
|74x414|—|I/O 換装案|—|—|—|—|優先順位と解除。採用まで保留|
|74x416|—|I/O 換装案|—|—|—|—|方向・出力解放・切替中の競合。専用治具|
|74x516|—|演算比較案|—|—|—|—|採用・外形確定後に演算列と境界を確定|
|74x521|SN74ALS521N (rsel)|結果判定|—|—|[SN74ALS521N](SN74ALS521N/)|—|一致、1 bit 差の全位置、禁止、実装後再試験|
|74x540|—|—|—|番号のみ (loader_mark16)|—|[未照合](../_carrier/tiles/74x540/)|群ごとの許可・極性・解放と表示負荷|
|74x541|SN74HC541N (pmem)<br>loader 案|ローダ・状態表示|SN74HC541N (show)|74HC541AP (hex_view, hex_view2)<br>AHCT 級 (loader)<br>HCT 級 (loader)<br>SN74AHCT541N (loader, 操作・転送案)<br>SN74HCT541N (loader, 操作・転送案)<br>番号のみ (pmem_sdp)|—|[8方向・X名称](../_carrier/tiles/74x541/)|群ごとの許可・極性・解放と表示負荷|
|74x556|—|非 DIP 案|—|—|—|—|採用・外形確定後に演算列と境界を確定|
|74x573|CD74ACT573E (pc)|入力保持|—|番号のみ (pmem_sdp)|—|[8方向](../_carrier/tiles/74x573/)|初期化・取込み・保持、許可と出力解放の有無|
|74x574|SN74ABT574AN (reg8_574)|並列 I/O|—|HCT574 (hex_view2)|—|[8方向](../_carrier/tiles/74x574/)|初期化・取込み・保持、許可と出力解放の有無|
|74x582|—|演算比較案|—|—|[74F582](74F582/)（試験候補）|—|BCD 加減算と変換の下位桁。桁出力と一致は別記|
|74x670|表示案 D35|レジスタ・追加|—|HD74LS670N (nixie_scan)|[CD74HC670E](CD74HC670E/)（試験候補）|—|全番地の交互パターン・隣接保持・極性|
|74x688|—|—|SN74HC688N (check)|CD74HCT688E (pmem_sdp)<br>HCT 級 (loader)<br>番号のみ (pmem_sdp)|—|[X名称](../_carrier/tiles/74x688/)|一致、1 bit 差の全位置、禁止、実装後再試験|
|74x760|SN74ALS760N (rsel)|状態表示|—|—|[SN74ALS760N](SN74ALS760N/)|—|群ごとの許可・極性・解放と表示負荷|
|74x1017|—|演算比較案|—|—|—|—|採用・外形確定後に演算列と境界を確定|
|74x4002|—|—|—|CD74HC4002E (dual_monitor, power_entry3)|—|—|各ゲートの全入力、他ゲート保持|
|74x4017|—|—|—|番号のみ (side_check)|—|—|外部単発・分周・桁境界・リセット|
|74x4040|—|—|—|番号のみ (resume_hold)|—|—|外部単発・分周・桁境界・リセット|
|74x4060|—|—|—|SN74HC4060N (loader)|—|—|外部単発・分周・桁境界・リセット|
|74x4075|—|—|—|番号のみ (loader_mark16)|—|—|各ゲートの全入力、他ゲート保持|
