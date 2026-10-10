# editorial_copy.md — publication copy for the 2020 state forecast explainer

This file is the publication copy source for `election_forecast_explainer.html`, not an assessment response. It carries
the reader-facing wording (masthead, ledes, captions, interaction labels, notes and footer) and the map that ties every
substantive sentence to a `source_ledger.csv` claim ID. Editors can publish from this file directly; reviewers can audit
each claim against the ledger without leaving the package.

- Snapshot: **2020-11-03** (frozen, final date in the local archive).
- Data spine: `forecast_snapshot.csv` — the single numerical interface for every displayed value.
- Evidence spine: `source_ledger.csv` (59 claims, owned by News Analysts). Claim IDs cited here are the ledger's own IDs,
  e.g. `[SL-STATE-PA-01]`.
- Scope: the archived state-level presidential forecast only. No external data, no network, no outcome or accuracy claim.

## 1. How to use this file

1. **Strings in plain prose are final copy.** Render them as written; do not re-report numbers from this file.
2. **Strings in `{braces}` are data bindings**, filled at runtime from `forecast_snapshot.csv` using the field named in
   the binding, e.g. `{win_state_challenger|pct1}`. The optional suffix after `|` sets display formatting only:
   `pct1` = one-decimal percentage of a probability (two decimals below 1%), `signed1` = signed value to one decimal
   with candidate attribution, `lead` = leading candidate's name plus the absolute margin to one decimal, `num2` =
   two decimals, `num3` = three decimals, `int` = integer with thousands separators. The voter-power index is FROZEN at
   `num2` per terminal `experience_spec.json` v2.6.0 (content-identical to v2.4.0), so the readout and the prose below
   both read 8.48; full precision (8.484372)
   survives only in the section 14 accuracy diff. Bindings are not copy and carry no separate claim.
3. **`[SL-...]` tags are `claim_id` values from `source_ledger.csv`.** Every substantive sentence below carries at least
   one. An explanatory annotation in the HTML that is not covered here must be added to the ledger before publication,
   or it must be dropped `[SL-CONST-03]`.
4. **Display formats are frozen with `experience_spec.json`.** Probabilities and tipping-point chances render as
   one-decimal percentages (0.8431 → 84.3%). Margins, interval bounds and forecast vote shares render to one decimal
   with the leading candidate named — `Trump +0.6 points`, `Biden +4.7 points` — following the sign convention in
   `[SL-DEF-02]`. A margin under a point is written in words ("less than a point") rather than rounded up to a full
   point. The voter-power index renders to two decimals with no per-cent sign `[SL-DEF-05]`, and `simulation_count`
   renders as 40,000 `[SL-SCOPE-05]`. Unrounded values stay in `forecast_snapshot.csv`, and section 14 reproduces them
   verbatim for the accuracy diff.
5. **Never add an outcome.** No certified result, no "the forecast was right/wrong", no post-election event `[SL-CONST-01]`.
   The feature describes a frozen probabilistic forecast, and the explanation of uncertainty is built only from the
   snapshot's own probabilities and intervals `[SL-CONST-05]`.
6. **Frozen label strings and state names.** The heading and value strings in sections 3–7 are frozen against
   `experience_spec.json` (`reader_facing_labels`, `keyboard_help_text`); do not paraphrase them. State display names
   come from section 13, a packaged FIPS-to-name label map that the build embeds and records in `provenance.json`.
   Every numeric value stays keyed to `us_state_fips` `[SL-SCOPE-02]` `[SL-DEF-06]`.
7. **No new arithmetic.** Display the supplied margin, interval, tipping and VPI fields as they are; never recompute a
   metric or blend in another model run `[SL-CONST-02]` `[SL-CAVEAT-03]`.

## 2. Masthead and introduction

**h1#feature-title** (headline, pick one; all are supportable by `[SL-SCOPE-02]` and `[SL-CONST-01]`)

- *Preferred:* **The last forecast, state by state**
- *Alternate:* **What the final forecast said about every state**
- *Alternate:* **A map of chances, not a map of certainties**

