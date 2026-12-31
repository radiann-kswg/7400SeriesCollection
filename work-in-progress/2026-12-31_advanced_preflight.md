# 2026-12-31 高度 IC の単体動作確認基板

## 目的と変更

CPU への装着前に個体と接続の影響を分けて調べる。[試験計画](../pcb-demo/_preflight/PLAN.md) の A から実施。`pcb-demo/_preflight/` に手はんだの独立設計を置き、`scripts/generate_preflight.py` で回路図・配線済み基板・BOM を生成。既存の展示タイルと発注済みデータは変更しない。各端子の仕様は `pins.json`。メーカー原本は保存先から参照し、本文は含めない。

## 再現と結果

[再生成・検査とチェックシート](../pcb-demo/_preflight/README.md) のコマンドを使用。KiCad 10.0.9、kicad-engineering の probe 後にライブラリ付き一時コピーで各板を検査。出力はプロジェクト外に毎回新設。保存版は生成版とバイト比較し、再度検査した。数値は違反数（警告を含む）。個別の除外 0。

|基板|ERC|DRC|未配線|回路図との差|BOM と照合した点数|
|---|---:|---:|---:|---:|---:|
|SN74S181NC|0|0|0|0|91|
|SN74S182N|0|0|0|0|61|
|SN74284N|0|0|0|0|66|
|SN74285N|0|0|0|0|66|

- 共通設定で ERC の single_global_label、four_way_junction、simulation_model_issue、footprint_filter、DRC の missing_courtyard、track_not_centered_on_via、tuning_profile_track_geometries、footprint_filters_mismatch、footprint_type_mismatch は検査対象外。ビア・長さ調整なし。実装と部品の適合、シミュレーションは別途確認が必要。
- `scripts/audit_preflight.py` は U1 の番号、各 TP、入力の分離、OC の抵抗、LED と保護ダイオードの極性、電源、表示名、C1 の距離、BOM の各参照・値・フットプリントを保存基板から確認。別コピーの R39 を 470 Ω に変えた BOM は不一致として停止。
- mattpocock の tdd と writing-for-agents で操作手順を分離。`python scripts/test_preflight_vectors.py` 7 件成功。正論理 F の全選択を別式と比較。4 種の CLI で 17,408 行の空欄を拒否し、期待値を転記した模擬データのみ一致。欠落・余分・期待欄改変も拒否。実測なし。
- ponytail-review で既存の KiCad 読込・シンボル処理を再利用し、専用の差は生成元に集約。emil-design-eng で型番、ピン番号、電源極性、スイッチと LED の凡例を整理し、表面・回路図の描画を確認。jlcpcb でシルク・部品区分・手実装と基板寸法を確認。標準 LED の内周シルクだけを省略。kicad-happy の回路図、PCB、EMC、熱、相互照合を実行。
- 相互照合は指摘なし。自動指摘のうち KO-001 は取付穴の銅箔禁止領域、DC-002 は中心基準の判定で VCC と C1 のパッド間は 6 mm、LR-001 は LED ごとに直列抵抗を照合。VS-001 はビアなし。DS-001 は PDF を同梱せず、SS-001 は MPN 未確定。RS-001 は外部電源。TE-001 は U1 全端子に TP を設けたが内部の全節点は対象外。GP-001 の帰路迂回候補は順に 46、30、30、30。IO-001 の外部端子 ESD、動的波形は未解決。熱解析は対象部品 0、SPICE エンジンも利用できず、熱・過渡の合格には数えない。
- Claude が TI の端子、方向、ICC を独立照合。追加で生成元の回路定義、論理モデルと接続手順をレビュー。手動リンクの分離、同時給電、乗算器の上下・全 H 誤判定、電流計と電圧検査の分離を反映。配線の承認は受けていない。

## 残課題

- 電源は Muse と所有者の審査待ち。D1・F1・配線・電流計による電圧低下を実負荷で確認する。低損失な逆接保護と分流抵抗方式も比較する。現版は電源 LED の代わりに端子測定を必須とし、分流抵抗は常設しない。
- 実型番の外形、ZIF アダプタ、部品定格、熱、信号帰路、静電気対策、原寸・製造条件、実機での単体および連結試験は未確定。発注・実装・通電・CPU の性能保証はしていない。
- 508 は第 4 版と Claude の第 6 版の確認を要件に反映。回路化は対象外。
