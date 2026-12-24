# K155・VariousDIP の Structure を含む版への更新

## 変更

- `seriesK1` を [9f53fb6](https://github.com/radiann-kswg/K155SeriesCollection/commit/9f53fb623148f431975bf3f85cd153e9c01cada1) へ進めた。キリル型番の内部構造 [K155SeriesStructure](https://github.com/radiann-kswg/K155SeriesStructure) が `seriesK1/structures/` に入る。型番のデータは前の版と同じ。
- [VariousDIPSeriesCollection](https://github.com/radiann-kswg/VariousDIPSeriesCollection) を `seriesVariousDIP/` として追加した（[c97396b](https://github.com/radiann-kswg/VariousDIPSeriesCollection/commit/c97396b5127d09ea09142dae8e5129c969603b8e)）。内部構造は `seriesVariousDIP/structures/`。入れ方は `series4000/`・`seriesK1/` に合わせ、フォルダ名は台帳識別子にした。
- README と AGENTS.md に、置き場所・取得方法・更新手順を足した。
- 下流の 7400SeriesProcessor・7400SeriesDecimalistProcessor・7400SeriesEmulator は、本リポジトリの `collection` を通して両方を参照する。下流に直接のサブモジュールは足さない。

## 検証

```sh
git submodule update --init --recursive seriesK1 seriesVariousDIP
python -B seriesK1/scripts/check_overview.py --crossref overview/7400_series_ic_overview.json
python -B seriesVariousDIP/scripts/check_overview.py
python -m unittest discover -s scripts -q
python scripts/build_sourcing.py --check
```

## 残課題

- なし。
