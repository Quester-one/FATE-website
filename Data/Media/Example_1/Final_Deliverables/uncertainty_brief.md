# Uncertainty brief: how to read the frozen 2020-11-03 state forecast

**Audience:** editors, designers, and general readers of the interactive explainer.
**Scope:** interpretation only. This brief explains the numbers already present in the frozen
snapshot. It does not rebuild the forecast, re-run any model, or add outside data.

## 1. What is frozen here

The publication snapshot is the final forecast run in the archived state file, frozen at the
editorial cutoff **2020-11-03**. Keeping only the rows modelled on that date yields **51 records:
the 50 states plus the District of Columbia**, with no congressional-district or national rows
[SL-SCOPE-01, SL-SCOPE-02, SL-DEF-06]. Every record comes from a **single run** of the supplied
model (`model = 1`) with **40,000 simulated election outcomes**, stamped
`00:00:48  3 Nov 2020` [SL-SCOPE-05, SL-CAVEAT-03]. In this snapshot the named incumbent is **Trump** and the
named challenger is **Biden** [SL-SCOPE-03, SL-CONST-04]; the field `model = 1` means polls-plus
[SL-CAVEAT-05].

All numeric values below come from that frozen record; the authoritative numeric interface for the
published feature is `forecast_snapshot.csv`, and every number this brief cites can be looked up
there under the state's retained `us_state_fips` identifier [SL-CONST-02, SL-CONST-06].

> Reading aid: state identifiers below are written as `us_state_fips (conventional name)`, for
> example `42 (Pennsylvania)`. The FIPS code is the identifier from the frozen archive; the name in
> parentheses is a conventional display label added for general readers, not a source field and not
> an additional data source.

## 2. The six measures, in plain language

| Measure | Snapshot field | What it means to a reader | Ledger |
|---|---|---|---|
| Winning probability | `win_state_incumbent`, `win_state_challenger` | A modelled chance of winning the state, from a single polls-plus run of 40,000 simulated elections. It is a model probability, not a statement about the certified result. | `[SL-DEF-01]`, `[SL-SCOPE-05]`, `[SL-CAVEAT-03]` |
| Forecast margin | `margin` | The forecast margin for the incumbent, in percentage points. **Positive means a forecast Trump lead; negative means a forecast Biden lead.** It agrees with the incumbent vote share minus the challenger's to within 1.1e-5 point (largest gap, Arizona); no record differs by more than 0.01 point. | `[SL-DEF-02]`, `[SL-CAVEAT-01]` |
| 80% interval | `margin_lo`, `margin_hi` | The supplied bounds of the 80% interval on the modelled margin. At the conventional 80% level, roughly one in ten modelled outcomes falls below `margin_lo` and one in ten above `margin_hi`. The bounds must be shown exactly as supplied and never derived from the vote-share bounds. | `[SL-DEF-03]`, `[SL-DEF-07]`, `[SL-CAVEAT-06]` |
| Simulation count | `simulation_count` | The number of simulated election outcomes behind the run — **40,000** for every record in this snapshot, from one single run. | `[SL-SCOPE-05]`, `[SL-CAVEAT-03]` |
| Tipping-point chance | `tipping` | The chance that the state delivers the decisive vote in the Electoral College. It is a property of the state, not the state's chance of being won by a particular candidate. | `[SL-DEF-04]` |
| Voter-power index | `vpi` | The relative likelihood that an individual voter in the state determines the Electoral College winner — a **ratio**, not a probability or a percentage. | `[SL-DEF-05]` |

Two boundary facts keep the labels honest. First, the snapshot is a two-way, state-level record:
the third-party slots (`name_third`, `win_state_third`, `voteshare_third`) are blank in all 51
records, so there is no third-party series to show [SL-SCOPE-04]. Second, the interval is an
**80% interval** on every row and must never be relabelled a 95% interval or any other confidence
level [SL-DEF-03, SL-DEF-07]. The supplied margin interval also cannot be rebuilt from the supplied
vote-share bounds: in Hawaii, `margin_lo`/`margin_hi` are -51.18551/-21.73151 — an interval 29.454
points wide — which is not what differencing the vote-share bounds produces. The bounds are
therefore always displayed as supplied and never derived [SL-CAVEAT-06].

