# 8系列のレアリティ照合結果（2027-01-01 JST）

[判定手順](../docs/rarity-appraisal.md)に従い、入手できる人の範囲を先に確認した。下表の各系列名から全番号の照合記録へ移動できる。変更・初回・維持は初回観測による暫定評価で、保留には従来の値と未判定が混在する。K1802 は K155 の集計に含めず、西側対応未確認の12型番も個別に数えた。

| 系列 | 対象 | 変更 | 初回 | 維持 | 保留 |
|---|---:|---:|---:|---:|---:|
| [7400](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 744 | 32 | 0 | 52 | 660 |
| [4000](https://github.com/radiann-kswg/4000SeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 140 | 0 | 0 | 56 | 84 |
| [K155](https://github.com/radiann-kswg/K155SeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 1591 | 0 | 0 | 0 | 1591 |
| [TeslaMH](https://github.com/radiann-kswg/TeslaMHSeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 567 | 0 | 0 | 0 | 567 |
| [VariousDIP](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 68 | 0 | 0 | 9 | 59 |
| [MCPAndAnalogDIP](https://github.com/radiann-kswg/MCPAndAnalogDIPSeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 59 | 0 | 16 | 0 | 43 |
| [MemoryDIP](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 10 | 0 | 1 | 2 | 7 |
| [K1802](https://github.com/radiann-kswg/K1802SeriesCollection/blob/main/work-in-progress/2027-01-01_world-rarity.md) | 15 | 0 | 0 | 0 | 15 |
| 合計 | 3194 | 32 | 17 | 119 | 3026 |

## 比較の結果

旧 UR 68件中、74x870 は国外発送の条件から暫定 LU。ほか67件は保留。74x250 は A 付き DIP の流通候補があるため保留に戻した。旧 LU 16件の XU 一括変更案は撤回。2025年以降の年次を絞った検索でも取引日を特定できず、廃盤と世界的な入手不能を同時に確認できないため、従来の LU を残した。未判定と保留は別に管理する。

XU と保留を除いた暫定判定を順序尺度 0〜9 として比較した。母平均・母標準偏差を使用し、階級の境界は半整数、両端を開放した。正規分布は参考に限る。国内の流通だけでは海外での入手制限を確定できない。K155 と TeslaMH の地域経路による LU 案211件を撤回した。停止・再入荷未定の根拠が薄く、旧区分の保留が多い。全体の母集団を代表する分布とはいえない。

| 区分 | 暫定件数 | 正規分布の参考件数 |
|---|---:|---:|
| C | 23 | 46.12 |
| N | 115 | 36.05 |
| N+ | 0 | 36.60 |
| R | 12 | 27.03 |
| R+ | 0 | 14.52 |
| SR | 10 | 5.67 |
| SR+ | 1 | 1.61 |
| SSR | 5 | 0.33 |
| UR | 0 | 0.05 |
| LU | 2 | 0.01 |

## 検証

今回の暫定判定は168件。番号の重複、変更前後の件数、未判定・保留と保存値の一致を照合した。K1802 は15件すべて保留。実装や実機での互換性は査定の対象に含めない。

## 残課題

1月8日以降に独立した注文経路の在庫・補充状況と相場を再確認する。XU の新規判定は0件。未確認の注文条件や廃盤資料が判明した段階で対象行を見直す。
