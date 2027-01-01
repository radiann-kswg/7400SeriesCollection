# 7400SeriesCollection　国際流通による再査定（2027-01-01 JST）

全744件。変更 32、初回 0、維持 52、保留 660。保留は旧値を残した。初回・維持・変更は公開表示からの暫定判定。旧値は直前の台帳に基づく。前案で XU とした16件は公開版の LU に戻した。

## 読み方

C・N・R・SR・SSR の順に供給や相場の制約が強くなる。生産停止中または再入荷未定なら N+・R+・SR+・UR。購入者が一部に限られるときは LU、世界的に入手できない廃盤は XU。空欄・機能不明・未確認は XU にしない。

型番表と既存資料を照合し、新しい流通根拠のある候補を調べた。検索収録版を含む。全世界の在庫調査、実発注、全型番の全販売先の再取得は行っていない。[国際配送の案内](https://www.digikey.com/en/help-support/delivery-information/international-shipping-rates)と[国際流通の範囲](https://eu.mouser.com/en/aboutus/)を広域販売の目安とした。個別地域への出荷保証は未確認。地域別の専門流通は確認した範囲での暫定判断で、別経路が分かれば再判定する。

2027-01-01 の初回照合。汎用番号でファミリをまたいで DIP の小口在庫を確認し、同一店の各国サイトや共有在庫を重複計上しない。3系統以上で現行なら C、2系統なら N、1系統なら R を目安とし、単発の出品だけなら SSR 側を検討。正規・保守・余剰・個人売買の調査が不足する場合、地域だけで LU としない。2回目は7日以上あける。初回の表示による判定は暫定。価格は同じファミリで原則ピン数差4以内の旧 C・N 品の単品中央値と比較し、3倍以上が軽度、10倍以上が強い制約。比較できない場合はその旨を記し、経路のみの判定を含む。

## 分布

今回の暫定判定だけを集計し、XU と保留を除く10段階を順に 0〜9 と置いた。平均と母標準偏差から階級境界を半整数、両端を開放した正規分布の期待件数を求めた。データが1区分だけの場合は分散がなく比較不能。件数の割り当てには使わない。

| 区分 | 旧 | 保存値 | 今回判定 | 参考件数 |
|---|---:|---:|---:|---:|
| C | 31 | 31 | 7 | 17.57 |
| N | 66 | 84 | 47 | 12.74 |
| N+ | 53 | 50 | 0 | 14.93 |
| R | 189 | 172 | 12 | 14.30 |
| R+ | 22 | 21 | 0 | 11.19 |
| SR | 95 | 99 | 10 | 7.16 |
| SR+ | 122 | 120 | 1 | 3.74 |
| SSR | 82 | 82 | 5 | 1.60 |
| UR | 68 | 67 | 0 | 0.56 |
| LU | 16 | 18 | 2 | 0.20 |
| XU | 0 | 0 | 0 | — |

## 型番別の結果

| 番号 | 旧 | 今回 | 保存値 | 判定 | 照合候補 | 根拠・保留理由 | 資料 |
|---|---|---|---|---|---|---|---|
| 74x00 | C | C | C | 維持 | SN7400N、SN74HC00N、SN74LS00N、SN74AS00N、SN74HCT00N | SN7400N・SN74HC00N。DIP の単品在庫を3系統で確認。現行表示。価格制約は通常帯。比較は SN7402N、SN7406N、SN74123N など計9品。安定性は次回再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7400N/555975) [2](https://eu.mouser.com/en/ProductDetail/Texas-Instruments/SN7400N) [3](https://www.newark.com/texas-instruments/sn74hc00n/quad-2-input-nand-74hc00-dip14/dp/33AH4842) |
| 74x01 | N+ | — | N+ | 保留 | SN74LS01N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x02 | C | C | C | 維持 | SN7402N、SN74HC02N、SN74LS02N | SN7402N・SN74HC02N。DIP の単品在庫を3系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7406N、SN74123N など計9品。安定性は次回再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7402N/1575110) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC02N) [3](https://www.newark.com/texas-instruments/sn74hc02n/ic-quad-2-input-nor-74hc02-dip14/dp/52AH4410) |
| 74x03 | N | N | N | 維持 | SN74LS03N、HD74LS03P | SN74LS03N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS04N など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS03N/377775) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS03N) |
| 74x04 | C | C | C | 維持 | SN74HC04N、SN74AS04N、SN74S04N、SN74LS04N、SN7404N | SN74HC04N・SN74AS04N・SN74LS04N。DIP の単品在庫を3系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。安定性は次回再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC04N/277212) [2](https://gr.mouser.com/en/ProductDetail/Texas-Instruments/SN74AS04N) [3](https://uk.farnell.com/texas-instruments/sn74ls04n/ic-hex-inverter-74lso4-14dip/dp/3120520) |
| 74x05 | N | N | N | 維持 | SN74HC05N | SN74HC05N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC05N/277214) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC05N) |
| 74x06 | N | N | N | 維持 | SN7406N、SN74LS06N | SN7406N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN74123N など計9品。 | [1](https://www.digikey.com/en/products/detail/SN7406N/296-1435-5-ND/277081) [2](https://www.newark.com/texas-instruments/sn7406n/ic-hex-inverter-buffer-5v-dip14/dp/33AH4969) |
| 74x07 | R | N | N | 変更 | SN7407N、TC74HC07AP | SN7407N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計10品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7407N/277082) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7407N) |
| 74x08 | C | C | C | 維持 | SN74S08N、SN74HC08N、SN74AS08N、SN74LS08N | SN74S08N・SN74HC08N。DIP の単品在庫を3系統で確認。現行表示。価格制約は通常帯。比較は SN74S04N、SN74S74N など計2品。安定性は次回再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74S08N/277371) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74S08N) [3](https://uk.farnell.com/texas-instruments/sn74hc08n/ic-quad-2-input-and-74hc08-dip14/dp/3120441) |
| 74x09 | N+ | — | N+ | 保留 | SN74S09N、SN74LS09N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74S09N/1594952) |
| 74x10 | C | — | C | 保留 | SN74HC10N、SN74LS10N、SN74S10N | SN74HC10N・SN74LS10N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC10N/376902) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS10N) |
| 74x11 | N | N | N | 維持 | SN74HC11N | SN74HC11N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC11N/376871) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC11N) |
| 74x12 | N+ | — | N+ | 保留 | SN74LS12N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x13 | N+ | — | N+ | 保留 | SN74LS13N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x14 | C | — | C | 保留 | SN7414N、SN74HC14N | SN7414N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計9品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7414N/13528868) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7414N) |
| 74x15 | N+ | — | N+ | 保留 | SN74ALS15AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x16 | N | N | N | 維持 | SN7416N | SN7416N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計9品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7416N/555974) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7416N) |
| 74x17 | N | N | N | 維持 | SN7417N | SN7417N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計9品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7417N/555979) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7417N) |
| 74x18 | N+ | — | N+ | 保留 | SN74LS18N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x19 | N | N | N | 維持 | SN74LS19AN、SN74LS19N | SN74LS19AN。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS19AN/1594776) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS19AN) |
| 74x20 | N | — | N | 保留 | SN74HC20N、SN74S20N、TC74HC20AP | SN74HC20N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC20N/476048) |
| 74x21 | C | — | C | 保留 | SN74LS21N、SN74HC21N | SN74LS21N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計27品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS21N/377788) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS21N) |
| 74x23 | SSR | — | SSR | 保留 | SN7423N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x25 | N+ | — | N+ | 保留 | SN7425N | SN7425N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計10品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7425N/1575183) |
| 74x26 | N | — | N | 保留 | SN74LS26N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS26N/1594795) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS26N) |
| 74x27 | N | — | N | 保留 | SN74HC27N | SN74HC27N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC27N/476055) |
| 74x30 | N | N | N | 維持 | SN74LS30N、SN74H30N | SN74LS30N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS30N/377726) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS30N) |
| 74x32 | C | C | C | 維持 | SN7432N、SN74LS32N、SN74HC32N | SN7432N。DIP の単品在庫を3系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計9品。安定性は次回再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7432N/1575185) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7432N) [3](https://www.newark.com/texas-instruments/sn7432n/ic-logic-74-or-gate/dp/29AH7689) |
| 74x34 | R+ | — | R+ | 保留 | SN74ALS34N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x36 | R+ | — | R+ | 保留 | SN74F36N | SN7436N を検索。型番の一致する DIP の在庫、配送条件を確認できず。 | 既存台帳 |
| 74x37 | N+ | — | N+ | 保留 | SN74S37N、SN74LS37N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74S37N/1594992) |
| 74x38 | N+ | N | N | 変更 | SN7438N、SN74LS38N | SN7438N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計10品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7438N/555977) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7438N) |
| 74x39 | N+ | — | N+ | 保留 | SN7439N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x40 | N+ | — | N+ | 保留 | SN74S40N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74S40N/12126802) |
| 74x42 | R | SR | SR | 変更 | SN74LS42N、TC74HC42AP | SN74LS42N。DIP の単品在庫を2系統で確認。現行表示。価格制約は軽度。比較は SN74LS00N、SN74LS02N、SN74LS03N など計32品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS42N/1594836) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS42N) |
| 74x44 | R | — | R | 保留 | SN7444AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x45 | R | R | R | 維持 | SN7445N | SN7445N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計10品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7445N/13510593) |
| 74x46 | R | — | R | 保留 | SN7446AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x47 | N | N | N | 維持 | SN7447AN、SN74LS47N | SN7447AN。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計9品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7447AN/1575197) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7447AN) |
| 74x48 | R | — | R | 保留 | SN7448N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x49 | R | — | R | 保留 | SN74LS49N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x50 | SR+ | — | SR+ | 保留 | SN7450N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x51 | SR+ | — | SR+ | 保留 | SN74S51N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x52 | SR+ | — | SR+ | 保留 | SN74H52N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x53 | SR+ | — | SR+ | 保留 | SN7453N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x54 | N+ | — | N+ | 保留 | SN74LS54N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x55 | SR+ | — | SR+ | 保留 | SN74LS55N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x56 | SSR | — | SSR | 保留 | SN74LS56P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x57 | SSR | — | SSR | 保留 | SN74LS57P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x58 | SR+ | — | SR+ | 保留 | 74HC58 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x59 | SR+ | — | SR+ | 保留 | 74x59 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x60 | SSR | — | SSR | 保留 | SN7460N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x61 | SR+ | — | SR+ | 保留 | SN74H61N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x62 | SR+ | — | SR+ | 保留 | SN74H62N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x63 | SR+ | — | SR+ | 保留 | SN74LS63N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x64 | SR+ | — | SR+ | 保留 | SN74S64N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x65 | SR+ | — | SR+ | 保留 | SN74S65N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x67 | SR+ | — | SR+ | 保留 | 74x67 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x68 | SR | — | SR | 保留 | SN74LS68N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x69 | SR | — | SR | 保留 | SN74LS69N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x70 | SR+ | — | SR+ | 保留 | SN7470N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x71 | SR+ | — | SR+ | 保留 | SN74H71N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x72 | SR+ | — | SR+ | 保留 | SN7472N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x73 | R | R | R | 維持 | CD74HC73E | CD74HC73E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計35品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC73E/1507453) |
| 74x74 | C | — | C | 保留 | SN74S74N、SN74HC74N、SN74LS74AN | SN74S74N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74S04N、SN74S08N など計2品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74S74N/277380) [2](https://canada.newark.com/texas-instruments/sn74s74n/ic-logic-74s-flip-flop/dp/52AH4430) |
| 74x75 | R | N | N | 変更 | CD74HC75E | CD74HC75E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC75E/376895) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC75E) |
| 74x76 | R | — | R | 保留 | SN74LS76AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x77 | R | — | R | 保留 | SN74L77T | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x78 | SR+ | — | SR+ | 保留 | SN74LS78AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x79 | R | — | R | 保留 | MC7479 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x80 | SR+ | — | SR+ | 保留 | SN7480N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x81 | SSR | — | SSR | 保留 | SN7481AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x82 | SSR | — | SSR | 保留 | SN7482N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x83 | N | — | N | 保留 | SN74LS83AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x84 | SSR | — | SSR | 保留 | SN7484AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x85 | N | — | N | 保留 | CD74HC85E、SN74S85N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/CD74HC85E/13429342) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC85E) |
| 74x86 | C | — | C | 保留 | SN74LS86AN、SN74HC86N | SN74LS86AN。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計27品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS86AN/277315) [2](https://www.newark.com/texas-instruments/sn74ls86an/logic-quad-2-in-ex-or-gate-14dip/dp/37AJ1172) |
| 74x87 | SR+ | — | SR+ | 保留 | SN74H87N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x88 | SSR | — | SSR | 保留 | DM7488N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x89 | SSR | — | SSR | 保留 | SN7489N | 74LS89 の検索表示に在庫ゼロと在庫の語が併存。型番指定の小口在庫を確認できず。 | 既存台帳 |
| 74x90 | N | N | N | 維持 | SN74LS90N | SN74LS90N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS90N/1594895) [2](https://nz.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS90N) |
| 74x91 | R+ | — | R+ | 保留 | SN74LS91N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x92 | R | SR | SR | 変更 | SN74LS92N | SN74LS92N。DIP の単品在庫を1系統で確認。現行表示。価格制約は軽度。比較は SN74LS00N、SN74LS02N、SN74LS03N など計28品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS92N/1594897) |
| 74x93 | SSR | SR | SR | 変更 | SN74LS93N、74L93 | SN74LS93N。DIP の単品在庫を2系統で確認。現行表示。価格制約は軽度。比較は SN74LS00N、SN74LS02N、SN74LS03N など計28品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS93N/377783) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS93N) |
| 74x94 | R+ | — | R+ | 保留 | SN7494N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x95 | R+ | — | R+ | 保留 | SN74LS95BN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x96 | R+ | — | R+ | 保留 | SN74LS96N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x97 | SR | SR | SR | 維持 | SN7497N | SN7497N。DIP の単品在庫を2系統で確認。現行表示。価格制約は軽度。比較は SN7400N、SN7402N、SN7406N など計10品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN7497N/1575199) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN7497N) |
| 74x98 | SR+ | — | SR+ | 保留 | SN74L98N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x99 | R | — | R | 保留 | SN74L99N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x100 | R | — | R | 保留 | SN74100N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x101 | SR+ | — | SR+ | 保留 | SN74H101N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x102 | SR+ | — | SR+ | 保留 | SN74H102N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x103 | R | — | R | 保留 | SN74H103N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x104 | SR+ | — | SR+ | 保留 | SN74104N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x105 | SR+ | — | SR+ | 保留 | SN74105N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x106 | SR+ | — | SR+ | 保留 | SN74H106N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x107 | R | R | R | 維持 | CD74HC107E、SN74107N | CD74HC107E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計35品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC107E/1692192) |
| 74x108 | SR+ | — | SR+ | 保留 | SN74H108N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x109 | R | N | N | 変更 | SN74HC109N、SN74F109N | SN74HC109N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC109N/376904) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC109N) |
| 74x110 | N+ | — | N+ | 保留 | SN74110N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x111 | SR+ | — | SR+ | 保留 | SN74111N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x112 | R | N | N | 変更 | SN74HC112N | SN74HC112N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC112N/306922) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC112N) |
| 74x113 | SR+ | — | SR+ | 保留 | SN74S113N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x114 | SR+ | — | SR+ | 保留 | SN74LS114AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x115 | SR+ | — | SR+ | 保留 | 74x115 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x116 | SR+ | — | SR+ | 保留 | SN74116N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x117 | SR+ | — | SR+ | 保留 | MC74H117 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x118 | SR+ | — | SR+ | 保留 | 74x118 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x119 | SR+ | — | SR+ | 保留 | 74119 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x123 | N | N | N | 維持 | SN74123N、SN74LS123N、TC74HC123AP | SN74123N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計9品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74123N/1575146) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74123N) |
| 74x124 | SSR | — | SSR | 保留 | SN74S124N | SN74LS124N の少数出品あり。軍用規格品を分離。対象品の国際配送と生産終了の確認待ち。 | [1](https://www.ebay.com/itm/168765999718) |
| 74x125 | C | — | C | 保留 | SN74LS125AN、SN74F125N、SN74HC125N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS125AN/277284) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS125AN) [3](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC125N/277218) |
| 74x126 | C | — | C | 保留 | SN74LS126AN、SN74HC126N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74HC126N/13520713) |
| 74x128 | SR+ | N | N | 変更 | SN74128N | SN74128N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計10品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74128N/1575149) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74128N) |
| 74x130 | SR+ | — | SR+ | 保留 | SN74130N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x131 | SR+ | — | SR+ | 保留 | SN74ALS131N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x132 | C | — | C | 保留 | SN74HC132N、SN74LS132N | SN74HC132N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC132N/277219) |
| 74x133 | SR+ | — | SR+ | 保留 | SN74ALS133N | SN74ALS133N。DIP の単品在庫を1系統で確認。現行表示。価格制約は未比較。旧判定の価格・停止条件を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74ALS133N/374120) |
| 74x134 | SR+ | — | SR+ | 保留 | SN74S134N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x135 | SR+ | — | SR+ | 保留 | SN74S135N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x136 | N | — | N | 保留 | SN74LS136N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS136N/377764) |
| 74x137 | N+ | N | N | 変更 | CD74HC137E、CD74HCT137E | CD74HC137E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC137E/376798) [2](https://lv.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC137E) |
| 74x138 | C | — | C | 保留 | CD74HC138E、SN74HC138N、SN74LS138N | CD74HC138E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC157E、CD74HC166E、CD74HC283E など計42品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC138E/13508408) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC138E) |
| 74x139 | C | — | C | 保留 | SN74S139AN、SN74HC139N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC139N/13456666) |
| 74x141 | SR+ | — | SR+ | 保留 | SN74141N | SN74141N DIP16 の2個組がある。出荷対象国、他社製品の継続と補充予定は未確認。 | [1](https://www.ebay.com/itm/137996365159) |
| 74x143 | R | — | R | 保留 | SN74143N | SN74143N の単品出品があり最低注文だけで LU と決められない。国外発送を追加確認。 | [1](https://www.ebay.com/itm/257899271242) [2](https://www.donberg.co.uk/catalogue/semiconductors/semiconductors_sn-sth/sn_74143n.html) [3](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74143N/12130792) |
| 74x144 | R | — | R | 保留 | SN74144N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x145 | N | N | N | 維持 | SN74145N、SN74LS145N | SN74145N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN7400N、SN7402N、SN7406N など計9品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74145N/13510514) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74145N) |
| 74x146 | R+ | — | R+ | 保留 | 74x146 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x147 | R | R | R | 維持 | CD74HC147E | CD74HC147E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC147E/555836) |
| 74x148 | N | N | N | 維持 | SN74LS148N、SN74HC148N | SN74LS148N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計31品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS148N/377765) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS148N) |
| 74x151 | N | N | N | 維持 | SN74LS151N、SN74HC151N | SN74LS151N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計31品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS151N/277290) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS151N) |
| 74x153 | N | — | N | 保留 | SN74LS153N、HD74LS153P | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS153N/377768) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS153N) |
| 74x154 | R+ | — | R+ | 保留 | CD74HC154EN | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC154EN/376806) |
| 74x155 | R+ | R | R | 変更 | SN74LS155AN | SN74LS155AN。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計32品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS155AN/1594755) |
| 74x156 | N | N | N | 維持 | SN74LS156N、SN74ALS156N | SN74LS156N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計31品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS156N/377769) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS156N) |
| 74x157 | C | — | C | 保留 | CD74HC157E、SN74HC157N | CD74HC157E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC166E、CD74HC283E など計42品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC157E/1506689) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC157E) |
| 74x158 | N+ | — | N+ | 保留 | SN74HC158N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74HC158N/13525214) |
| 74x159 | SR+ | — | SR+ | 保留 | SN74159N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74159N/1575165) |
| 74x160 | N | — | N | 保留 | SN74LS160AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x161 | N | N | N | 維持 | SN74HC161N、SN74LS161AN、SN74F161AN | SN74HC161N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC161N/376952) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC161N) |
| 74x162 | N | — | N | 保留 | SN74LS162AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x163 | C | — | C | 保留 | SN74LS163AN、SN74S163N、SN74HC163N | SN74LS163AN。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計31品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS163AN/377784) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS163AN) |
| 74x164 | C | C | C | 維持 | SN74LS164N、SN74HC164N | SN74LS164N。DIP の単品在庫を3系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計27品。安定性は次回再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS164N/13511503) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS164N) [3](https://www.newark.com/texas-instruments/sn74ls164n/ic-74ls-74ls164-dip14-7v/dp/54AH1484) |
| 74x165 | C | — | C | 保留 | SN74LS165AN、SN74HC165N | SN74LS165AN。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計31品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS165AN/13511699) |
| 74x166 | N | — | N | 保留 | CD74HC166E、SN74LS166AN | CD74HC166E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC283E など計42品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC166E/1506725) |
| 74x167 | SSR | — | SSR | 保留 | SN74167N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x168 | N | — | N | 保留 | SN74S168N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x169 | N | — | N | 保留 | SN74LS169BN | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74LS169BN/13530182) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS169BN) |
| 74x170 | SR+ | — | SR+ | 保留 | SN74LS170N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x171 | R | — | R | 保留 | SN74LS171N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x172 | UR | — | UR | 保留 | SN74172N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x173 | N+ | N | N | 変更 | CD74HC173E、SN74LS173AN | CD74HC173E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC173E/1506733) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC173E) |
| 74x174 | N | — | N | 保留 | SN74HC174N、SN74AS174N、SN74ALS174N | SN74HC174N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC174N/13526540) |
| 74x175 | N | — | N | 保留 | SN74HC175N、SN74S175N、TC74HC175AP | SN74HC175N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC175N/376945) |
| 74x176 | R | — | R | 保留 | SN74176N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x177 | R | — | R | 保留 | SN74177N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x178 | R | — | R | 保留 | SN74178N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74178N/12132328) |
| 74x179 | R | — | R | 保留 | SN74179N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x180 | SR+ | — | SR+ | 保留 | SN74180N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74180N/12131618) |
| 74x181 | SSR | SR+ | SR+ | 変更 | SN74S181N、SN74LS181N | SN74LS181N は正規流通で終了表示。専門単品在庫と国際発送の出品あり。同じ店の LS 系標準品との比較は軽度。別メーカーの継続は要再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS181N/1594771) [2](https://www.jameco.com/z/SN74LS181N-Texas-Instruments-IC-74LS181-4-Bit-Arithmetic-Logic-Unit_46973.html) [3](https://www.ebay.com/itm/880242064588) |
| 74x182 | SSR | — | SSR | 保留 | SN74S182N | SN74S182N の DIP 単品出品あり。国外向け条件と他社品・保守品の供給を要照合。 | [1](https://www.ebay.com/itm/153097072706) |
| 74x183 | SSR | — | SSR | 保留 | SN74LS183N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x184 | SSR | — | SSR | 保留 | SN74184N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x185 | SSR | — | SSR | 保留 | SN74185AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x186 | SSR | — | SSR | 保留 | SN74186N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x187 | SSR | — | SSR | 保留 | SN74187N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x188 | SSR | — | SSR | 保留 | DM74S188N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x189 | SSR | SSR | SSR | 維持 | SN74LS189AN | SN74LS189AN DIP16 の5個組と10個組に国際配送表示。単発の出品に限られ、補充・生産は不明。停止側への変更を保留。 | [1](https://www.ebay.com/itm/168915988926) [2](https://www.ebay.com/itm/801091235297) |
| 74x190 | R | N | N | 変更 | CD74HC190E | CD74HC190E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC190E/1506763) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC190E) |
| 74x191 | N | — | N | 保留 | CD74HC191E、SN74HC191N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x192 | R | N | N | 変更 | CD74HC192E | CD74HC192E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC192E/1506781) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC192E) |
| 74x193 | R | R | R | 維持 | CD74HC193E、SN74HC193N | CD74HC193E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC193E/13454852) |
| 74x194 | R | — | R | 保留 | CD74HC194E | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC194E/376808) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC194E) |
| 74x195 | R | N | N | 変更 | CD74HC195E、SN74195N | CD74HC195E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC195E/13447830) [2](https://nz.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC195E) |
| 74x196 | R | — | R | 保留 | SN74LS196N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x197 | R | — | R | 保留 | SN74LS197N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x198 | R | — | R | 保留 | SN74198N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x199 | R | — | R | 保留 | SN74199N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x200 | SR+ | — | SR+ | 保留 | MM74C200 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x201 | SR+ | — | SR+ | 保留 | SN74S201N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x202 | SR+ | — | SR+ | 保留 | SN74LS202 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x206 | SR+ | — | SR+ | 保留 | DM74S206 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x207 | SR+ | — | SR+ | 保留 | SN74LS207 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x208 | UR | — | UR | 保留 | SN74LS208 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x209 | SR+ | — | SR+ | 保留 | SN74S209N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x210 | R | — | R | 保留 | SN74LS210N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x211 | UR | — | UR | 保留 | 74F211 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x212 | UR | — | UR | 保留 | 74F212 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x213 | UR | — | UR | 保留 | 74F213 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x214 | SR+ | — | SR+ | 保留 | SN74LS214 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x215 | UR | — | UR | 保留 | SN74LS215 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x216 | UR | — | UR | 保留 | SN74LS216 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x217 | UR | — | UR | 保留 | SN74ALS217 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x218 | UR | — | UR | 保留 | SN74ALS218 | SN74ALS218 の注文記号と販売品が一致する広域在庫の裏付けなし。 | 既存台帳 |
| 74x219 | SR+ | — | SR+ | 保留 | SN74LS219AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x221 | R | N | N | 変更 | CD74HC221E | CD74HC221E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC221E/376855) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC221E) |
| 74x222 | UR | — | UR | 保留 | SN74LS222N | 卸一覧の当該品は在庫なし。隣接行の在庫は除外。廃盤の裏付け不足。 | [1](https://tokiwa-west.co.jp/stock/) |
| 74x224 | UR | — | UR | 保留 | SN74LS224N | 他社 74LS224 DIP-16 に出荷表示があり、卸だけとはいえない。地域・現廃を要確認。 | [1](https://tokiwa-west.co.jp/stock/) [2](https://www.littlediode.com/components/74LS224.html) |
| 74x225 | SSR | — | SSR | 保留 | SN74S225N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74S225N/1594977) |
| 74x226 | SR+ | — | SR+ | 保留 | SN74S226N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x227 | UR | — | UR | 保留 | SN74LS227N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x228 | UR | — | UR | 保留 | SN74LS228N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x229 | SSR | — | SSR | 保留 | SN74ALS229AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x230 | R | — | R | 保留 | SN74ALS230N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x231 | R | — | R | 保留 | SN74ALS231N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x232 | SSR | — | SSR | 保留 | SN74ALS232BN、SN74ALS232AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x233 | SSR | — | SSR | 保留 | SN74ALS233AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x234 | SSR | — | SSR | 保留 | SN74ALS234 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x235 | SSR | — | SSR | 保留 | SN74ALS235 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x236 | SSR | — | SSR | 保留 | SN74ALS236 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x237 | R | — | R | 保留 | CD74HC237E | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/CD74HC237E/11538357) [2](https://eu.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC237E) |
| 74x238 | R | N | N | 変更 | CD74HC238E | CD74HC238E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC238E/1506865) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC238E) |
| 74x239 | R | — | R | 保留 | SN74HC239 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x240 | N | N | N | 維持 | SN74HC240N、SN74LS240N、SN74S240N、SN74ALS240AN | SN74HC240N・SN74LS240N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計26品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC240N/277226) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS240N) |
| 74x241 | N | N | N | 維持 | SN74HC241N、SN74LS241N | SN74HC241N・SN74LS241N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計26品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC241N/13464176) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS241N) |
| 74x242 | SR | — | SR | 保留 | HD74HC242P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x243 | R | SR | SR | 変更 | SN74LS243N、SN74ALS243AN | SN74LS243N。DIP の単品在庫を1系統で確認。現行表示。価格制約は軽度。比較は SN74LS00N、SN74LS02N、SN74LS03N など計28品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS243N/377786) |
| 74x244 | C | — | C | 保留 | SN74HC244N、SN74LS244N、SN74S244N | SN74HC244N・SN74LS244N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計26品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC244N/277228) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS244N) |
| 74x245 | C | C | C | 維持 | SN74LS245N、SN74HC245N、SN74ALS245AN | SN74LS245N・SN74ALS245AN。DIP の単品在庫を3系統で確認。現行表示。価格制約は通常帯。比較は SN74LS123N、SN74LS138N、SN74LS148N など計16品。安定性は次回再確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS245N/277301) [2](https://www.newark.com/texas-instruments/sn74ls245n/ic-74ls-74ls245-dip20-5-25v/dp/51AK9418) [3](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74ALS245AN) |
| 74x246 | N+ | — | N+ | 保留 | SN74246N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x247 | N | N | N | 維持 | SN74LS247N | SN74LS247N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計31品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS247N/377758) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS247N) |
| 74x249 | SR+ | — | SR+ | 保留 | SN74LS249N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x250 | UR | — | UR | 保留 | SN74AS250NT、SN74AS250ANT | SN74AS250NT の卸経路に加え A 付き DIP24 の少数出品がある。正規品ページは在庫未確認。国際小口判断まで LU を保留。 | [1](https://www.ebay.ie/itm/168766524936) [2](https://www.digikey.com/en/products/detail/texas-instruments/SN74AS250ANT/378238) [3](https://tokiwa-west.co.jp/stock/) [4](https://tokiwa-west.co.jp/service/) |
| 74x251 | N+ | — | N+ | 保留 | CD74HC251E、SN74HC251N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x253 | N+ | — | N+ | 保留 | CD74HC253E | CD74HC253E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC253E/1506912) |
| 74x255 | UR | — | UR | 保留 | 74LS255 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x256 | UR | — | UR | 保留 | M74LS256P | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x257 | N+ | — | N+ | 保留 | CD74HC257E、SN74HC257N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x258 | N+ | — | N+ | 保留 | CD74HCT258E、SN74LS258BN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x259 | N | N | N | 維持 | SN74HC259N | SN74HC259N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC259N/376765) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC259N) |
| 74x260 | SR+ | N | N | 変更 | SN74S260N、SN74F260N | SN74S260N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74S04N、SN74S08N、SN74S74N など計3品。専門店分は在庫限りの表示。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74S260N/1594983) [2](https://www.jameco.com/z/SN74S260N-Texas-Instruments-IC-74S260-Dual-5-Input-Positive-NOR-Gate_64725.html) |
| 74x261 | UR | — | UR | 保留 | SN74LS261N | 国内卸に残少表示、別地域にも単品候補あり。出荷条件と機能の一致を要確認。 | [1](https://tokiwa-west.co.jp/stock/) [2](https://www.electronicplus.com/) |
| 74x262 | UR | — | UR | 保留 | SN74S262N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x264 | UR | — | UR | 保留 | SN74AS264N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x265 | SSR | — | SSR | 保留 | SN74265N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x266 | R | R | R | 維持 | SN74LS266N | SN74LS266N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計28品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS266N/377759) |
| 74x268 | SR+ | — | SR+ | 保留 | SN74S268N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x269 | UR | — | UR | 保留 | N74F269N | N74F269N 終息。南アフリカで外部在庫表示、国外受付と他社供給を要確認。 | [1](https://www.nexperia.com/product/N74F269N) [2](https://www.geewiz.co.za/electrical-accessories/596774-bi-directional-binary-counter-dip24-n74f269n.html) |
| 74x273 | N | N | N | 維持 | SN74HC273N | SN74HC273N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計26品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC273N/277233) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC273N) |
| 74x274 | SR+ | — | SR+ | 保留 | SN74S274N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x279 | R | R | R | 維持 | SN74LS279AN | SN74LS279AN。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計32品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS279AN/377719) |
| 74x280 | SSR | N | N | 変更 | SN74LS280N、SN74S280N | SN74LS280N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計28品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS280N/377720) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS280N) |
| 74x281 | UR | — | UR | 保留 | SN74S281N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x282 | UR | — | UR | 保留 | SN74AS282N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x283 | N | — | N | 保留 | CD74HC283E | CD74HC283E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC283E/555829) |
| 74x284 | UR | — | UR | 保留 | SN74284N | SN74284N を再検索。資料への掲載と実在庫の区別がつかず、国外単品条件は未確認。 | 既存台帳 |
| 74x285 | UR | — | UR | 保留 | SN74285N | 単品と国外販売の表示あり。補充・現廃を要確認。 | [1](https://www.marcospecialties.com/pinball-parts/SN74285N) [2](https://www.marcospecialties.com/info/international-ordering) |
| 74x286 | UR | — | UR | 保留 | SN74AS286N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x289 | SR+ | — | SR+ | 保留 | SN74LS289AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x290 | N+ | — | N+ | 保留 | SN74LS290N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x292 | SR+ | SSR | SSR | 変更 | SN74LS292N | SN74LS292N。DIP の単品在庫を2系統で確認。現行表示。価格制約は強い。比較は SN74LS00N、SN74LS02N、SN74LS03N など計32品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS292N/377716) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS292N) |
| 74x293 | R | SR | SR | 変更 | SN74LS293N | SN74LS293N。DIP の単品在庫を1系統で確認。現行表示。価格制約は軽度。比較は SN74LS00N、SN74LS02N、SN74LS03N など計28品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS293N/1594804) |
| 74x294 | SR | SSR | SSR | 変更 | SN74LS294N | SN74LS294N。DIP の単品在庫を1系統で確認。現行表示。価格制約は強い。比較は SN74LS00N、SN74LS02N、SN74LS03N など計32品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS294N/377722) |
| 74x295 | SSR | — | SSR | 保留 | SN74LS295BN | SN74LS295BN の単品出品があり保守枠だけとは決められない。発送範囲を確認する。 | [1](https://www.ebay.com/itm/920283001535) [2](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74LS295BN/12130898) [3](https://knowledge.rocelec.com/knowledge/do-you-sell-to-individuals-or-consumers) |
| 74x297 | SR+ | — | SR+ | 保留 | CD74HC297E、SN74LS297N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x298 | R | — | R | 保留 | SN74AS298AN、SN74LS298N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74AS298AN/13471517) |
| 74x299 | N+ | — | N+ | 保留 | CD74HC299E、SN74LS299N | CD74HC299E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計27品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC299E/376835) |
| 74x300 | SSR | — | SSR | 保留 | SN74LS300AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x301 | SSR | — | SSR | 保留 | SN74S301N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x302 | SSR | — | SSR | 保留 | SN74LS302N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x303 | SR | — | SR | 保留 | SN74AS303 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x304 | SR | — | SR | 保留 | SN74AS304 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x305 | SR | — | SR | 保留 | SN74AS305 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x306 | UR | — | UR | 保留 | SN74GTLPH306 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x309 | SSR | — | SSR | 保留 | SN74S309N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x310 | R | — | R | 保留 | SN74LS310N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x311 | SSR | — | SSR | 保留 | 74F311 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x312 | SSR | — | SSR | 保留 | 74F312 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x313 | SSR | — | SSR | 保留 | 74F313 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x314 | SSR | — | SSR | 保留 | SN74LS314N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x315 | SSR | — | SSR | 保留 | SN74LS315N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x316 | SSR | — | SSR | 保留 | SN74LS316 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x317 | SSR | — | SSR | 保留 | SN74ALS317 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x318 | SSR | — | SSR | 保留 | SN74ALS318 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x319 | SSR | — | SSR | 保留 | SN74LS319AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x320 | SR | — | SR | 保留 | SN74LS320N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x321 | SR | — | SR | 保留 | SN74LS321N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x322 | R | — | R | 保留 | SN74LS322AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x323 | R | — | R | 保留 | SN74LS323N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x324 | SR | — | SR | 保留 | SN74LS324 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x325 | SR | — | SR | 保留 | SN74LS325 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x326 | SR | — | SR | 保留 | SN74LS326 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x327 | SR | — | SR | 保留 | SN74LS327 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x330 | UR | — | UR | 保留 | SN74S330N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x331 | UR | — | UR | 保留 | SN74S331N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x333 | UR | — | UR | 保留 | FP74LS333NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x334 | UR | — | UR | 保留 | SN74LS334 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x335 | UR | — | UR | 保留 | FP74LS335NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x336 | UR | — | UR | 保留 | SN74LS336 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x337 | R | — | R | 保留 | SN74ABT337 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x340 | R | — | R | 保留 | SN74S340N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x341 | R | — | R | 保留 | SN74S341N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x344 | R | — | R | 保留 | SN74S344N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x347 | R | — | R | 保留 | SN74LS347N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x348 | R | — | R | 保留 | SN74LS348N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x350 | SR | — | SR | 保留 | SN74S350N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x351 | R | — | R | 保留 | SN74351N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x352 | R | — | R | 保留 | SN74ALS352N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x353 | R | — | R | 保留 | SN74ALS353N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x354 | R | — | R | 保留 | CD74HC354E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x355 | SR | — | SR | 保留 | SN74LS355N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x356 | SR | — | SR | 保留 | CD74HCT356E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x357 | SR | — | SR | 保留 | SN74LS357N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x361 | LU | — | LU | 保留 | SN74LS361 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x362 | UR | — | UR | 保留 | SN74LS362 | 74LS362 DIP20 の出品候補は製造元と出荷範囲を要確認。 | [1](https://www.ebay.de/itm/178459808723) |
| 74x363 | R | — | R | 保留 | SN74LS363 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x364 | R | — | R | 保留 | SN74LS364 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x365 | N | — | N | 保留 | CD74HC365E、SN74HC365N | CD74HC365E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC365E/1506979) |
| 74x366 | R | N | N | 変更 | CD74HC366E | CD74HC366E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC366E/1506987) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC366E) |
| 74x367 | R | — | R | 保留 | SN74HC367N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x368 | N | N | N | 維持 | SN74HC368N | SN74HC368N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC368N/376786) [2](https://au.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC368N) |
| 74x370 | SSR | — | SSR | 保留 | DM74S370N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x371 | SSR | — | SSR | 保留 | DM74S371N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x373 | C | — | C | 保留 | SN74S373N、SN74HC373N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74S373N/1594989) [2](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC373N/277237) |
| 74x374 | N | — | N | 保留 | CD74HC374E、SN74HC374N、SN74ALS374AN | CD74HC374E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計26品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC374E/475932) |
| 74x375 | R | N | N | 変更 | SN74LS375N | SN74LS375N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計32品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS375N/1594823) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS375N) |
| 74x376 | R | — | R | 保留 | SN74376N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x377 | R | R | R | 維持 | SN74HC377N | SN74HC377N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC377N/376759) |
| 74x378 | R | — | R | 保留 | SN74LS378N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x379 | R | — | R | 保留 | SN74LS379N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x380 | SSR | — | SSR | 保留 | SN74LS380NS | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x381 | SSR | — | SSR | 保留 | SN74LS381AN | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS381AN/12130082) |
| 74x382 | SSR | — | SSR | 保留 | SN74LS382AN | LS の保守枠とは別に 74F382 DIP の一般小口候補あり。現廃や出荷を要確認。 | [1](https://www.littlediode.com/components/74F382.html) [2](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74LS382AN/12130004) |
| 74x383 | R | — | R | 保留 | SN74S383 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x384 | UR | — | UR | 保留 | SN74LS384N | 保守枠は条件付き。台湾の店頭在庫と海外発送の案内があり、国外小口受付と現廃を要確認。 | [1](https://www.100y.com.tw/product/880) [2](https://www.100y.com.tw/en/shipping) [3](https://www.rocelec.com/part/01t4w00000PQJ0AAAX-SN74LS384N) |
| 74x385 | UR | — | UR | 保留 | SN74LS385N | 同一 DIP の即納表示あり。対象地域・補充・生産の継続が不明。 | [1](https://www.littlediode.com/components/SN74LS385N.html) |
| 74x386 | R | — | R | 保留 | SN74LS386N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x387 | SSR | — | SSR | 保留 | DM74S387N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x388 | SR | — | SR | 保留 | 74S388 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x390 | R | — | R | 保留 | CD74HC390E | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC390E/13514629) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC390E) |
| 74x393 | N | N | N | 維持 | SN74LS393N、SN74HC393N | SN74LS393N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74LS00N、SN74LS02N、SN74LS03N など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS393N/277311) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS393N) |
| 74x395 | SR+ | — | SR+ | 保留 | SN74LS395AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x396 | R | — | R | 保留 | SN74LS396N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x398 | R | — | R | 保留 | SN74LS398N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x399 | R | — | R | 保留 | SN74LS399N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x401 | SR+ | — | SR+ | 保留 | 74F401 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x402 | SR+ | — | SR+ | 保留 | 74F402 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x403 | SR+ | — | SR+ | 保留 | 74F403A | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x405 | R | — | R | 保留 | 74S405N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x407 | R | — | R | 保留 | 74F407 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x409 | UR | — | UR | 保留 | SN74S409 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x410 | SR+ | — | SR+ | 保留 | 74F410 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x411 | LU | — | LU | 保留 | 74F411 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x412 | R | — | R | 保留 | SN74S412N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x413 | SR+ | — | SR+ | 保留 | 74F413 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x414 | UR | — | UR | 保留 | 74S414N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x416 | UR | — | UR | 保留 | 74S416N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x417 | SR+ | — | SR+ | 保留 | 74417 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x420 | LU | — | LU | 保留 | 74F420 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x422 | N | — | N | 保留 | SN74LS422N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x423 | N | — | N | 保留 | SN74LS423N、TC74HC423AP | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x425 | N+ | — | N+ | 保留 | SN74425N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x426 | N+ | — | N+ | 保留 | SN74426N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x428 | UR | — | UR | 保留 | SN74S428N | 卸一覧では欠品。廃盤と再入荷未定は未確認。 | [1](https://tokiwa-west.co.jp/stock/) |
| 74x429 | UR | — | UR | 保留 | N74LS429N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x430 | LU | — | LU | 保留 | 74F430 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x432 | R | — | R | 保留 | 74F432 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x433 | SR+ | — | SR+ | 保留 | 74F433 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x436 | R | — | R | 保留 | SN74S436N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x437 | R | — | R | 保留 | SN74S437N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x438 | UR | — | UR | 保留 | SN74S438N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x440 | SR+ | — | SR+ | 保留 | SN74LS440N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x441 | SR+ | — | SR+ | 保留 | SN74LS441N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x442 | R | — | R | 保留 | SN74LS442N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x443 | R | — | R | 保留 | SN74LS443N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x444 | SR | — | SR | 保留 | SN74LS444N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x445 | R | — | R | 保留 | SN74LS445N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x446 | R | — | R | 保留 | SN74LS446N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x447 | R | — | R | 保留 | SN74LS447N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x448 | SR | — | SR | 保留 | SN74LS448N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x449 | R | — | R | 保留 | SN74LS449N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x461 | R | — | R | 保留 | SN74LS461NS | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x462 | UR | — | UR | 保留 | SN74LS462N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x463 | LU | — | LU | 保留 | SN74LS463N | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x465 | N | — | N | 保留 | SN74ALS465AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x466 | N | — | N | 保留 | SN74ALS466AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x467 | N | — | N | 保留 | SN74ALS467AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x468 | N | — | N | 保留 | SN74ALS468AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x469 | R | — | R | 保留 | SN74LS469 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x470 | SR+ | — | SR+ | 保留 | DM74S470N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x471 | SR+ | — | SR+ | 保留 | DM74S471N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x472 | SR+ | — | SR+ | 保留 | DM74S472N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x473 | SR+ | — | SR+ | 保留 | DM74S473N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x474 | SR+ | — | SR+ | 保留 | DM74S474N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x475 | SR+ | — | SR+ | 保留 | DM74S475N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x476 | SR+ | — | SR+ | 保留 | SN74S476 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x477 | SR+ | — | SR+ | 保留 | SN74S477 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x478 | SR+ | — | SR+ | 保留 | SN74S478 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x479 | SR+ | — | SR+ | 保留 | SN74S479 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x480 | LU | — | LU | 保留 | SN74S480 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x481 | UR | — | UR | 保留 | SN74S481 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x482 | UR | — | UR | 保留 | SN74S482N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x484 | R | — | R | 保留 | SN74S484AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x485 | R | — | R | 保留 | SN74S485AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x488 | LU | — | LU | 保留 | 74ACT488 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x490 | R | — | R | 保留 | SN74LS490N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x491 | SR | — | SR | 保留 | SN74LS491NS | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x498 | R | — | R | 保留 | SN74LS498NS | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x500 | LU | — | LU | 保留 | 74F500 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x502 | SR+ | — | SR+ | 保留 | 74LS502 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x503 | SR+ | — | SR+ | 保留 | 74LS503 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x504 | SR+ | — | SR+ | 保留 | 74LS504 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x505 | LU | — | LU | 保留 | 74F505 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x508 | LU | — | LU | 保留 | SN74S508 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x515 | SR+ | — | SR+ | 保留 | 74HCT515 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x516 | LU | — | LU | 保留 | SN74S516 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x518 | SR | — | SR | 保留 | SN74ALS518N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x519 | SR | — | SR | 保留 | SN74ALS519N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x520 | R | — | R | 保留 | SN74ALS520N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74ALS520N/556066) |
| 74x521 | R | — | R | 保留 | SN74ALS521N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x522 | SR | — | SR | 保留 | SN74ALS522N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x524 | SR | — | SR | 保留 | 74F524 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x525 | R | — | R | 保留 | 74F525 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x526 | UR | — | UR | 保留 | SN74ALS526N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x527 | UR | — | UR | 保留 | SN74ALS527N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x528 | UR | — | UR | 保留 | SN74ALS528N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x531 | R | — | R | 保留 | SN74S531N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x532 | R | — | R | 保留 | SN74S532N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x533 | R | — | R | 保留 | CD74HC533E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x534 | R | — | R | 保留 | CD74HC534E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x535 | R | — | R | 保留 | SN74S535N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x536 | R | — | R | 保留 | SN74S536N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x537 | R | — | R | 保留 | MC74F537 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x538 | N+ | — | N+ | 保留 | SN74ALS538 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x539 | N+ | — | N+ | 保留 | 74F539 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x540 | N+ | — | N+ | 保留 | CD74HC540E、SN74HC540N | CD74HC540E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計27品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC540E/475940) |
| 74x541 | N+ | — | N+ | 保留 | CD74HC541E、SN74HC541N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x543 | SR+ | — | SR+ | 保留 | N74F543N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x544 | SR+ | — | SR+ | 保留 | 74F544SPC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x545 | R | — | R | 保留 | 74F545PC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x546 | SR | — | SR | 保留 | SN74LS546 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x547 | SR | — | SR | 保留 | SN74LS547 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x548 | R | — | R | 保留 | SN74LS548 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x549 | R | — | R | 保留 | SN74LS549 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x550 | SR+ | — | SR+ | 保留 | 74F550PC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x551 | SR+ | — | SR+ | 保留 | 74F551PC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x552 | SR+ | — | SR+ | 保留 | 74F552PC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x556 | UR | — | UR | 保留 | 74S556 | 74S556 を検索。タイマーなど数字だけの一致を除外。小口の出荷条件を確認できず。 | 既存台帳 |
| 74x557 | SSR | — | SSR | 保留 | SN74S557 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x558 | SSR | — | SSR | 保留 | SN74S558 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x559 | LU | — | LU | 保留 | 74F559 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x560 | N+ | — | N+ | 保留 | SN74ALS560AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x561 | N+ | — | N+ | 保留 | SN74ALS561AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x563 | N | — | N | 保留 | CD74HC563E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x564 | N+ | — | N+ | 保留 | CD74HC564E | CD74HC564E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計27品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC564E/1507377) |
| 74x566 | R | — | R | 保留 | SN74LS566 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x567 | R | — | R | 保留 | SN74LS567 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x568 | N+ | — | N+ | 保留 | SN74ALS568AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x569 | N+ | — | N+ | 保留 | SN74ALS569AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x570 | SR+ | — | SR+ | 保留 | DM74S570N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x571 | SR+ | — | SR+ | 保留 | DM74S571N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x572 | SR+ | — | SR+ | 保留 | DM74S572N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x573 | C | — | C | 保留 | CD74HC573E、CD74ACT573E、SN74HC573N | CD74HC573E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計26品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC573E/475943) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC573E) |
| 74x574 | N | — | N | 保留 | CD74HC574E、SN74HC574N、SN74ABT574AN | CD74HC574E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計26品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC574E/475946) |
| 74x575 | R | — | R | 保留 | SN74ALS575ANT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x576 | R | — | R | 保留 | SN74AS576N、SN74ALS576AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x577 | R | — | R | 保留 | SN74ALS577ANT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x579 | SR | — | SR | 保留 | MC74F579N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x580 | R | — | R | 保留 | SN74ALS580BN、SN74ALS580AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x582 | UR | — | UR | 保留 | 74F582 | 74F582 は機能資料を除外し、外形に合う個別の在庫を確かめられず。 | 既存台帳 |
| 74x583 | SR | — | SR | 保留 | 74F583 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x588 | SR+ | — | SR+ | 保留 | 74F588PC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x589 | R | — | R | 保留 | SN74LS589N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x590 | N | SSR | SSR | 変更 | SN74LS590N、TC74HC590AP | SN74LS590N。DIP の単品在庫を1系統で確認。現行表示。価格制約は強い。比較は SN74LS00N、SN74LS02N、SN74LS03N など計31品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS590N/377749) |
| 74x591 | R | — | R | 保留 | SN74LS591N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x592 | R | — | R | 保留 | SN74LS592N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x593 | R | SSR | SSR | 変更 | SN74LS593N | SN74LS593N。DIP の単品在庫を1系統で確認。現行表示。価格制約は強い。比較は SN74LS123N、SN74LS138N、SN74LS148N など計17品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS593N/377750) |
| 74x594 | N+ | — | N+ | 保留 | SN74HC594N、SN74LS594N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74HC594N/13523689) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC594N) |
| 74x595 | C | — | C | 保留 | SN74HC595N、SN74LS595N | SN74HC595N・SN74LS595N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC595N/277246) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS595N) |
| 74x596 | R | LU | LU | 変更 | SN74LS596N | SN74LS596N の保守在庫に最低注文の条件あり。装着済み部品や見積依頼を除外。一般向けの別経路は未確認。 個人売買も追加検索。対象品の広域小口を確認できず。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS596N/13478375) [2](https://knowledge.rocelec.com/knowledge/do-you-sell-to-individuals-or-consumers) |
| 74x597 | R | R | R | 維持 | CD74HC597E | CD74HC597E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC597E/1507407) |
| 74x598 | N | — | N | 保留 | SN74LS598N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x599 | R | — | R | 保留 | SN74LS599N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x600 | SR+ | — | SR+ | 保留 | SN74LS600AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x601 | SR+ | — | SR+ | 保留 | SN74LS601AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x602 | SR+ | — | SR+ | 保留 | SN74LS602AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x603 | SR+ | — | SR+ | 保留 | SN74LS603AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x604 | R | — | R | 保留 | SN74LS604N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x605 | R | — | R | 保留 | SN74LS605N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x606 | R | — | R | 保留 | SN74LS606N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x607 | R | — | R | 保留 | SN74LS607N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x608 | SR+ | — | SR+ | 保留 | SN74LS608N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x610 | R | — | R | 保留 | SN74LS610N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x611 | R | — | R | 保留 | SN74LS611N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x612 | R | — | R | 保留 | SN74LS612N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/SN74LS612N/12129412) |
| 74x613 | R | — | R | 保留 | SN74LS613N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x614 | SR | — | SR | 保留 | SN74ALS614NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x615 | SR | — | SR | 保留 | SN74ALS615NT | SN74ALS615NT の注文経路と国際発送の裏付け不足。 | 既存台帳 |
| 74x616 | SR+ | — | SR+ | 保留 | SN74ALS616N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x617 | SR+ | — | SR+ | 保留 | SN74ALS617N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x620 | R | — | R | 保留 | SN74ALS620AN、HD74HC620P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x621 | R | — | R | 保留 | SN74ALS621AN | SN74ALS621AN と 74LS621 の接尾辞、外形と小口流通を要確認。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74ALS621AN/13467003) |
| 74x622 | R | — | R | 保留 | SN74ALS622AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x623 | R | — | R | 保留 | SN74LS623N、SN74ALS623AN | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS623N/1594856) |
| 74x624 | SR | SR | SR | 維持 | SN74LS624N | SN74LS624N。DIP の単品在庫を2系統で確認。現行表示。価格制約は軽度。比較は SN74LS00N、SN74LS02N、SN74LS03N など計28品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS624N/377754) [2](https://eu.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS624N) |
| 74x625 | SR | — | SR | 保留 | SN74LS625N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x626 | SR | — | SR | 保留 | SN74LS626N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x627 | R | — | R | 保留 | SN74LS627N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x628 | SR | — | SR | 保留 | SN74LS628N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS628N/377755) |
| 74x629 | SR | SR | SR | 維持 | SN74LS629N | SN74LS629N。DIP の単品在庫を2系統で確認。現行表示。価格制約は軽度。比較は SN74LS00N、SN74LS02N、SN74LS03N など計32品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS629N/377756) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LS629N) |
| 74x630 | SR+ | — | SR+ | 保留 | SN74LS630N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x631 | SR+ | — | SR+ | 保留 | SN74LS631N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x632 | UR | — | UR | 保留 | SN74ALS632AJD | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x633 | UR | — | UR | 保留 | SN74ALS633JD | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x634 | SR+ | — | SR+ | 保留 | SN74ALS634JD | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x635 | SR+ | — | SR+ | 保留 | SN74ALS635JD | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x636 | SR+ | — | SR+ | 保留 | SN74LS636N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x637 | SR+ | — | SR+ | 保留 | SN74LS637N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x638 | R | — | R | 保留 | SN74ALS638AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x639 | R | — | R | 保留 | SN74ALS639AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x640 | R | — | R | 保留 | SN74HC640N、TC74HC640AP | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x641 | R | — | R | 保留 | SN74LS641N、SN74ALS641AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x642 | R | — | R | 保留 | SN74LS642N、SN74ALS642AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x643 | R | — | R | 保留 | SN74ALS643AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x644 | R | — | R | 保留 | SN74ALS644AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x645 | R | R | R | 維持 | SN74HC645N | SN74HC645N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC645N/376745) |
| 74x646 | R+ | — | R+ | 保留 | TC74HC646P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x647 | R | — | R | 保留 | SN74ALS647NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x648 | R+ | — | R+ | 保留 | SN74ALS648ANT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x649 | R | — | R | 保留 | SN74ALS649NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x651 | SR | — | SR | 保留 | TC74HC651P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x652 | SR+ | — | SR+ | 保留 | TC74HC652P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x653 | SR | — | SR | 保留 | SN74ALS653NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x654 | SR | — | SR | 保留 | SN74ALS654NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x655 | R | — | R | 保留 | N74F655AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x656 | R | — | R | 保留 | N74F656AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x657 | SR+ | — | SR+ | 保留 | N74F657N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x658 | R | — | R | 保留 | SN74HC658 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x659 | R | — | R | 保留 | SN74HC659 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x664 | R | — | R | 保留 | SN74HC664 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x665 | R | — | R | 保留 | SN74HC665 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x666 | SR | — | SR | 保留 | SN74ALS666NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x667 | SR | — | SR | 保留 | SN74ALS667NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x668 | N+ | — | N+ | 保留 | SN74LS668N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x669 | N+ | — | N+ | 保留 | SN74LS669N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS669N/11527913) |
| 74x670 | SR | SR | SR | 維持 | CD74HC670E、SN74LS670N | CD74HC670E・SN74LS670N。DIP の単品在庫を3系統で確認。現行表示。価格制約は軽度。比較は CD74HC138E、CD74HC157E、CD74HC166E など計43品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC670E/331629) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC670E) [3](https://www.newark.com/texas-instruments/sn74ls670n/logic-4x4-reg-file-tri-st-16dip/dp/37AJ1166) |
| 74x671 | SR | — | SR | 保留 | SN74LS671N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x672 | SR | — | SR | 保留 | SN74LS672N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x673 | SR+ | — | SR+ | 保留 | SN74LS673N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74LS673N/1594882) |
| 74x674 | SR+ | — | SR+ | 保留 | SN74LS674N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x675 | SR+ | — | SR+ | 保留 | 74F675ASPC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x676 | SR+ | — | SR+ | 保留 | N74F676N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x677 | R | — | R | 保留 | SN74ALS677ANT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x678 | R | — | R | 保留 | SN74ALS678NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x679 | R | — | R | 保留 | SN74ALS679N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x680 | R | — | R | 保留 | SN74ALS680N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x681 | SR | — | SR | 保留 | SN74LS681N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x682 | SR | SR | SR | 維持 | SN74HC682N | SN74HC682N。DIP の単品在庫を1系統で確認。現行表示。価格制約は軽度。比較は CD74HC138E、CD74HC157E、CD74HC166E など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC682N/376833) |
| 74x683 | SR | — | SR | 保留 | SN74LS683N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x684 | R | — | R | 保留 | SN74LS684N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x685 | SR | — | SR | 保留 | SN74LS685N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x686 | R | — | R | 保留 | SN74LS686NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x687 | SR | — | SR | 保留 | SN74LS687NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x688 | R | N | N | 変更 | SN74HC688N | SN74HC688N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計27品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC688N/376845) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC688N) |
| 74x689 | R | — | R | 保留 | SN74ALS689N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x690 | N+ | — | N+ | 保留 | SN74LS690N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x691 | N+ | — | N+ | 保留 | SN74LS691N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x692 | N+ | — | N+ | 保留 | SN74LS692N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x693 | N+ | — | N+ | 保留 | SN74LS693N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x694 | N+ | — | N+ | 保留 | SN74ALS694 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x695 | N+ | — | N+ | 保留 | SN74ALS695 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x696 | N+ | — | N+ | 保留 | SN74LS696N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x697 | N+ | — | N+ | 保留 | SN74LS697N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x698 | N+ | — | N+ | 保留 | SN74LS698N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x699 | N+ | — | N+ | 保留 | SN74LS699N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x700 | R | — | R | 保留 | SN74S700 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x701 | SR | — | SR | 保留 | 74F701 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x702 | SR | — | SR | 保留 | 74F702 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x705 | UR | — | UR | 保留 | 74ACT705 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x707 | LU | — | LU | 保留 | 74F707 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x708 | SR | — | SR | 保留 | 74ACT708 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x710 | LU | — | LU | 保留 | 74F710 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x711 | R | — | R | 保留 | N74F711N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x712 | R | — | R | 保留 | N74F712N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x715 | SR | — | SR | 保留 | 74ACT715 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x716 | R | — | R | 保留 | SN74LS716 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x718 | R | — | R | 保留 | SN74LS718 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x723 | SR | — | SR | 保留 | N74F723N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x724 | SR | — | SR | 保留 | SN74LS724 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x725 | SR | — | SR | 保留 | N74F725N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x730 | R | — | R | 保留 | SN74S730 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x731 | R | — | R | 保留 | SN74S731 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x732 | SR | — | SR | 保留 | 74F732 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x733 | SR | — | SR | 保留 | 74F733 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x734 | R | — | R | 保留 | SN74S734 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x740 | R | — | R | 保留 | SN74S740 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x759 | SR | — | SR | 保留 | SN74AS759N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x760 | R | R | R | 維持 | SN74AS760N、SN74ALS760N | SN74AS760N。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は 同じ20ピンの SN74AS804BN 1品のみ。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74AS760N/1568782) |
| 74x762 | SR | — | SR | 保留 | SN74ALS762N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x763 | SR | — | SR | 保留 | SN74ALS763N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x764 | SSR | — | SSR | 保留 | 74F764 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x765 | SSR | — | SSR | 保留 | 74F765 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x776 | SR+ | — | SR+ | 保留 | N74F776N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x777 | SR | — | SR | 保留 | N74F777N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x779 | R | — | R | 保留 | N74F779N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x783 | SR+ | — | SR+ | 保留 | SN74LS783 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x784 | UR | — | UR | 保留 | 74F784 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x785 | SR+ | — | SR+ | 保留 | SN74LS785 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x786 | SR | — | SR | 保留 | N74F786N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x790 | UR | — | UR | 保留 | SN74ALS790 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x793 | R | — | R | 保留 | SN74LS793 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x794 | R | — | R | 保留 | SN74LS794 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x795 | N+ | — | N+ | 保留 | SN74LS795N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x796 | N+ | — | N+ | 保留 | SN74LS796N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x797 | N+ | — | N+ | 保留 | SN74LS797N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x798 | N+ | — | N+ | 保留 | SN74LS798N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x800 | R | — | R | 保留 | SN74AS800 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x802 | R | — | R | 保留 | SN74AS802 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x803 | R | — | R | 保留 | MC74F803N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x804 | N | — | N | 保留 | SN74AS804BN | SN74AS804BN。DIP の単品在庫を1系統で確認。現行表示。価格制約は未比較。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74AS804BN/378209) |
| 74x808 | N | — | N | 保留 | SN74AS808BN、SN74ALS808AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x818 | SR | — | SR | 保留 | 74ACT818 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x819 | SR | — | SR | 保留 | SN74ALS819 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x821 | SR | — | SR | 保留 | SN74AS821NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x822 | SR | — | SR | 保留 | SN74AS822NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x823 | R | — | R | 保留 | SN74AS823NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x824 | R | — | R | 保留 | SN74AS824NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x825 | R | — | R | 保留 | 74F825SPC | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x826 | R | — | R | 保留 | SN74AS826NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x827 | R | — | R | 保留 | MC74F827 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x828 | R | — | R | 保留 | MC74F828 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x832 | N | — | N | 保留 | SN74AS832BN、SN74ALS832AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x833 | SSR | — | SSR | 保留 | SN74ABT833 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x834 | SSR | — | SSR | 保留 | IDT74FCT834A | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x835 | SR | — | SR | 保留 | N74F835N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x839 | UR | — | UR | 保留 | FP74AS839NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x840 | UR | — | UR | 保留 | FP74AS840NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x841 | SSR | — | SSR | 保留 | SN74ALS841NT | 別系列の 74F841 DIP に専門店の在庫表示。条件付き保守枠だけと断定できない。 | [1](https://centroelectronico.pt/circuitos-integrados/17260-sn74f841.html) |
| 74x842 | SSR | — | SSR | 保留 | SN74ALS842NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x843 | SSR | — | SSR | 保留 | SN74ALS843NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x844 | SSR | — | SSR | 保留 | SN74ALS844NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x845 | SR+ | — | SR+ | 保留 | SN74ALS845NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x846 | SR+ | — | SR+ | 保留 | SN74ALS846NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x848 | SR | — | SR | 保留 | SN74LS848N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x850 | SR | — | SR | 保留 | SN74AS850N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x851 | SR | — | SR | 保留 | SN74AS851N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x852 | SSR | — | SSR | 保留 | SN74AS852NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x853 | SSR | — | SSR | 保留 | SN74ABT853 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x854 | SSR | — | SSR | 保留 | IDT74FCT854A | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x856 | SSR | — | SSR | 保留 | SN74AS856NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x857 | R | — | R | 保留 | SN74ALS857NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x861 | SR+ | — | SR+ | 保留 | SN74ABT861 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x862 | SR+ | — | SR+ | 保留 | SN74ABT862 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x863 | SR+ | — | SR+ | 保留 | SN74ABT863 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x864 | SR+ | — | SR+ | 保留 | 74F864 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x866 | SR | — | SR | 保留 | SN74AS866N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x867 | SR | — | SR | 保留 | SN74AS867NT | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74AS867NT/378203) |
| 74x869 | SR | — | SR | 保留 | SN74AS869NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x870 | UR | LU | LU | 変更 | SN74ALS870NT | SN74ALS870NT の専門在庫あり。国外発送の可否は個別確認が必要。一般向けの別経路は未確認。 個人売買も追加検索。対象品の広域小口を確認できず。 | [1](https://www.electronicsurplus.com/texas-instruments-sn74als870nt-ic-ttl-dual-16-by-4-register-files) [2](https://www.electronicsurplus.com/customer-service) |
| 74x871 | UR | — | UR | 保留 | SN74ALS871N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x873 | R | — | R | 保留 | SN74AS873NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x874 | R | — | R | 保留 | SN74AS874NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x876 | SR | — | SR | 保留 | SN74AS876NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x877 | SSR | — | SSR | 保留 | SN74AS877NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x878 | R | — | R | 保留 | SN74AS878NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x879 | R | — | R | 保留 | SN74AS879NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x880 | SR | — | SR | 保留 | SN74AS880NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x881 | UR | — | UR | 保留 | SN74AS881ANT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x882 | UR | — | UR | 保留 | SN74AS882ANT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x885 | SR | — | SR | 保留 | SN74AS885NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x887 | UR | — | UR | 保留 | SN74AS887FN | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x888 | UR | — | UR | 保留 | SN74AS888FN | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x889 | LU | — | LU | 保留 | SN74AS889 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x890 | UR | — | UR | 保留 | SN74AS890GB | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x891 | UR | — | UR | 保留 | SN74AS891 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x895 | UR | — | UR | 保留 | SN74AS895FN | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x897 | UR | — | UR | 保留 | SN74AS897AGB | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x899 | SSR | — | SSR | 保留 | 74AC899 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x905 | R+ | — | R+ | 保留 | MM74C905 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x906 | R | — | R | 保留 | MM74C906N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x907 | SR | — | SR | 保留 | MM74C907N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x908 | R+ | — | R+ | 保留 | MM74C908N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x909 | R+ | — | R+ | 保留 | MM74C909 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x910 | R+ | — | R+ | 保留 | MM74C910 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x918 | R+ | — | R+ | 保留 | MM74C918 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x920 | R+ | — | R+ | 保留 | MM74C920 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x921 | R+ | — | R+ | 保留 | MM74C921 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x922 | SR | — | SR | 保留 | MM74C922N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/onsemi/MM74C922N/3238) |
| 74x923 | SR | — | SR | 保留 | MM74C923N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/onsemi/MM74C923N/3240) |
| 74x925 | SR | — | SR | 保留 | MM74C925N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x932 | SR | — | SR | 保留 | MM74C932 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x933 | SR | — | SR | 保留 | MM74C933 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x935 | SR | — | SR | 保留 | MM74C935 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x936 | SR | — | SR | 保留 | MM74C936 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x937 | SR | — | SR | 保留 | MM74C937 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x945 | SR | — | SR | 保留 | MM74C945 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x946 | SR | — | SR | 保留 | MM74C946 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x947 | SR | — | SR | 保留 | MM74C947 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x948 | SR | — | SR | 保留 | MM74C948 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x949 | SR | — | SR | 保留 | MM74C949 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x964 | SR | — | SR | 保留 | SN74ALS964NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x968 | SR | — | SR | 保留 | 74F968QC | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x978 | SR | — | SR | 保留 | 74F978 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x979 | UR | — | UR | 保留 | SN74BCT979 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x989 | R+ | — | R+ | 保留 | MM74C989 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x990 | SSR | — | SSR | 保留 | SN74ALS990N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x991 | SSR | — | SSR | 保留 | SN74ALS991N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x992 | SSR | — | SSR | 保留 | SN74ALS992NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x993 | SSR | — | SSR | 保留 | SN74ALS993NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x994 | SSR | — | SSR | 保留 | SN74ALS994NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x995 | SSR | — | SSR | 保留 | SN74ALS995NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x996 | SSR | — | SSR | 保留 | SN74ALS996NT | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1000 | SSR | N | N | 変更 | SN74AS1000AN、SN74ALS1000AN | SN74AS1000AN。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は SN74AS00N、SN74AS04N、SN74AS08N など計3品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74AS1000AN/1568451) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74AS1000AN) |
| 74x1002 | SSR | — | SSR | 保留 | SN74ALS1002AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1003 | SSR | — | SSR | 保留 | SN74ALS1003AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1004 | SSR | — | SSR | 保留 | SN74ALS1004N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1016 | SSR | — | SSR | 保留 | 74ACT1016 | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1017 | LU | — | LU | 保留 | 74ACT1017 | 2025年以降の売買・出品を追加検索。取引日を裏付けられず。廃盤確認も不足し、従来の LU で保留。 | 既存台帳 |
| 74x1018 | SR+ | — | SR+ | 保留 | SN74F1018 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x1020 | SSR | — | SSR | 保留 | SN74ALS1020AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1032 | SSR | — | SSR | 保留 | SN74AS1032AN、SN74ALS1032AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1244 | R | — | R | 保留 | SN74ALS1244AN | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x1804 | SSR | — | SSR | 保留 | DM74AS1804N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4002 | N | N | N | 維持 | CD74HC4002E | CD74HC4002E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4002E/1507039) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC4002E) |
| 74x4015 | N | — | N | 保留 | CD74HC4015E | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/rochester-electronics-llc/CD74HC4015E/11540887) |
| 74x4016 | N+ | — | N+ | 保留 | CD74HC4016E | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4016E/376729) |
| 74x4017 | C | — | C | 保留 | CD74HC4017E | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4017E/480317) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC4017E) |
| 74x4020 | C | — | C | 保留 | SN74HC4020N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4022 | R | — | R | 保留 | TC74HC4022P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4024 | N | — | N | 保留 | CD74HC4024E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4028 | R | — | R | 保留 | TC74HC4028P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4040 | C | — | C | 保留 | SN74HC4040N | SN74HC4040N。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC4040N/296-8324-5-ND/376736) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC4040N) |
| 74x4046 | N | N | N | 維持 | CD74HC4046AE | CD74HC4046AE。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4046AE/376781) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC4046AE) |
| 74x4049 | N | N | N | 維持 | CD74HC4049E、TC74HC4049P | CD74HC4049E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4049E/376784) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC4049E) |
| 74x4050 | N | N | N | 維持 | CD74HC4050E、TC74HC4050P | CD74HC4050E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4050E/296-9213-5-ND/376792) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC4050E) |
| 74x4051 | C | — | C | 保留 | CD74HC4051E | CD74HC4051E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。旧 C の継続性を追加照合。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4051E/475938) [2](https://uk.farnell.com/texas-instruments/cd74hc4051e/ic-74hc-74hc4051-dip16-6v/dp/3124947) |
| 74x4052 | N | — | N | 保留 | TC74HC4052AP | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4053 | N | — | N | 保留 | TC74HC4053AP | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4059 | N+ | — | N+ | 保留 | CD74HC4059E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4060 | C | — | C | 保留 | SN74HC4060N | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/SN74HC4060N/386620) |
| 74x4061 | SSR | — | SSR | 保留 | SN74HC4061N | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4066 | C | — | C | 保留 | SN74HC4066D | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4067 | C | — | C | 保留 | CD74HC4067E | 販売表示の型番、対象外形、単品条件、現廃または補充状況の裏付けが不足。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4067E/1507234) |
| 74x4072 | R+ | — | R+ | 保留 | TC74HC4072P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4075 | N | — | N | 保留 | CD74HC4075E | CD74HC4075E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計34品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4075E/1507240) |
| 74x4078 | R | — | R | 保留 | TC74HC4078P | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x4094 | N | N | N | 維持 | CD74HC4094E | CD74HC4094E。DIP の単品在庫を2系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC4094E/1507253) [2](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD74HC4094E) |
| 74x5074 | UR | — | UR | 保留 | N74F5074N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x40102 | R+ | — | R+ | 保留 | CD74HC40102E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x40103 | N | — | N | 保留 | CD74HC40103E | CD74HC40103E。DIP の単品在庫を1系統で確認。現行表示。価格制約は通常帯。比較は CD74HC138E、CD74HC157E、CD74HC166E など計42品。2系統目を調査中。 | [1](https://www.digikey.com/en/products/detail/texas-instruments/CD74HC40103E/376751) |
| 74x40104 | R+ | — | R+ | 保留 | CD74HC40104E | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |
| 74x40105 | N | — | N | 保留 | CD74HC40105E、TC74HC40105AP | 供給範囲・相場・補充の裏付けが不足。旧資料や非掲載のみで判断しない。 | 既存台帳 |

## 旧 UR から LU への遡及

旧 UR 68件のうち LU 1件、保留 67件。

| 番号 | 旧 | 今回 | 保存値 | 判定 | 照合候補 | 根拠・保留理由 | 資料 |
|---|---|---|---|---|---|---|---|
| 74x172 | UR | — | UR | 保留 | SN74172N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x208 | UR | — | UR | 保留 | SN74LS208 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x211 | UR | — | UR | 保留 | 74F211 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x212 | UR | — | UR | 保留 | 74F212 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x213 | UR | — | UR | 保留 | 74F213 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x215 | UR | — | UR | 保留 | SN74LS215 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x216 | UR | — | UR | 保留 | SN74LS216 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x217 | UR | — | UR | 保留 | SN74ALS217 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x218 | UR | — | UR | 保留 | SN74ALS218 | SN74ALS218 の注文記号と販売品が一致する広域在庫の裏付けなし。 | 既存台帳 |
| 74x222 | UR | — | UR | 保留 | SN74LS222N | 卸一覧の当該品は在庫なし。隣接行の在庫は除外。廃盤の裏付け不足。 | [1](https://tokiwa-west.co.jp/stock/) |
| 74x224 | UR | — | UR | 保留 | SN74LS224N | 他社 74LS224 DIP-16 に出荷表示があり、卸だけとはいえない。地域・現廃を要確認。 | [1](https://tokiwa-west.co.jp/stock/) [2](https://www.littlediode.com/components/74LS224.html) |
| 74x227 | UR | — | UR | 保留 | SN74LS227N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x228 | UR | — | UR | 保留 | SN74LS228N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x250 | UR | — | UR | 保留 | SN74AS250NT、SN74AS250ANT | SN74AS250NT の卸経路に加え A 付き DIP24 の少数出品がある。正規品ページは在庫未確認。国際小口判断まで LU を保留。 | [1](https://www.ebay.ie/itm/168766524936) [2](https://www.digikey.com/en/products/detail/texas-instruments/SN74AS250ANT/378238) [3](https://tokiwa-west.co.jp/stock/) [4](https://tokiwa-west.co.jp/service/) |
| 74x255 | UR | — | UR | 保留 | 74LS255 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x256 | UR | — | UR | 保留 | M74LS256P | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x261 | UR | — | UR | 保留 | SN74LS261N | 国内卸に残少表示、別地域にも単品候補あり。出荷条件と機能の一致を要確認。 | [1](https://tokiwa-west.co.jp/stock/) [2](https://www.electronicplus.com/) |
| 74x262 | UR | — | UR | 保留 | SN74S262N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x264 | UR | — | UR | 保留 | SN74AS264N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x269 | UR | — | UR | 保留 | N74F269N | N74F269N 終息。南アフリカで外部在庫表示、国外受付と他社供給を要確認。 | [1](https://www.nexperia.com/product/N74F269N) [2](https://www.geewiz.co.za/electrical-accessories/596774-bi-directional-binary-counter-dip24-n74f269n.html) |
| 74x281 | UR | — | UR | 保留 | SN74S281N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x282 | UR | — | UR | 保留 | SN74AS282N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x284 | UR | — | UR | 保留 | SN74284N | SN74284N を再検索。資料への掲載と実在庫の区別がつかず、国外単品条件は未確認。 | 既存台帳 |
| 74x285 | UR | — | UR | 保留 | SN74285N | 単品と国外販売の表示あり。補充・現廃を要確認。 | [1](https://www.marcospecialties.com/pinball-parts/SN74285N) [2](https://www.marcospecialties.com/info/international-ordering) |
| 74x286 | UR | — | UR | 保留 | SN74AS286N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x306 | UR | — | UR | 保留 | SN74GTLPH306 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x330 | UR | — | UR | 保留 | SN74S330N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x331 | UR | — | UR | 保留 | SN74S331N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x333 | UR | — | UR | 保留 | FP74LS333NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x334 | UR | — | UR | 保留 | SN74LS334 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x335 | UR | — | UR | 保留 | FP74LS335NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x336 | UR | — | UR | 保留 | SN74LS336 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x362 | UR | — | UR | 保留 | SN74LS362 | 74LS362 DIP20 の出品候補は製造元と出荷範囲を要確認。 | [1](https://www.ebay.de/itm/178459808723) |
| 74x384 | UR | — | UR | 保留 | SN74LS384N | 保守枠は条件付き。台湾の店頭在庫と海外発送の案内があり、国外小口受付と現廃を要確認。 | [1](https://www.100y.com.tw/product/880) [2](https://www.100y.com.tw/en/shipping) [3](https://www.rocelec.com/part/01t4w00000PQJ0AAAX-SN74LS384N) |
| 74x385 | UR | — | UR | 保留 | SN74LS385N | 同一 DIP の即納表示あり。対象地域・補充・生産の継続が不明。 | [1](https://www.littlediode.com/components/SN74LS385N.html) |
| 74x409 | UR | — | UR | 保留 | SN74S409 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x414 | UR | — | UR | 保留 | 74S414N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x416 | UR | — | UR | 保留 | 74S416N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x428 | UR | — | UR | 保留 | SN74S428N | 卸一覧では欠品。廃盤と再入荷未定は未確認。 | [1](https://tokiwa-west.co.jp/stock/) |
| 74x429 | UR | — | UR | 保留 | N74LS429N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x438 | UR | — | UR | 保留 | SN74S438N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x462 | UR | — | UR | 保留 | SN74LS462N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x481 | UR | — | UR | 保留 | SN74S481 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x482 | UR | — | UR | 保留 | SN74S482N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x526 | UR | — | UR | 保留 | SN74ALS526N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x527 | UR | — | UR | 保留 | SN74ALS527N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x528 | UR | — | UR | 保留 | SN74ALS528N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x556 | UR | — | UR | 保留 | 74S556 | 74S556 を検索。タイマーなど数字だけの一致を除外。小口の出荷条件を確認できず。 | 既存台帳 |
| 74x582 | UR | — | UR | 保留 | 74F582 | 74F582 は機能資料を除外し、外形に合う個別の在庫を確かめられず。 | 既存台帳 |
| 74x632 | UR | — | UR | 保留 | SN74ALS632AJD | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x633 | UR | — | UR | 保留 | SN74ALS633JD | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x705 | UR | — | UR | 保留 | 74ACT705 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x784 | UR | — | UR | 保留 | 74F784 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x790 | UR | — | UR | 保留 | SN74ALS790 | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x839 | UR | — | UR | 保留 | FP74AS839NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x840 | UR | — | UR | 保留 | FP74AS840NT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x870 | UR | LU | LU | 変更 | SN74ALS870NT | SN74ALS870NT の専門在庫あり。国外発送の可否は個別確認が必要。一般向けの別経路は未確認。 個人売買も追加検索。対象品の広域小口を確認できず。 | [1](https://www.electronicsurplus.com/texas-instruments-sn74als870nt-ic-ttl-dual-16-by-4-register-files) [2](https://www.electronicsurplus.com/customer-service) |
| 74x871 | UR | — | UR | 保留 | SN74ALS871N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x881 | UR | — | UR | 保留 | SN74AS881ANT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x882 | UR | — | UR | 保留 | SN74AS882ANT | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x887 | UR | — | UR | 保留 | SN74AS887FN | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x888 | UR | — | UR | 保留 | SN74AS888FN | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x890 | UR | — | UR | 保留 | SN74AS890GB | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |
| 74x891 | UR | — | UR | 保留 | SN74AS891 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x895 | UR | — | UR | 保留 | SN74AS895FN | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x897 | UR | — | UR | 保留 | SN74AS897AGB | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x979 | UR | — | UR | 保留 | SN74BCT979 | DIP なし。別外形の販売条件は混ぜず保留。 | 既存台帳 |
| 74x5074 | UR | — | UR | 保留 | N74F5074N | 汎用番号と代表型番の照合で、対象を限定する販売条件または一般向けの継続注文を確定できず。 | 既存台帳 |

## 検証

マスターの件数と番号、旧値からの変更、分類と個別ページの整合性を照合。実行した検査は python -m unittest discover -s scripts -p "test_*rarity*.py" と test_merge_fp.py および git diff --check。公開データの検査に合格。非公開データを必要とする検査には省略あり。メーカー一次資料のない販売表示は暫定とした。

## 残課題

保留分はメーカーの現廃と地域別の単品注文条件を再確認する。暫定分も相場・入荷の推移、別の販売経路が分かり次第見直す。
