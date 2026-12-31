# SN74ALS218　BENCH R2 の確認票

**発注・通電保留**　140 × 122 mm・単体・上面実装案。[共通手順](../README.md) と [発注チェックリスト](../../ORDER_CHECKLIST.md) を併用する。

- [ ] [原本](https://ftpmirror.your.org/pub/misc/bitsavers/components/ti/_dataBooks/1983_TI_ALS_AL_Logic_Circuits_Data_Book.pdf#page=174) pp. 2-152 to 2-155 (PDF 174-177) と刻印、ピン 1、列間、変換ソケットの可動域を照合。U1 の VCC は 20、GND は 10。
- [ ] 電源案を所有者が確認。電流制限、上限電圧、負荷、計器の降下と逆給電対策を記録。
- [ ] 同じ版の [基板](SN74ALS218.kicad_pcb) と [回路図](SN74ALS218.kicad_sch) を再検査。除外・未確認事項を審査。
- [ ] [製造 ZIP](SN74ALS218-R2.zip) の外形、穴、銅箔とマスクを確認。[BOM](bom.csv)・[CPL](cpl.csv) と上面プレビューで部品番号、極性、回転、欠品を照合。
- [ ] [手実装](hand.csv) への分離を確認。J1, J11, J12, J13, J14, J15, J17, J18, J19, J2, J22, J23, J24, J25, J26, J27, J28, J29, JP1, U1。DUT と ZIF アダプタは実装対象外。
- [ ] [動作手順](../../_preflight/CCP16.md) の外部治具・負荷を確認。ICC 未確定。S1・S2 と書込み禁止を確認し、電源評価まで保留。 EXT に短絡片を付けない。外部治具と DUT の駆動を排他制御する。
- [ ] 所有者が最終見積もりと発注可否を確認。受領後は無通電検査から始め、通電承認を別に記録。
