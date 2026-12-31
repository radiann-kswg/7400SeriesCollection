# 2026-12-31　単体試験 PCBA の電源変更範囲と SN74S124N

## 目的と判断

[前回](2026-12-31_bench_power.md) の 181・218 を除く 18 型番で R3 の必要性を CCP8 優先で検討した。[適用表](../pcb-demo/_preflight_power/APPLICATION.md) の条件で電圧不足が確定するものはない。R2 は全 20 型番保存。124 は出力有効時の電流が未確定で電圧余裕が最小のため、比較版を追加した。

- [TI SDLS201A 2004-04 pp.1,3](https://www.ti.com/lit/ds/symlink/sn74s124.pdf#page=3) の N 配置・単電源・Note 3 を照合。参照日 2026-12-31、資料 SHA-256 `b3bf698f7521fb23c7be3d11d62479f4046e66ab7f1b438256b957d2795257ce`。端子照合 95%。出力有効時の最大 ICC は未確認。
- Claude の独立検算でも R2 の 124 は温度感度例に計器負担を加えると 4.758 V で一致。284/285 は給電枝を共用しない。概算の抵抗差は R2 と R3 の F1、U2 の有無、共通経路と R93 の電流を分けて再計算した。電流制限は TI SLVS841G の式と抵抗公差から求めた。投入時の遮断、PTC 加熱、発振側への回り込みを確認票に追加。
- 124 の 15–8 番で J1 が 4.95 V のとき、常温モデルは R2 4.800 V、R3 4.855 V。温度感度例に 30 mV を追加すると R3 は 4.805 V。外部 CC と過電流タイマの協調や実動作は未確認。

## 変更と再現手順

1. `scripts/bench_r3_screen.py` で R2 の保存配線・実装抵抗から 18 型番 19 経路を screen.csv に保存し、4 型番 5 経路を refine.csv に再計算した。[実行例](../pcb-demo/_preflight_power/APPLICATION.md#再計算) を参照。
2. `scripts/generate_bench_power.py` で [124 の別版](../pcb-demo/_preflight_power/SN74S124N/ORDER.md) を生成。R91 は 82 kΩ、C1・C3 と TP15・16 を VIC に変更した。TP15 は面接続から配線に替えた。`audit_bench_power.py` は独立の端子表、`bench_voltage_drop.py` は主経路と 2 対の帰路を使う。dc.csv は既存 8 行を保持。measurement-template.csv に 7 条件 × 2 対を追記した。
3. [R3 の再生成・検査](../pcb-demo/_preflight_power/README.md#再生成と検査) に従う。KiCad 10.0.9 の kicad-engineering で probe 後、ライブラリを含む一時コピーに ERC と回路図照合付き DRC を実行。検査コピーの内容を保存版と突き合わせた。リポジトリ直下で次の試験も順次実行する。

```powershell
& "$k/python.exe" -X utf8 scripts/audit_bench_pcba.py
& "$k/python.exe" -X utf8 scripts/test_bench_pcba.py
python scripts/test_preflight_vectors.py
python scripts/preflight_coverage.py --check
```

## 検証結果

- R2 20 枚、R3 3 枚すべて ERC・DRC の報告違反、警告、未結線、回路図不一致 0 件。追加の一括検査で 5 件が 90 秒を超過。124 は先に成功した同一内容のコピー、181・218 は成功分と再試行分を照合した。再試行時に並列指定が残ったため、一時検査用スクリプトを 1 件ずつに修正。KiCad CLI と SciPy 疎行列解法は CPU 用。以降の試験は順次実行し BLAS 等を 1 スレッドに制限した。
- 個別除外の追加なし。[前回と同じ共通設定](2026-12-31_bench_power.md) で ERC 4 項目、DRC 5 項目は検査されない。ソケットの受動モデルは DUT 内部の論理や電源条件を検証しない。
- 23 組の保存板、実装区分、端子、座標、製造 ZIP を監査。124 R3 は上面 27 点、手実装 6 点、上面開口 69、Gerber 9 層とドリル 2 ファイル。R2 電流表 20 件一致。電源回帰 9 件、実装 3 件、ベクタ 15 件成功。対象表 82 番号、専用 20、既存のみ 47、未設計等 15 のまま。
- ponytail の観点で既存生成・面抵抗計算を共用。mattpocock の手順で給電対と測定枝の試験を先行し、R91 入れ違い、15 番・C3・TP15 のシャント迂回、経路差、追加負荷による余裕消失も確認した。emil-design-eng の観点で上面と回路図の出力から極性、版、測定点と 2 系統の表示を確認した。
- kicad-happy の analyze_schematic、analyze_pcb --full、cross_analysis、analyze_emc、analyze_gerbers を 124 R3 で実施。相互照合と Gerber はエラー・警告 0。補助診断は下表に記録した。

|補助診断|件数|確認内容|
|---|---:|---|
|KO-001|9|H1〜4・R93・TP92/93 は面を除く領域で部品を許可。TH1/2 は治具穴自身の内部禁止域と中心が重なる。別部品の侵入は DRC で検出なし|
|PP-001、PU-001、RS-001|1、1、2|受動の J1 と JP1、Q1 経由の給電を自動認識できない。U2 の IN と EN は VP 直結。給電順と極性は別に端子照合|
|DC-002|1|U1 の中心付近にデカップリングがないとの判定。16→C1、15→C3 は各給電パッドまで 4.7 mm。高周波の有効性は要確認|
|DS-002、SS-002|各 1|資料・調達情報の不足。手実装品の採用、実寸と実装プレビューは未確定|
|GP-001|12|CX 等の帰路被覆に切れ目。電源・接地の直流導通は確認したが波形と EMC は未評価|

## 残課題

jlcpcb の実装区分と Chrome 拡張で外形 3 種と部品 25 品種を再確認。金額と同一単価での版別比較は親の非公開作業記録に限定した。Gerber が必要な実装確定額、実装回転、送料、予備部品は未確認。218 の最大 ICC、124 の出力有効時と温度上昇、181 の計器負担、284/285 の対試験は保留。保護部品の採用、業者へのファイル送信、発注、通電、実機接続、push は行っていない。