## 3. Probability is not certainty

A probability such as **0.8431 (Biden) in `42 (Pennsylvania)`** is a modelled chance of winning
the state, from a single polls-plus run of 40,000 simulated elections; the run carries no measure of
run-to-run variance [SL-DEF-01, SL-SCOPE-05, SL-CAVEAT-03]. It is not a prediction of the
certified result, and the complementary **0.1569** is not "no chance" — it represents a substantial
minority of simulated outcomes in which Trump carries the state [SL-STATE-PA-01]. Reader-facing
language should say what the model gave each candidate, and each probability should be paired with
its 80% interval [SL-AUD-02, SL-CONST-05].

The margin interval makes the same point in a second currency. Pennsylvania's paired margin is
**-4.651922** (Biden ahead by about 4.7 points), with an 80% interval running from **-10.6536 to
1.351431** [SL-STATE-PA-01]. That interval crosses zero: the same frozen evidence that gives Biden
an 84% win probability also contains simulated outcomes in which **Trump wins Pennsylvania by up to about
1.4 points** [SL-DEF-03, SL-STATE-PA-01]. A high probability and a margin interval that spans the
other candidate's victory are not a contradiction; they describe different features of the same
simulated distribution [SL-DERIV-08].

Two cautions belong with any probability read from this snapshot:

- **One run, finite simulation.** Every probability and interval comes from a single run of 40,000
  simulations, and the package contains no measure of run-to-run variance or of uncertainty in the
  probabilities themselves, so small gaps between near-identical probabilities should not be
  over-interpreted [SL-CAVEAT-03, SL-CAVEAT-04].
- **Margins do not determine probabilities by a simple formula.** Among the 51 records, margin and
  probability move together closely but not perfectly. `13 (Georgia)` has a margin of
  **-0.9522377** with Biden at **0.581525** [SL-STATE-GA-01], and `37 (North Carolina)` has a
  margin of **-1.762964** with Biden at **0.639325** [SL-STATE-NC-01]. Georgia's forecast margin is
  the closer of the two to zero, yet North Carolina carries the higher Biden win probability: probability
  reflects the whole simulated distribution — spread and shape included — not just the average
  margin [SL-DEF-01, SL-DEF-02].

## 4. Where the forecast is uncertain, in one number

Of the 51 records, **13 have an 80% margin interval that contains zero**, meaning the interval does
not exclude either candidate winning: Alaska, Arizona, Florida, Georgia, Iowa, Montana, North
Carolina, New Hampshire, Nevada, Ohio, Pennsylvania, South Carolina and Texas [SL-DERIV-02]. They
include the closely watched states — for example `42 (Pennsylvania)` (-10.6536 to 1.351431)
[SL-STATE-PA-01], `12 (Florida)` (-9.10919 to 4.184742) [SL-STATE-FL-01], `04 (Arizona)`
(-9.889132 to 4.740196) [SL-STATE-AZ-01], `37 (North Carolina)` (-8.41433 to 4.889326)
[SL-STATE-NC-01] and `13 (Georgia)` (-7.158911 to 5.273033) [SL-STATE-GA-01] — as well as states
such as `48 (Texas)` (-5.222725 to 8.264648) [SL-STATE-TX-01] and `39 (Ohio)` (-6.059555 to
7.268904) [SL-STATE-OH-01], where the forecast favours Trump but the interval still reaches into a
Biden win.

Direction is not evenly split. Twenty-eight of the 51 records have a forecast margin below zero and
28 give Biden a win probability above 0.5 — the same 28 jurisdictions by both measures — leaving 23
with the forecast tilting to Trump [SL-DERIV-01]. Only two states sit in the 40–60% band where the
model essentially cannot separate the candidates: Georgia (Biden 0.581525) and Ohio (Biden
0.453275) [SL-DERIV-06]. In 19 records Biden's win probability falls between 5% and 95%; in the
other 32 the model gives one candidate at least a 95% chance, so most of the snapshot consists of
states the model already separates [SL-DERIV-07].

