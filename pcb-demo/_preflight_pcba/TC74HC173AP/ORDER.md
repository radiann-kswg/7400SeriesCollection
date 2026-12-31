# TC74HC173AP　BENCH R2 の確認票

**発注・通電保留**　140 × 104 mm・単体・上面実装案。[共通手順](../README.md) と [発注チェックリスト](../../ORDER_CHECKLIST.md) を併用する。

- [ ] [原本](https://toshiba.semicon-storage.com/info/TC74HC173AF_datasheet_en_20140301.pdf?did=11706&prodName=TC74HC173AF) pp. 1,2,4,5 と刻印、ピン 1、列間、変換ソケットの可動域を照合。U1 の VCC は 16、GND は 8。
- [ ] 電源案を所有者が確認。電流制限、上限電圧、負荷、計器の降下と逆給電対策を記録。
- [ ] 同じ版の [基板](TC74HC173AP.kicad_pcb) と [回路図](TC74HC173AP.kicad_sch) を再検査。除外・未確認事項を審査。
- [ ] [製造 ZIP](TC74HC173AP-R2.zip) の外形、穴、銅箔とマスクを確認。[BOM](bom.csv)・[CPL](cpl.csv) と上面プレビューで部品番号、極性、回転、欠品を照合。
- [ ] [手実装](hand.csv) への分離を確認。J1, J11, J12, J17, J19, J2, J20, J21, J22, J23, J24, J25, JP1, U1。DUT と ZIF アダプタは実装対象外。
- [ ] [動作手順](../../_preflight/README.md) の外部治具・負荷を確認。Z は分圧点と解放時の応答を計測。論理入力にはつながない。
- [ ] 所有者が最終見積もりと発注可否を確認。受領後は無通電検査から始め、通電承認を別に記録。
