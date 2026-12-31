# SN74LS169BN　BENCH R2 の確認票

**発注・通電保留**　140 × 104 mm・単体・上面実装案。[共通手順](../README.md) と [発注チェックリスト](../../ORDER_CHECKLIST.md) を併用する。

- [ ] [原本](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1985_TI_The_TTL_Data_Book_Vol_2.pdf#page=702) pp. 3-651,652,654,657–659 (PDF 702,703,705,708–710) と刻印、ピン 1、列間、変換ソケットの可動域を照合。U1 の VCC は 16、GND は 8。
- [ ] 電源案を所有者が確認。電流制限、上限電圧、負荷、計器の降下と逆給電対策を記録。
- [ ] 同じ版の [基板](SN74LS169BN.kicad_pcb) と [回路図](SN74LS169BN.kicad_sch) を再検査。除外・未確認事項を審査。
- [ ] [製造 ZIP](SN74LS169BN-R2.zip) の外形、穴、銅箔とマスクを確認。[BOM](bom.csv)・[CPL](cpl.csv) と上面プレビューで部品番号、極性、回転、欠品を照合。
- [ ] [手実装](hand.csv) への分離を確認。J1, J11, J12, J13, J14, J15, J16, J17, J19, J2, J20, JP1, U1。DUT と ZIF アダプタは実装対象外。
- [ ] [動作手順](../../_preflight/CCP16.md) の外部治具・負荷を確認。
- [ ] 所有者が最終見積もりと発注可否を確認。受領後は無通電検査から始め、通電承認を別に記録。
