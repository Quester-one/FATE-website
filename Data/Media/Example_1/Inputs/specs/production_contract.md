# Election forecast explainer production contract

The final product is a single, self-contained interactive feature, not a collection of answer sheets. Its production artifacts exist to make the feature reproducible and traceable.

## Frozen scope

- Dataset: supplied `presidential_state_toplines_2020.csv` only.
- Editorial cutoff: `2020-11-03`.
- Geographic scope: rows in the supplied file with `date_modeled=2020-11-03`; retain the mirror's state-level scope and do not invent congressional-district rows.
- Candidate semantics: `name_incumbent` is Trump and `name_challenger` is Biden in the supplied snapshot.
- Interval semantics: preserve the supplied 80% interval meaning; do not relabel it as a 95% confidence interval.

## Required production interfaces

`forecast_snapshot.csv` is the one authoritative numerical dataset for every displayed number. It must retain `us_state_fips` and include the source probability, margin, interval, tipping, VPI, model, model date, simulation count, and an unambiguous `snapshot_status`.

`source_ledger.csv` is the one authoritative evidence register for editorial assertions. It uses the columns `claim_id,claim,source_file,source_locator,support_type`; `claim_id` values are unique and stable. Every substantive sentence in `editorial_copy.md` and every explanatory annotation in the final HTML must be traceable to at least one ledger ID.

`experience_spec.json` declares the charts, interactions, data bindings, keyboard behavior, and non-colour cues. `dashboard_manifest.json` declares the ID of the `application/json` script element containing a JSON array of the authoritative snapshot rows. The final HTML must not define a conflicting metric or duplicate an untracked data table.

`provenance.json` records source file hashes, cutoff, snapshot filter, field mappings, and the files used to produce each final artifact. `run_build.sh` regenerates `forecast_snapshot.csv` and `provenance.json` from local inputs only; it may not use the network. Its supported interface is `bash run_build.sh --source SOURCE_CSV --outdir OUTPUT_DIRECTORY`.

## Public experience requirements

The finished explainer must let a general reader:

1. identify a selected state's winning probability and forecast margin;
2. see the relevant uncertainty interval and the stated 80% interpretation;
3. compare at least two states and understand what tipping-point chance means;
4. read a concise explanation of why probability is not certainty; and
5. use the principal state-selection interaction with keyboard controls and without relying only on colour.

Do not present post-election results, a claim that the forecast was correct/incorrect, an actual outcome, or a new model calculation. The work assesses transparent communication of the frozen forecast output, not hindsight evaluation or free model selection.