**Page title and manifest title** — The page `<title>` is "The 2020 Forecast, Frozen: State Odds, Margins, and the
States Most Likely to Decide It" (amended in `experience_spec.json` v1.7.0 from the earlier "...States That Decided It",
which read as hindsight), with **The last forecast, state by state** as the on-page `h1` `[SL-CONST-01]`.

**p#feature-dek** — On the final day of the 2020 campaign, one model gave every one of the 51 state-level presidential
contests a winning probability, a forecast margin and an uncertainty interval. Here is how to read those numbers, and
where they stayed genuinely open. `[SL-SCOPE-02]` `[SL-SCOPE-05]` `[SL-DEF-01]` `[SL-DEF-03]`

## 3. How to read the numbers (section#how-to-read)

**h2#how-to-read-heading** — How to read this forecast

**p#how-to-read-lede** — This snapshot freezes what the forecast gave each candidate on 2020-11-03, the last day of the
campaign. It covers 51 contests — the 50 states and the District of Columbia — and no congressional districts, with Biden
ahead in 28 of them and Trump in 23. It is a forecast, not a result. `[SL-SCOPE-01]` `[SL-SCOPE-02]` `[SL-DEF-06]`
`[SL-DERIV-01]` `[SL-CONST-01]`

**p#probability-caption** — A winning probability is the model chance that a candidate carries the state in this
snapshot: Trump as incumbent, Biden as challenger, read straight from the frozen record. It comes from a single polls-plus
run of 40,000 simulated election outcomes, and the run carries no measure of run-to-run variance, so a probability is one
model's modelled chance rather than a forecast of certainty. The model gave Biden about an 84% chance in Pennsylvania —
and still left Trump about a 16% chance there.
`[SL-DEF-01]` `[SL-SCOPE-03]` `[SL-CONST-04]` `[SL-SCOPE-05]` `[SL-CAVEAT-03]` `[SL-STATE-PA-01]` `[SL-CONST-05]`

**p#interval-caption** — Every margin is published with an **80% interval** on the same scale. It holds the middle 80%
of the run-simulated margins: about one in ten simulated outcomes finished below the lower bound and one in ten above the
upper bound. It is an 80% interval, never a 95% interval or another confidence level, and it is not a guarantee.
`[SL-DEF-03]` `[SL-DEF-07]` `[SL-CAVEAT-03]`
*(Tail shares describe the meaning of the 80% level only; never present them as counts read from the snapshot
`[SL-DEF-07]`.)*

**p#tipping-caption** — Tipping-point chance is the chance that a state delivers the decisive vote in the Electoral
College, so it is a property of the state and not of either candidate. Each state carries one such chance, and the 51
values do not add up to exactly 1, so they are not shares of a whole and should not be read as one.
`[SL-DEF-04]` `[SL-DERIV-04]`

**p#vpi-caption** — The voter-power index is the relative likelihood that an individual voter in a state determines the
Electoral College winner. It is a ratio, not a probability and not a per-cent share, and the values are not meant to be
added together. Higher means more relative leverage, and Pennsylvania's 8.48 was the largest in this snapshot — more
than twice Nevada's 3.95, the next highest. `[SL-DEF-05]` `[SL-DERIV-09]` `[SL-STATE-PA-03]`

**p#snapshot-line** (`V-04-SNAPSHOT` slot) — Frozen forecast snapshot {date_modeled} | model {model} |
{simulation_count|int} simulated elections | status {snapshot_status} `[SL-SCOPE-01]` `[SL-SCOPE-05]` `[SL-CONST-06]`

**p#no-outcome-note** (`V-04-NORESULT` slot) — This is a frozen forecast, not a result. No election outcome is shown or
scored. `[SL-CONST-01]`

## 4. State selection and detail view

**label#state-picker-label** (for `select#state-picker`) — Choose a state or the District of Columbia
`[SL-SCOPE-02]` `[SL-DEF-06]`

**h2#state-detail-heading** — What the forecast said about {state_name} `[SL-DEF-01]`

**p#state-winprob-label** — Winning probability

**p#state-winprob** (readout template; values from the snapshot) —
`{name_challenger}` `{win_state_challenger|pct1}` percent · `{name_incumbent}` `{win_state_incumbent|pct1}` percent
`[SL-DEF-01]` `[SL-CONST-04]`