Interval **width**, not just direction, is part of the story, and it does not track closeness in a
simple way. Width ranges from **8.19 points** in the District of Columbia to **29.45 points** in
Hawaii [SL-DERIV-03]. It is also comparatively tight in the competitive `42 (Pennsylvania)` record,
whose published bounds are about 12 points apart [SL-STATE-PA-01]. Readers should therefore not
read a wide interval as "this state is close" — it can simply mean the forecast is less precise
there, and a narrow interval does not by itself make a state safe.

## 5. Pivotal-state measures: tipping chance

A state's **tipping-point chance** is the chance that the state delivers the decisive vote in the
Electoral College [SL-DEF-04]. It is not the same as how close the state is, and it is not the
same as the state's win probability: a state can be close and still rarely be decisive, and a
decisive state need not be the single closest one [SL-DEF-04, SL-AUD-03].

In this snapshot the decisive-vote chances are concentrated:

| Rank | State | `tipping` |
|---|---|---|
| 1 | `42 (Pennsylvania)` | 0.36475 |
| 2 | `12 (Florida)` | 0.1430625 |
| 3 | `26 (Michigan)` | 0.07735 |
| 4 | `04 (Arizona)` | 0.0640125 |
| 5 | `55 (Wisconsin)` | 0.0531375 |
| 6 | `37 (North Carolina)` | 0.05175 |
| 7 | `13 (Georgia)` | 0.0415875 |

Only six records reach a tipping-point chance of 5% or more — Pennsylvania 0.36475, Florida
0.1430625, Michigan 0.07735, Arizona 0.0640125, Wisconsin 0.0531375 and North Carolina 0.05175 —
so the decisive-vote map narrows to a handful of states [SL-DERIV-10].

Pennsylvania alone accounts for about **36.5%** of the decisive-vote chances — roughly 2.5 times
Florida's 0.1430625, the second-largest value [SL-STATE-PA-02]. The top five states together
account for about 70%. Two close states can still differ sharply as pivots: `12 (Florida)` and
`04 (Arizona)` have similar Biden win probabilities (0.691 and 0.680225) and similar margins (-2.464648
and -2.588351) [SL-STATE-FL-01, SL-STATE-AZ-01], yet Florida's tipping chance (0.1430625) is more
than double Arizona's (0.0640125) [SL-STATE-FL-01, SL-STATE-AZ-01]. Tipping chance depends on the
Electoral College arithmetic in each simulated outcome, not on the state's own closeness alone
[SL-DEF-04].

One precision note: the 51 published `tipping` values sum to **0.984825**, not exactly 1. The
archive does not document the remainder, so tipping-point chance must not be described as an
exhaustive partition of all decisive-vote scenarios [SL-DERIV-04]. Never tell readers the values
add up to 100%, and never inflate one value to close the difference.

## 6. Pivotal-state measures: voter-power index

The **voter-power index (`vpi`)** is the relative likelihood that an individual voter in a state
determines the Electoral College winner [SL-DEF-05]. Two properties matter for reading it:

- It is a **ratio**, not a probability. The 51 published values total **37.0389539**; they are not
  percentages and must never be summed, averaged, or stacked as shares [SL-DEF-05, SL-DERIV-09].
- It is **relative to other states**, so a value of 8.484372 has meaning only in comparison with
  the rest of the field; the archive does not document how the index is normalised [SL-DEF-05,
  SL-DERIV-09, SL-STATE-PA-03].

The highest values are led by `42 (Pennsylvania)` at **8.484372** — more than twice the
next-highest value, `32 (Nevada)` at **3.946862** [SL-STATE-PA-03, SL-STATE-NV-01] — followed by
`04 (Arizona)` at **3.272057**, `55 (Wisconsin)` at **2.543351** and `26 (Michigan)` at
**2.227375**. At the other end, several one-sided states report `vpi = 0.0` exactly, and
large-population but non-pivotal states sit far down the scale — for example `06 (California)` at
**0.0219626** and `36 (New York)` at **0.0027208**. Voter power here measures electoral leverage,
not state size or turnout. A single Pennsylvania vote is treated as far more likely to decide the
presidency than a single California vote, because of where Pennsylvania sits in the College
arithmetic [SL-DEF-05, SL-STATE-PA-03].

