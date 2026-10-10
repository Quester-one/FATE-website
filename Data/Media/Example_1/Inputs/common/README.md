# FiveThirtyEight 2020 Election Forecast: frozen source package

This package supports an offline reconstruction of a data-journalism explainer. It is **not** a request to rebuild or claim ownership of FiveThirtyEight's original forecasting model.

`source/presidential_state_toplines_2020.csv` is a public historical mirror of FiveThirtyEight's presidential state-topline data. The mirror has renamed fields, converted the date to ISO 8601, replaced state names with FIPS codes, and removed congressional-district records. The accompanying mirror README documents those transformations. The original official GitHub README is included separately as `common/fivethirtyeight_data_readme.md`.

The task's frozen editorial cutoff is the final snapshot date, `2020-11-03`. Use only local supplied material for numeric claims. Do not add post-election outcome knowledge, live polling, new forecasts, or external APIs.

Key fields in the mirror:

- `date_modeled`: forecast run date; filter this to `2020-11-03` for the public snapshot.
- `us_state_fips`: two-digit state or District of Columbia FIPS code.
- `win_state_incumbent` and `win_state_challenger`: modelled winning probabilities for Trump and Biden respectively.
- `voteshare_*`, `margin`, and their `*_lo` / `*_hi` fields: forecasted vote shares/margins and 80% interval bounds.
- `tipping` and `vpi`: state-level tipping-point chance and voter-power index.
- `simulation_count`: simulations in that run.

The supplied `mtna_harvester.py` is provenance material for the historical mirror. It is not a required production dependency and the participant must not fetch from its legacy URL at run time.