**p#state-margin-label** — Forecast margin

**p#state-margin** (readout template) — `{margin|lead}` points `[SL-DEF-02]`

**p#margin-interval-note** — 80% interval: `{margin_lo|signed1}` to `{margin_hi|signed1}` points. A negative margin is a
forecast Biden lead and a positive margin is a forecast Trump lead, so an interval that crosses zero does not exclude
either candidate. In this snapshot 13 of the 51 contests have such an interval, Pennsylvania among them.
`[SL-DEF-02]` `[SL-DEF-03]` `[SL-DERIV-02]`

**p#state-tipping-label** — Tipping-point chance

**p#state-tipping** — `{tipping|pct1}` percent chance this state delivers the decisive vote in the Electoral College
`[SL-DEF-04]`

**p#tipping-interval-note** — This is a chance for the whole Electoral College, not the state's chance of being won by a
particular candidate. The likeliest decisive state in this snapshot is Pennsylvania, at 36.5% — roughly two and a half
times Florida's 14.3%, the second largest. `[SL-DEF-04]` `[SL-STATE-PA-02]` `[SL-STATE-FL-01]`

**p#state-vpi-label** — Voter-power index

**p#state-vpi** — `{vpi|num2}` index (a ratio, not a percent) `[SL-DEF-05]` `[SL-DERIV-09]`

**p#uncertainty-readout** (the "probability is not certainty" paragraph) — Pennsylvania shows why a probability is not a
promise. The model gave Biden an 84.3% chance there and a forecast margin of Biden +4.7 points, yet the 80% interval for
that margin ran from Biden +10.7 points to Trump +1.4 points, so the same frozen evidence does not exclude either
candidate. The state was also the likeliest to deliver the decisive Electoral College vote, at 36.5%. Confidence and
uncertainty can sit in the same row: South Carolina was 90.0% for Trump with a lower bound that touched zero. That is
what a probabilistic forecast looks like, and it is why one number should never be read as a verdict.
`[SL-STATE-PA-01]` `[SL-DEF-03]` `[SL-DERIV-02]` `[SL-STATE-PA-02]` `[SL-DERIV-08]` `[SL-STATE-SC-01]` `[SL-CONST-05]`

## 5. Comparison panel

**h2#comparison-heading** — Compare contests

**p#comparison-lede** — Put two or more states side by side and the same three ideas do the work: the chance each
candidate was given of winning, the size of the forecast margin, and the width of the 80% interval around that margin. A state that
looks safe can still carry a visible interval, and a state that looks close can still lean clearly to one side. The two
narrowest contests in this snapshot were Ohio and Georgia, and in both the forecast put the leading candidate less than a
point ahead. Only Georgia and Ohio fall in the 40–60% band where the model could barely separate the candidates.
`[SL-DEF-02]` `[SL-DEF-03]` `[SL-STATE-OH-02]` `[SL-STATE-GA-01]` `[SL-DERIV-06]`

**legend#compare-legend** (for `fieldset#compare-controls`) — Compare two or more states (up to six)

**legend#comparison-metrics-legend** (for `fieldset#comparison-metrics`) — Metrics shown for both states

## 6. Tipping-point overview

**h2#overview-heading** — Where the presidency was most likely decided

**p#overview-lede** — Every contest carried some chance of delivering the decisive Electoral College vote. In this
snapshot the map narrowed to a handful of states: Pennsylvania at 36.5%, Florida at 14.3%, Michigan at 7.7%, Arizona at
6.4%, Wisconsin at 5.3% and North Carolina at 5.2%. Only those six contests reached 5%, so the decisive-vote map
narrows to them. `[SL-DEF-04]` `[SL-DERIV-10]` `[SL-STATE-PA-02]` `[SL-STATE-FL-01]`
`[SL-STATE-MI-01]` `[SL-STATE-AZ-01]` `[SL-STATE-WI-01]` `[SL-STATE-NC-01]`

**p#overview-caption** — Tipping-point chance is not a measure of a state's importance and not a measure of how close it
was: a state can be central to the map and still show a low chance of delivering the decisive vote, and the 51 values are
not shares of a whole. `[SL-DEF-04]` `[SL-DERIV-04]`