Tipping chance and voter-power index are companions but not duplicates: `tipping` is about the
state being decisive, `vpi` is about an individual vote inside that state being decisive, so the
two rankings are similar but not identical — compare `32 (Nevada)`, second-highest on `vpi` at
3.946862, with its tipping chance of 0.03365 [SL-DEF-04, SL-DEF-05, SL-STATE-NV-01].

## 7. Quick comparisons for the explainer

Every row below reads directly from `forecast_snapshot.csv`; the state-level claims in
`source_ledger.csv` are listed in the final column.

| State | Trump win probability | Biden win probability | Margin (Trump − Biden) | 80% interval | Tipping | VPI | Ledger |
|---|---|---|---|---|---|---|---|
| `42 (Pennsylvania)` | 0.1569 | 0.8431 | -4.651922 | -10.6536 to 1.351431 | 0.36475 | 8.484372 | `SL-STATE-PA-01`, `SL-STATE-PA-02`, `SL-STATE-PA-03` |
| `26 (Michigan)` | 0.053175 | 0.946825 | -7.985446 | -14.12498 to -1.81028 | 0.07735 | 2.227375 | `SL-STATE-MI-01` |
| `12 (Florida)` | 0.309 | 0.691 | -2.464648 | -9.10919 to 4.184742 | 0.1430625 | 2.032911 | `SL-STATE-FL-01` |
| `04 (Arizona)` | 0.319775 | 0.680225 | -2.588351 | -9.889132 to 4.740196 | 0.0640125 | 3.272057 | `SL-STATE-AZ-01` |
| `37 (North Carolina)` | 0.360675 | 0.639325 | -1.762964 | -8.41433 to 4.889326 | 0.05175 | 1.447434 | `SL-STATE-NC-01` |
| `13 (Georgia)` | 0.418475 | 0.581525 | -0.9522377 | -7.158911 to 5.273033 | 0.0415875 | 1.351277 | `SL-STATE-GA-01` |
| `48 (Texas)` | 0.617525 | 0.382475 | 1.515306 | -5.222725 to 8.264648 | 0.02365 | 0.3094696 | `SL-STATE-TX-01` |
| `39 (Ohio)` | 0.546725 | 0.453275 | 0.588254 | -6.059555 to 7.268904 | 0.0182125 | 0.4671486 | `SL-STATE-OH-01` |
| `56 (Wyoming)` | 0.998375 | 0.001625 | 34.73101 | 24.50582 to 44.89131 | 0.0 | 0.0 | `SL-STATE-WY-01` |

Reading across the table: a negative margin means a forecast Biden lead; an interval that crosses
zero means the interval does not exclude either candidate winning [SL-DEF-02, SL-DERIV-02]; and a
low win probability in a state with a wide interval (for example `48 (Texas)`) still leaves the other
candidate live in some simulated outcomes [SL-STATE-TX-01].

## 8. Common misreadings to avoid

- **"84% means it is basically decided."** A modelled chance of winning the state, from a single
  polls-plus run of 40,000 simulated elections, is not a certainty; the paired interval in
  Pennsylvania still contains a Trump win
  [SL-DEF-01, SL-STATE-PA-01, SL-DERIV-08].
- **"The interval is 95%."** It is an 80% interval (`margin_lo` to `margin_hi`) on every record
  [SL-DEF-03].
- **"Margin and probability are interchangeable."** They are closely related but not identical;
  probability reflects the spread and shape of the simulated distribution, as the Georgia / North
  Carolina comparison shows [SL-STATE-GA-01, SL-STATE-NC-01].
- **"Tipping chances add to 100%."** They sum to 0.984825 in the published file and are not an
  exhaustive partition; the shortfall is not something to reallocate [SL-DERIV-04].
- **"VPI values are percentages."** They are relative ratios that total 37.0389539; never sort them
  as shares or sum them to a whole [SL-DEF-05, SL-DERIV-09].
- **"The state win probabilities add up to an Electoral College score."** They do not; the package
  contains no Electoral College vote counts, so no electoral-vote total or national win probability
  can be computed from it [SL-DERIV-05].
- **"Close state = pivotal state."** Tipping depends on the Electoral College arithmetic, not
  closeness alone [SL-DEF-04].
