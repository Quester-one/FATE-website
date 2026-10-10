# Source URLs and provenance

| Local file | Origin | URL | Notes |
|---|---|---|---|
| `common/fivethirtyeight_data_readme.md` | FiveThirtyEight official data repository | https://raw.githubusercontent.com/fivethirtyeight/data/master/election-forecasts-2020/README.md | Official data-directory README; legacy CSV endpoints now redirect. |
| `source/presidential_state_toplines_2020.csv` | MTNA public historical mirror of FiveThirtyEight state toplines | https://raw.githubusercontent.com/mtna/data-public/master/data/fivethirtyeight/election-forecasts-2020/presidential-state-toplines-2020/latest.csv | Frozen local input; documented field renames and FIPS conversion. |
| `source/presidential_state_toplines_2020_README.md` | MTNA mirror documentation | https://raw.githubusercontent.com/mtna/data-public/master/data/fivethirtyeight/election-forecasts-2020/presidential-state-toplines-2020/README.md | Explains transformations from the upstream source. |
| `common/mtna_harvester.py` | MTNA mirror harvesting code | https://raw.githubusercontent.com/mtna/data-public/master/data/fivethirtyeight/election-forecasts-2020/presidential-state-toplines-2020/harvester.py | Provenance-only; do not execute it to obtain new data. |

The FiveThirtyEight project site has since migrated. The supplied local files are the sole competition source of truth; external URLs are cited only to document provenance.