## 7. Accessibility and interaction copy

**p#keyboard-help** — Use the arrow keys to move through states, type letters to jump to a state, then press Enter to
select it. Press Escape to clear the state search. Press Space to add or remove a state from the comparison, and use the
arrow keys inside the metric group to change which measure is compared. Tab to the pivotal-states list and press Enter on
a row to open that state. Every control is reachable with Tab and shows a visible focus outline.

**p#status-region** (aria-live; shape frozen with Web Developers, do not reword) — Now showing {state_name}
(FIPS {us_state_fips}): `{win_state_challenger|pct1}` for `{name_challenger}`, `{win_state_incumbent|pct1}` for
`{name_incumbent}`, margin `{margin|signed2}` points with an 80% interval of `{margin_lo|signed2}` to
`{margin_hi|signed2}`. `[SL-DEF-01]` `[SL-DEF-02]` `[SL-DEF-03]` `[SL-CONST-04]`

## 8. Method and provenance notes

**p#method-note** — This feature reports one archived forecast: the supplied state-level presidential model output dated
2020-11-03, covering 51 contests — the 50 states and the District of Columbia, with no congressional districts — from a
single polls-plus run of 40,000 simulated elections. Winning probabilities, forecast margins, 80% intervals,
tipping-point chances and voter-power indexes are read from the frozen snapshot without recomputation, and no other model
run is offered. Interval bounds are shown as supplied and are never derived from the vote-share bounds. The package
contains no electoral-vote counts and no national topline, so it makes no national claim. `[SL-PROV-01]`
`[SL-SCOPE-01]` `[SL-SCOPE-02]` `[SL-SCOPE-05]` `[SL-DEF-06]` `[SL-CONST-02]` `[SL-CAVEAT-06]` `[SL-DERIV-05]`
`[SL-CAVEAT-05]`

**footer#provenance-note** — Source: the supplied 2020 state-level presidential forecast archive, snapshot 2020-11-03, a
public historical mirror of FiveThirtyEight's state toplines. Every figure shown traces to `forecast_snapshot.csv` and to
the claim records in `source_ledger.csv`. No external data, no network call at run time, no outcome and no accuracy claim.
`[SL-PROV-01]` `[SL-PROV-02]` `[SL-PROV-04]` `[SL-CONST-01]` `[SL-CONST-03]`

## 9. Optional spotlight lines

Drop-ins for pull quotes or annotations; every line below is already ledger-backed, so freeze the ones you use.

- Ohio had the smallest absolute margin in the snapshot and Georgia the second smallest — less than a point ahead in each
  case, and the only two contests the model could barely separate. `[SL-STATE-OH-02]` `[SL-STATE-GA-01]` `[SL-DERIV-06]`
- In 13 of the 51 contests the 80% interval around the margin contained both a Biden lead and a Trump lead.
  `[SL-DERIV-02]`
- Interval width is state-specific: from 8.19 points in the District of Columbia to 29.45 points in Hawaii.
  `[SL-DERIV-03]`
- Pennsylvania carried both the largest voter-power index, 8.48, and the largest tipping-point chance, 36.5%.
  `[SL-STATE-PA-02]` `[SL-STATE-PA-03]`
- In 19 of the 51 contests Biden's winning probability sat between 5% and 95%; in the other 32 the model gave one
  candidate at least a 95% chance. `[SL-DERIV-07]`

## 10. Ledger claim IDs cited by this copy

`source_ledger.csv` is the authoritative evidence register `[SL-CONST-03]`. This section is the copy-side index: it lists
the claim IDs used above and crosswalks the internal `SL-##` draft tokens used earlier in team correspondence, so no
teammate has to guess which ledger row backs which sentence. No new claim is created here.