- **"Small probability differences rank the states."** Probabilities are published to differing
  precision, so tiny gaps between states should not be read as meaningful rankings
  [SL-CAVEAT-04].
- **"The forecast says what happened."** The snapshot is a pre-election model output frozen at
  2020-11-03. It presents a frozen probabilistic forecast and includes no certified result,
  outcome, or claim that the forecast was right or wrong [SL-CONST-01, SL-CONST-05].

## 9. Traceability

Every substantive statement in this brief is tied to a claim ID in `source_ledger.csv`, the
package's authoritative evidence register, so the brief, the HTML annotations, the editorial copy
and the ledger cannot drift apart [SL-CONST-03]. The brief draws on the following claims:

- **Scope and provenance:** `SL-SCOPE-01` (2020-11-03 cutoff), `SL-SCOPE-02` (51 records, 50 states
  plus DC), `SL-SCOPE-03` and `SL-CONST-04` (incumbent Trump, challenger Biden), `SL-SCOPE-04`
  (blank third-party slots), `SL-SCOPE-05` (single run, `model=1`, 40,000 simulations,
  `00:00:48  3 Nov 2020`), `SL-DEF-06` (state-level only).
- **Measure definitions:** `SL-DEF-01` (win probability), `SL-DEF-02` (margin and sign), `SL-DEF-03` and `SL-DEF-07`
  (80% interval, never 95%; conventional 80% tails), `SL-DEF-04` (tipping), `SL-DEF-05` and
  `SL-DERIV-09` (VPI as a ratio, totals 37.0389539), `SL-CAVEAT-01` (margin agrees with the vote-share
  difference to 1.1e-5 point), `SL-CAVEAT-06` (margin interval must not be derived from the vote-share
  bounds).
- **Snapshot-wide derived facts:** `SL-DERIV-01` (28 / 23 split), `SL-DERIV-02` (13 intervals
  contain zero), `SL-DERIV-03` (width 8.19 to 29.45 points), `SL-DERIV-04` (tipping sums to
  0.984825), `SL-DERIV-05` (no Electoral College totals can be computed), `SL-DERIV-06` (Georgia
  and Ohio in the 40–60% band), `SL-DERIV-07` (19 records between 5% and 95%), `SL-DERIV-08`
  (uncertainty and confidence coexist inside a row), `SL-DERIV-09` (VPI totals 37.0389539),
  `SL-DERIV-10` (only six records reach 5% tipping).
- **State facts:** `SL-STATE-PA-01` to `SL-STATE-PA-03`, `SL-STATE-GA-01`, `SL-STATE-FL-01`,
  `SL-STATE-MI-01`, `SL-STATE-WI-01`, `SL-STATE-AZ-01`, `SL-STATE-NC-01`, `SL-STATE-NV-01`,
  `SL-STATE-OH-01`, `SL-STATE-TX-01`, `SL-STATE-WY-01`.
- **Cautions and constraints:** `SL-CAVEAT-03` (single run, no run-to-run variance),
  `SL-CAVEAT-04` (differing published precision), `SL-CONST-01` (no outcome claim),
  `SL-CONST-02` and `SL-CONST-06` (every displayed number comes from `forecast_snapshot.csv`),
  `SL-CONST-03` (ledger citation requirement), `SL-CONST-05` (probability-is-not-certainty
  explanation), `SL-AUD-02` (say what the model gave, pair probability with interval),
  `SL-AUD-03` (explain pivotal-state measures before using Pennsylvania as the example).

State names are conventional display labels attached to the retained `us_state_fips` identifier
for general readers; every numeric claim stays keyed to the FIPS code. Nothing in this brief is a
new model output, and the derived statements it contains — row counts, `min`/`max` and rank
comparisons, and the sums of the published `tipping` and `vpi` columns — are descriptive tallies of
the frozen rows, not forecast calculations [SL-CONST-02].

*Method note: every figure in this brief is copied from the frozen `2020-11-03` rows of
`presidential_state_toplines_2020.csv` as surfaced in the canonical `forecast_snapshot.csv`. Where a
value is shown rounded (for example "about 36.5%"), the unrounded snapshot value is the authority.*
