# CCP8 残り 2 番号と CCP16 向け単体試験基板

## 目的と対象

CPU 接続前に電気的応答を観察する。変更先は `pcb-demo/_preflight` の実型番別 KiCad・手実装 BOM、端子資料、試験手順、対応表と `scripts/*preflight*.py`。CPU・展示板は変更しない。発注・通電保留。

## 発振と復号

SN74S124N は 2 系統を共通電源で個別にバイパスし、FC・RNG は固定分圧。SN74141N は電源 5–12、5 V 抵抗負荷のみ。[個別手順](../pcb-demo/_preflight/CLOCK_DISPLAY.md) に判定と限界を記載。Claude Code の独立レビューは設計案に対するもので、原本照合は設計側で実施。発振の干渉対策として異なる 2 容量と片側試験を採用。141 は TTL 電圧で判定しない。電源降下と異常電圧は別審査。

## 再現と結果

- [検査コマンド](../pcb-demo/_preflight/README.md#再生成と検査)で KiCad 10.0.9 を probe。空の一時出力先で生成し `audit_preflight.py` と BOM 監査を行い、保存版を照合。kicad-engineering で各保存版の一時コピーを ERC、DRC と回路図同等性まで再検査。S124 の配線離隔と両板の C 表示を修正後、両板とも違反・警告・除外・未配線・不一致 0。
- `python scripts/test_preflight_vectors.py` 11 テスト成功。発振 6 行と復号 16 行を追加。`python scripts/preflight_coverage.py --write` と `--check` で CCP8 カードの 33 番号に専用板 10、展示板だけ 23 を確認。実型番の適合性や実測合格を表す数ではない。
- kicad-happy の回路図・基板（--full）・相互照合・熱・EMC 解析。S124 は 41 点、141 は 46 点、相互照合の指摘 0。GP-001 は順に 16、20 件。IO、DC、VS、EE の注意もあり、受動ソケットのため熱評価や内蔵回路の自動判定は不十分。電源位置・帰路・過渡・ESD を実物で確認する。KiCad の合格と分ける。
- ponytail-review で既存の電源・表示・試験形式を再利用。mattpocock の TDD で端子順と期待値を先に検査。emil-design-eng で型番、1 番、電源と測定点の順に上面図を確認。jlcpcb の手順で [製造条件](https://jlcpcb.com/capabilities/Capab) と手実装区分を確認（2026-12-31）。部品実装の発注データは作成しない。

## 残課題

電源・保護の審査、手配部品とソケットの機械照合、実寸確認、製造データと実機による波形・熱・動作確認。高圧は対象外。