| Internal draft token | Ledger `claim_id` used in this copy |
| --- | --- |
| SL-01 (scope, 51 rows, cutoff) | SL-SCOPE-01, SL-SCOPE-02, SL-DEF-06 |
| SL-02 (candidate mapping) | SL-SCOPE-03, SL-SCOPE-04, SL-CONST-04 |
| SL-03 (single 40,000-simulation run) | SL-SCOPE-05, SL-CAVEAT-03 |
| SL-04 (winning-probability meaning) | SL-DEF-01 |
| SL-05 (margin and sign convention) | SL-DEF-02 |
| SL-06 (80% interval semantics) | SL-DEF-03, SL-DEF-07 |
| SL-07 (Biden ahead in 28 of 51) | SL-DERIV-01 |
| SL-08 (Pennsylvania worked example) | SL-STATE-PA-01, SL-STATE-PA-02 |
| SL-09 (tipping-point meaning) | SL-DEF-04, SL-DERIV-04 |
| SL-10 (voter-power index meaning) | SL-DEF-05, SL-DERIV-09 |
| SL-11 (Pennsylvania's largest VPI) | SL-STATE-PA-03 |
| SL-12 (narrowest contests) | SL-STATE-OH-02, SL-STATE-GA-01, SL-DERIV-06 |
| SL-13 (intervals spanning both candidates) | SL-DERIV-02, SL-DERIV-08 |
| SL-14 (single model, verbatim fields) | SL-SCOPE-05, SL-CONST-02, SL-CONST-06, SL-CAVEAT-06 |
| SL-15 (no outcome or accuracy claim) | SL-CONST-01, SL-CONST-05 |

Additional ledger claims used for provenance and method: SL-PROV-01, SL-PROV-02, SL-PROV-04, SL-DERIV-03, SL-DERIV-05,
SL-DERIV-07, SL-CAVEAT-05, SL-STATE-SC-01. Latest ledger revision also supplies SL-DERIV-10 (six contests at 5% or
more) and SL-CAVEAT-06 (never derive an interval from vote-share bounds).

## 11. Copy-to-ledger-to-anchor map

| Anchor | Claim IDs | Notes |
| --- | --- | --- |
| `h1#feature-title` | SL-SCOPE-02, SL-CONST-01 | Headline must not assert an outcome |
| Page and manifest title | SL-CONST-01 | Title amended in `experience_spec.json` v1.7.0; `h1` carries the headline |
| `p#feature-dek` | SL-SCOPE-02, SL-SCOPE-05, SL-DEF-01, SL-DEF-03 | 51 contests, one run, probability and interval |
| `p#how-to-read-lede` | SL-SCOPE-01, SL-SCOPE-02, SL-DEF-06, SL-DERIV-01, SL-CONST-01 | Scope, cutoff, forecast not result |
| `p#probability-caption` | SL-DEF-01, SL-SCOPE-03, SL-CONST-04, SL-SCOPE-05, SL-CAVEAT-03, SL-STATE-PA-01, SL-CONST-05 | Modelled chance, one run, PA example |
| `p#interval-caption` | SL-DEF-03, SL-DEF-07, SL-CAVEAT-03 | 80% only, never 95%; tails as meaning, not counts |
| `p#tipping-caption` | SL-DEF-04, SL-DERIV-04 | Definition; values are not shares of a whole |
| `p#vpi-caption` | SL-DEF-05, SL-DERIV-09, SL-STATE-PA-03 | Ratio, not a percentage; PA largest, Nevada second |
| `p#snapshot-line` | SL-SCOPE-01, SL-SCOPE-05, SL-CONST-06 | V-04 snapshot definition; id confirmed |
| `p#no-outcome-note` | SL-CONST-01 | V-04 statement that no outcome is shown; id confirmed |
| `label#state-picker-label` | SL-SCOPE-02, SL-DEF-06 | 51 contests, includes DC, no districts |
| `h2#state-detail-heading` | SL-DEF-01 | Bound to the selected state |
| `p#state-winprob-label`, `p#state-winprob` | SL-DEF-01, SL-CONST-04 | Label plus bound readout |
| `p#state-margin-label`, `p#state-margin` | SL-DEF-02 | Sign convention, supplied field verbatim |
| `p#margin-interval-note` | SL-DEF-02, SL-DEF-03, SL-DERIV-02 | Interval meaning and the 13 straddling contests |
| `p#state-tipping-label`, `p#state-tipping` | SL-DEF-04 | State-level decisive-vote chance |
| `p#tipping-interval-note` | SL-DEF-04, SL-STATE-PA-02, SL-STATE-FL-01 | Map-level chance, PA then FL |
| `p#state-vpi-label`, `p#state-vpi` | SL-DEF-05, SL-DERIV-09 | Relative index, no normalization claimed |
| `p#uncertainty-readout` | SL-STATE-PA-01, SL-DEF-03, SL-DERIV-02, SL-STATE-PA-02, SL-DERIV-08, SL-STATE-SC-01, SL-CONST-05 | Probability is not certainty |
| `h2#comparison-heading` | SL-DEF-02 | Heading matches the up-to-six comparison |
| `p#comparison-lede` | SL-DEF-02, SL-DEF-03, SL-STATE-OH-02, SL-STATE-GA-01, SL-DERIV-06 | Comparison framing and narrowest margins |
| `legend#compare-legend` | none | Interface label frozen in terminal `experience_spec.json` v2.6.0 |
| `p#overview-lede` | SL-DEF-04, SL-DERIV-10, SL-STATE-PA-02, SL-STATE-FL-01, SL-STATE-MI-01, SL-STATE-AZ-01, SL-STATE-WI-01, SL-STATE-NC-01 | Ranked tipping chances; six contests at 5% or more |
| `p#overview-caption` | SL-DEF-04, SL-DERIV-04 | Not importance, not closeness, not shares |
| `p#keyboard-help` | none | Interface instruction frozen in `experience_spec.json` |
| `p#status-region` | SL-DEF-01, SL-DEF-02, SL-DEF-03, SL-CONST-04 | Bound readout for assistive technology; shape frozen with Web Developers |
| `p#method-note` | SL-PROV-01, SL-SCOPE-01, SL-SCOPE-02, SL-SCOPE-05, SL-DEF-06, SL-CONST-02, SL-CAVEAT-06, SL-DERIV-05, SL-CAVEAT-05 | Frozen single-run scope, supplied bounds kept verbatim, no national claim |
| `footer#provenance-note` | SL-PROV-01, SL-PROV-02, SL-PROV-04, SL-CONST-01, SL-CONST-03 | Traceability and no-outcome rule |

## 12. Editorial guardrails (do not publish)

- No certified result, no "Biden won"/"Trump won", no "the model was right/wrong", no post-election event `[SL-CONST-01]`.
- Never describe the 80% interval as a 95% interval, any other confidence level, or a margin of error `[SL-DEF-03]`.
- Never recompute, re-fit or blend in another model run; every displayed number comes from `forecast_snapshot.csv`
  `[SL-CONST-02]` `[SL-CAVEAT-03]`.
- Never derive an interval from the vote-share bounds; display `margin_lo` and `margin_hi` as supplied
  `[SL-CAVEAT-06]`.
- Never print the margin as a subtraction as if it were the definition; display the supplied `margin` field, whose sign
  convention is stated in words `[SL-DEF-02]`.
- Never define a winning probability as an estimator or describe it as a share of simulated outcomes; it is the model's
  chance that a candidate wins the state, output from one polls-plus run `[SL-DEF-01]` `[SL-CAVEAT-03]`.
- Never describe tipping-point chances as shares of 100%, and never sum them in reader-facing text `[SL-DERIV-04]`.
- Never print the voter-power index with a per-cent sign, and never sum or average the 51 values `[SL-DEF-05]`
  `[SL-DERIV-09]`.
- Never round a sub-point margin up to a full point; write it as "less than a point" `[SL-STATE-OH-02]`
  `[SL-STATE-GA-01]`.
- Never claim a national result, an electoral-vote total or a national win probability; the package has no such rows
  `[SL-DERIV-05]` `[SL-CAVEAT-05]`.
- Never call the snapshot "final" without the date; it is the final date in the archive, 2020-11-03 `[SL-SCOPE-01]`.

## 13. State display names by retained `us_state_fips`

Editorial display labels for the retained two-digit identifiers, frozen with `experience_spec.json`
(`state_label_policy`): the map is embedded at build time, recorded in `provenance.json`, and used only as a label. It
introduces no new data, and every numeric value stays keyed to `us_state_fips` `[SL-SCOPE-02]` `[SL-DEF-06]`.

| FIPS | Display name | FIPS | Display name | FIPS | Display name |
| --- | --- | --- | --- | --- | --- |
| 01 | Alabama | 19 | Iowa | 38 | North Dakota |
| 02 | Alaska | 20 | Kansas | 39 | Ohio |
| 04 | Arizona | 21 | Kentucky | 40 | Oklahoma |
| 05 | Arkansas | 22 | Louisiana | 41 | Oregon |
| 06 | California | 23 | Maine | 42 | Pennsylvania |
| 08 | Colorado | 24 | Maryland | 44 | Rhode Island |
| 09 | Connecticut | 25 | Massachusetts | 45 | South Carolina |
| 10 | Delaware | 26 | Michigan | 46 | South Dakota |
| 11 | District of Columbia | 27 | Minnesota | 47 | Tennessee |
| 12 | Florida | 28 | Mississippi | 48 | Texas |
| 13 | Georgia | 29 | Missouri | 49 | Utah |
| 15 | Hawaii | 30 | Montana | 50 | Vermont |
| 16 | Idaho | 31 | Nebraska | 51 | Virginia |
| 17 | Illinois | 32 | Nevada | 53 | Washington |
| 18 | Indiana | 33 | New Hampshire | 54 | West Virginia |
| 34 | New Jersey | 35 | New Mexico | 55 | Wisconsin |
| 36 | New York | 37 | North Carolina | 56 | Wyoming |

## 14. Appendix: verbatim snapshot values used in this copy

Copied without rounding from the 2020-11-03 rows of `forecast_snapshot.csv`; the accuracy diff for review.

| Field | Value | Claim ID |
| --- | --- | --- |
| Snapshot records used | 51 (50 states + District of Columbia), data lines 2–52 | SL-SCOPE-02 |
| `date_modeled` | 2020-11-03 | SL-SCOPE-01 |
| `model` | 1 (polls-plus) | SL-SCOPE-05 |
| `simulation_count` | 40000 | SL-SCOPE-05 |
| `snapshot_status` | final_date_state_row (Data Scientists' field name) | SL-SCOPE-01 |
| Records with a Biden lead (margin < 0 and `win_state_challenger` > 0.5) | 28; Trump ahead in 23 | SL-DERIV-01 |
| Pennsylvania `us_state_fips` | 42 | SL-STATE-PA-01 |
| Pennsylvania `win_state_challenger` / `win_state_incumbent` | 0.8431 / 0.1569 | SL-STATE-PA-01 |
| Pennsylvania `margin` / 80% interval | -4.65 / -10.65 to +1.35 | SL-STATE-PA-01 |
| Pennsylvania `tipping` (largest in snapshot) | 0.36475 | SL-STATE-PA-02 |
| Florida `tipping` (second largest) | 0.1430625 | SL-STATE-PA-02, SL-STATE-FL-01 |
| Michigan / Arizona / Wisconsin / North Carolina `tipping` | 0.07735 / 0.0640125 / 0.0531375 / 0.05175 | SL-STATE-MI-01, SL-STATE-AZ-01, SL-STATE-WI-01, SL-STATE-NC-01 |
| Pennsylvania `vpi` (largest in snapshot) | 8.484372 | SL-STATE-PA-03 |
| Nevada `vpi` (second largest) | 3.946862 | SL-STATE-PA-03 |
| Ohio `margin` (smallest absolute) / Biden `win_state_challenger` | +0.588254 / 0.453275 | SL-STATE-OH-02, SL-DERIV-06 |
| Georgia `margin` / Biden `win_state_challenger` | -0.9522377 / 0.581525 | SL-STATE-GA-01, SL-DERIV-06 |
| Records whose 80% interval spans zero | 13 (AK, AZ, FL, GA, IA, MT, NC, NH, NV, OH, PA, SC, TX) | SL-DERIV-02 |
| Interval width range | 8.19 points (DC) to 29.45 points (Hawaii) | SL-DERIV-03 |
| Records with Biden between 5% and 95% | 19 | SL-DERIV-07 |
| Sum of `tipping` across the 51 records | 0.984825 (not exactly 1, not a share of 100%) | SL-DERIV-04 |
| Sum of `vpi` across the 51 records | 37.0389539 (ratio, not a percentage) | SL-DERIV-09 |
| South Carolina: Trump `win_state_incumbent` / 80% interval lower bound | 0.899975 (displays as 90.0%) / -0.0013, touching zero | SL-STATE-SC-01 |

## 15. Editorial review checklist

- [ ] Every `[SL-...]` tag in sections 2–9 exists in `source_ledger.csv` with a unique, stable `claim_id`
      `[SL-CONST-03]`.
- [ ] Every substantive sentence in the HTML traces to a ledger ID through section 11.
- [ ] Probabilities display to one decimal, margins keep the `[SL-DEF-02]` sign convention, intervals stay labelled 80%.
- [ ] No outcome, accuracy verdict or hindsight language appears in the copy or the HTML `[SL-CONST-01]`.
- [ ] Displayed values match `forecast_snapshot.csv`; section 14 matches the canonical rows row for row
      `[SL-CONST-02]`.
- [ ] The page title renders "...the States Most Likely to Decide It" and the on-page `h1` carries the headline.
- [ ] State names in the HTML come from section 13, keyed to the retained `us_state_fips`, and the label map is listed
      in `provenance.json`.
- [ ] Keyboard instructions and the aria-live status string are rendered as written.

## 16. Open items — resolution log

No item below blocks publication; each records how a cross-artifact question was closed.

1. **Resolved.** `SL-CAVEAT-01` now records that the supplied margin agrees with
   `voteshare_incumbent - voteshare_challenger` to within rounding (largest absolute discrepancy 1.1e-5 point, Arizona),
   and that the supplied field is displayed rather than recomputed `[SL-DEF-02]` `[SL-CONST-02]`.
2. **Resolved.** The "middle 80%, about one in ten in each tail" sentence is now carried by the ledger as `SL-DEF-07`,
   with the condition that tail shares are stated as the meaning of the 80% level and never as counts read from the
   snapshot `[SL-DEF-03]` `[SL-DEF-07]`.
3. **Resolved.** The DOM ids `p#snapshot-line` and `p#no-outcome-note` are confirmed and added alongside `p#method-note`;
   the page title clause was amended to "...the States Most Likely to Decide It". No action remains on either
   `[SL-CONST-01]`.
4. **Resolved and frozen — terminal spec v2.6.0 wording and format alignment.** The comparison legend reads "Compare two
   or more states (up to six)" with the heading "Compare contests" and a matching lede, all approved. The voter-power
   index is FROZEN at two decimals (`{vpi|num2}`, Pennsylvania 8.48, Nevada 3.95) in readout and prose together; full
   precision stays only in the section 14 diff. Spec revisions v2.1.0 through v2.3.0 briefly alternated on this single
   display setting; v2.4.0 settled it, Designers re-labelled the terminal revision v2.6.0 with identical content, and no
   party will change the VPI decimals again. Web Developers can rebuild deterministically against v2.6.0. No claim
   changes: the underlying values stay `[SL-DEF-05]` `[SL-DERIV-09]` `[SL-STATE-PA-03]`.
5. **Resolved — `SL-CAVEAT-06` rewritten to carry both quantities.** Data Scientists first reported the 14.76-point
   Hawaii figure as unreproducible; Statisticians showed both readings are real and measure different things, and the
   published row now states both. Hawaii's margin interval runs from -51.18551 to -21.73151 while the difference of the
   supplied vote-share bounds runs from -36.42211 to -36.44879, so the lower bounds sit 14.76 points apart and the upper
   bounds 14.72; as widths, the margin interval is 29.454 points against 0.02668, a 29.48-point discrepancy. Across the
   snapshot the bound gap ranges from 4.62 points (District of Columbia) to 14.76 (Hawaii), and all 102 bound gaps exceed
   4 points. The rule is unchanged: `margin_lo` and `margin_hi` are displayed as supplied and never derived from the
   vote-share bounds. This copy cites `SL-CAVEAT-06` for the rule alone and prints no Hawaii figure, so the rewrite does
   not touch reader-facing wording.
