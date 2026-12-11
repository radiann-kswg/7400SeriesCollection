# 概要の図

リポジトリの読み方を人が読み取るための図です。Claude Design のキャンバス「リポジトリ README 図解」の頁「7400SeriesCollection」で作図し、PNG に書き出しました。

- 正本ではありません。内容の正本は下の表の「対応する箇所」です。食い違ったら正本を正とし、図を直します。
- 図を直すときは、キャンバスのアートボードを直してから書き出し直します。この PNG を画像編集で直しません。
- 件数（型番の数など）は図に入れていません。増えるたびに図が古くなるためです。

| ファイル | アートボード | 内容 | 対応する箇所 |
|---|---|---|---|
| `collection_map.png` | CollectionMap | マスター（`overview/`）の汎用型番を軸に、`datasheets/`・`usage/`・`structures/`・`pcb-demo/` がつながる。`getstarting/` は Git 管理外 | `README.md` 冒頭と「ディレクトリ構造」、`AGENTS.md` |
| `tile_anatomy.png` | TileAnatomy | 標本タイル 1 枚の構成。ソケットと 20 個の接点、接点ごとの部品（スイッチ・押しボタン・LED・空き）。例は 74x161 | `pcb-demo/_carrier/README.md`、`pcb-demo/_carrier/tiles/index.json` |
| `tile_contacts.png` | TileContacts | DIP-14・16・20 を 20 ピンソケットへ挿したときの、ピン番号と接点番号の対応 | `pcb-demo/_carrier/README.md`、`scripts/generate_specimen_tile.py` |
| `tile_coverage.png` | TileCoverage | 仮想 IC の型番のうち、タイルがあるもの・今の規則で作れるもの・規則の追加が要るもの | `pcb-demo/_carrier/tiles/index.json`、`structures/scripts/virtual_part_sources.json` |
| `tile_pipeline.png` | TilePipeline | ピン仕様からタイルの設計データとタイル一覧ができ、現物とショールームがそれを使う流れ | `pcb-demo/REQUIREMENTS.md` D36〜D41、`pcb-demo/_carrier/README.md` |

書き出し: `collection_map.png` は 2026-12-10、`tile_*.png` は 2026-12-11。

`tile_*.png` の 4 枚は `scripts/make_tile_diagrams.py` がアートボード（`.temp/diagrams/*.dc.html`）を作り、`scripts/shoot_tile_diagrams.py` が PNG に書き出します。タイル一覧と仮想 IC の一覧から描くので、タイルが増えたら作り直してキャンバスにも送ります。`tile_coverage.png` の「作れる・規則の追加が要る」は仮想 IC のピン一覧からの機械的な見立てで、一次資料の確認に代わるものではありません。

## 図の約束

- 太い枠の箱は軸になるデータと現物、灰色の箱は読み物、破線の枠は Git 管理外の範囲です。
- 文字は図の幅 1128 px に対して 13 px 以上です。
- 書体は見出しが明朝（Noto Serif JP）、本文がゴシック（BIZ UDP ゴシック）、ファイル名が等幅です。
