# Story brief - the final pre-election snapshot of the 2020 state forecast

Owner: News Analysts, Reporters, and Journalists. This brief owns the audience question, the
selection of factual claims that may appear in the feature, and the source-locator record.
Companion artifact: `source_ledger.csv` (57 claims, IDs `SL-*`). Every number quoted below is
traceable to a ledger ID and, through it, to a line and field of the frozen local record.

## 1. Audience question {#Sec-1}

Primary audience: general readers with no forecasting background who want to look up their own
state, compare it with another, and come away knowing what the numbers did and did not claim.

Central audience question: **On the last day of the 2020 campaign, what did the state-level
forecast give each candidate - and how much uncertainty sat behind those numbers?**

The five public experience requirements in `specs/production_contract.md` map onto five
reader sub-questions the story must answer in this order:

1. What was my state's forecast? - winning probability and forecast margin (`SL-DEF-01`, `SL-DEF-02`).
2. How sure was that? - the 80% interval, named as an 80% interval (`SL-DEF-03`).
3. How does my state compare with another? - side-by-side probabilities, margins and intervals (`SL-DERIV-01`, `SL-STATE-WY-01`).
4. Which states were most likely to decide it? - tipping-point chance and voter-power index (`SL-DEF-04`, `SL-DEF-05`, `SL-STATE-PA-02`).
5. Why is 84% not a promise? - the interval spans; forecast is not outcome (`SL-DERIV-08`, `SL-CONST-01`).

Reader takeaway we are writing toward: *a state forecast is a probability with an interval, not a
result with a margin of error*; the snapshot was confident about many states and genuinely
uncertain about a handful, and Pennsylvania sat at the centre of that uncertainty.

## 2. The frozen record - and what it is not {#Sec-2}

- The record is one snapshot: `date_modeled = 2020-11-03`, 51 records covering 50 states plus the
  District of Columbia, taken from data lines 2-52 of the supplied mirror CSV (`SL-SCOPE-01`,
  `SL-SCOPE-02`).
- It is a single model run: polls-plus (`model = 1`), 40,000 simulations, stamped
  `00:00:48  3 Nov 2020` (`SL-SCOPE-05`). There is no run-to-run variation in the package
  (`SL-CAVEAT-03`).
- Candidate semantics are fixed: incumbent Trump, challenger Biden (`SL-SCOPE-03`, `SL-CONST-04`).
- Third-party slots are empty in every record, and district records were removed from the mirror
  before delivery - the feature shows two candidates and state-level rows only (`SL-SCOPE-04`,
  `SL-DEF-06`).
- **Forecast output is not subsequent reality.** The archive stops before any vote was counted.
  The publication describes what the model gave each candidate on 2020-11-03; it must contain no
  outcome, no result, and no statement that the forecast was right or wrong (`SL-CONST-01`).
- **No Electoral College arithmetic is available.** The package contains no electoral-vote counts
  and no national topline, polling, turnout or scenario files, so no electoral-vote total and no
  national win probability can be derived from it (`SL-DERIV-05`, `SL-CAVEAT-05`). The sums of the
  two state probability columns (Biden 27.9522, Trump 23.0478) count jurisdictions, not electoral
  votes, and must not be printed as a score (`SL-DERIV-05`).

## 3. Verified claim set {#Sec-3}

Load-bearing facts selected for the feature. All values are read directly from the frozen CSV; the
exact figures live in `forecast_snapshot.csv`.

| Fact | Value in the snapshot | Claim ID |
|---|---|---|
| Pennsylvania, the featured state | Biden 0.8431 / Trump 0.1569; margin -4.65 pts; 80% interval -10.65 to +1.35 | `SL-STATE-PA-01` |
| Pennsylvania as the likeliest decisive state | tipping 0.36475 (~36.5%), largest in the snapshot; about 2.5x Florida's | `SL-STATE-PA-02` |
| Pennsylvania voter power | VPI 8.484372, largest in the snapshot, over 2x Nevada's 3.946862 | `SL-STATE-PA-03` |
| Narrowest states | Ohio, +0.59 pts, the smallest absolute margin in the snapshot; Georgia second at -0.95 pts | `SL-STATE-OH-02`, `SL-STATE-GA-01` |
| Coin-flip band (40-60%) | Only Georgia (0.581525) and Ohio (0.453275) | `SL-DERIV-06` |
| Second-narrowest state | Georgia, margin -0.95 pts; Biden 0.581525; interval -7.16 to +5.27 | `SL-STATE-GA-01` |
| Decisive-vote map is concentrated | only six records reach a 5% tipping-point chance: PA 0.36475, FL 0.1430625, MI 0.07735, AZ 0.0640125, WI 0.0531375, NC 0.05175 | `SL-DERIV-10` |
| Margin interval is a supplied field | `margin_lo`/`margin_hi` cannot be rebuilt from the vote-share bounds in any record; bound gap 4.62 pts (D.C.) to 14.76 pts (Hawaii) | `SL-CAVEAT-06` |
| 80% level meaning | about one in ten modelled outcomes below the lower bound and one in ten above | `SL-DEF-07` |
| VPI is not a share | the 51 values sum to 37.0389539 and the index normalisation is undocumented; never add or percentage VPI | `SL-DERIV-09` |
| Second-likeliest decisive state | Florida, tipping 0.1430625; Biden 0.691; margin -2.46 pts | `SL-STATE-FL-01` |
| States the model separated clearly | Michigan 0.946825, Wisconsin 0.943575, Arizona 0.680225, North Carolina 0.639325, Nevada 0.8781 | `SL-STATE-MI-01`, `SL-STATE-WI-01`, `SL-STATE-AZ-01`, `SL-STATE-NC-01`, `SL-STATE-NV-01` |
| Extremes | Wyoming: Trump 0.998375, margin +34.73. District of Columbia: Biden 1.0, margin -85.86 | `SL-STATE-WY-01`, `SL-STATE-DC-01` |
| Intervals that span both candidates | 13 of 51 records: Alaska, Arizona, Florida, Georgia, Iowa, Montana, North Carolina, New Hampshire, Nevada, Ohio, Pennsylvania, South Carolina, Texas | `SL-DERIV-02` |
| Interval width is state-specific | from 8.19 pts (D.C.) to 29.45 pts (Hawaii) | `SL-DERIV-03` |
| Confidence and uncertainty in one row | Pennsylvania 84.3% Biden but interval spans both; South Carolina 90.0% Trump with a lower bound touching zero | `SL-DERIV-08`, `SL-STATE-SC-01` |
| Scale of the snapshot | 28 of 51 records lean Biden; 19 records sit between 5% and 95% for Biden | `SL-DERIV-01`, `SL-DERIV-07` |
| Also verified and available on request | Iowa +1.47 pts (`SL-STATE-IA-01`), Texas +1.52 pts (`SL-STATE-TX-01`), New Hampshire -10.62 pts (`SL-STATE-NH-01`), Maine -11.79 pts (`SL-STATE-ME-01`), the lopsided Biden states Vermont/Hawaii/Massachusetts/Maryland/New York/Delaware (`SL-STATE-VT-01`), Ohio's sub-55% Trump win (`SL-STATE-OH-01`), and Pennsylvania's conditional Electoral College values (`SL-STATE-PA-04`) | - |

## 4. Story spine and pivotal-state framing {#Sec-4}

Opening move: one state, two numbers. Show that a state forecast is a pair - a probability and a
margin - before any comparison (`SL-DEF-01`, `SL-DEF-02`) and state the sign convention in the
same breath: a negative margin is a forecast Biden lead, a positive margin is a forecast Trump
lead (`SL-DEF-02`).

Beat 1 - *the margin is not the whole answer*. Pennsylvania is the worked example: 84.3% is a
strong probability, yet the 80% interval runs from 10.65 points Biden to 1.35 points Trump, so the
interval itself does not exclude either candidate (`SL-STATE-PA-01`, `SL-DERIV-02`). Named
comparison: Wyoming's interval is nowhere near the Democratic side (`SL-STATE-WY-01`).

Beat 2 - *compare two states*. Any two rows work; the designed pair is Pennsylvania against
Georgia (wide probability, different interval) and against Wyoming (near-certain). Comparison is
of supplied fields only - never of recomputed margins (`SL-CAVEAT-01`).

Beat 3 - *which state decides it*. Introduce the tipping-point chance **before** using it: the
chance the state delivers the decisive vote in the Electoral College (`SL-DEF-04`). Pennsylvania
leads at 0.36475, Florida follows at 0.1430625, and the same two states lead the voter-power index,
where Pennsylvania scores 8.484372 (`SL-STATE-PA-02`, `SL-STATE-PA-03`, `SL-DEF-05`). Do not call
tipping a chance of winning a state, and do not present the 51 tipping values as shares that add to
100% - they sum to 0.984825 and the archive does not document the remainder (`SL-DERIV-04`).

Beat 4 - *why probability is not certainty*. Use the interval, not hindsight: 84.3% still leaves
15.7% for the other candidate (`SL-STATE-PA-01`), 13 states have intervals covering both outcomes
(`SL-DERIV-02`), and interval width differs by state (`SL-DERIV-03`). Stay inside the supplied
semantics - modelled probability over 40,000 simulations with an 80% interval (`SL-CONST-05`,
`SL-CAVEAT-03`).

Close - *what this snapshot did not say*. It gave no electoral-vote total and no national
probability, and it says nothing about what happened next (`SL-DERIV-05`, `SL-CONST-01`).

## 5. Claim selection: used and deliberately excluded {#Sec-5}

Included because they are directly readable from the snapshot, or are simple arithmetic over
supplied fields with the formula stated in the claim itself (`SL-DERIV-*`).

Excluded, with reasons:

- Electoral-vote totals, "X% chance to win the presidency", 270-to-win framing - requires electoral
  vote weights that are not in the package (`SL-DERIV-05`).
- National popular-vote, turnout, polling or scenario context - those files are not supplied
  (`SL-CAVEAT-05`).
- Any outcome, result, or right/wrong verdict - forbidden by the contract (`SL-CONST-01`).
- Third-party or "other candidate" series - those source fields are blank for all 51 records
  (`SL-SCOPE-04`); `voteshare_other` is populated but not part of the agreed candidate framing.
- Congressional-district probabilities - removed from the mirror; inventing them would break scope
  (`SL-DEF-06`).
- Re-derived margins, intervals or probabilities computed by the feature - the supplied fields are the
  citable values: the margin agrees with the vote-share difference only to rounding, and the margin
  interval cannot be rebuilt from the vote-share bounds in any record, with the bound gap running
  from 4.62 points (D.C.) to 14.76 points (Hawaii) (`SL-CAVEAT-01`, `SL-CAVEAT-06`, `SL-CONST-02`).
- Cross-state "rankings" of probabilities that differ only in low-order digits - published precision
  varies and differences below a tenth of a point are not meaningful (`SL-CAVEAT-04`).
- Claims that the tightest race is also the most decisive state - Ohio has the smallest absolute
  margin (+0.59 pts), Georgia the narrowest Biden-leaning one (-0.95 pts), and Pennsylvania the top
  tipping chance; narrowness and decisiveness are different measures (`SL-STATE-OH-02`,
  `SL-STATE-GA-01`, `SL-STATE-PA-02`).

## 6. Language and framing rules {#Sec-6}

Say this / not that, with the claim that supports the fact:

| Say | Do not say | Why |
|---|---|---|
| "The model gave Biden an 84.3% chance in Pennsylvania." (`SL-STATE-PA-01`) | "Biden will win Pennsylvania." | Probability is not a result; no outcome knowledge exists in the archive (`SL-CONST-01`). |
| "The forecast margin was 4.65 points toward Biden." (`SL-STATE-PA-01`) | "Biden led by 4.65%." | The field is a margin in percentage points, not a share (`SL-DEF-02`). |
| "The 80% interval ran from 10.65 points Biden to 1.35 points Trump." (`SL-STATE-PA-01`) | "The 95% confidence interval..." | Interval level is fixed at 80% (`SL-DEF-03`). |
| "Pennsylvania had the largest tipping-point chance: 36.5% - the chance the state casts the decisive Electoral College vote." (`SL-STATE-PA-02`, `SL-DEF-04`) | "Pennsylvania had the best chance of deciding the election" / "36.5% chance of being the winner" | Tipping is about the decisive vote, not about winning the state (`SL-DEF-04`). |
| "The snapshot still gave Trump a 15.7% chance in Pennsylvania." (`SL-STATE-PA-01`) | "A Trump win was essentially impossible." | An 84/16 split is a real tail; the interval covers both (`SL-DERIV-08`). |
| "In the final snapshot, before any votes were counted..." (`SL-SCOPE-01`, `SL-CONST-01`) | "After the votes were counted..." or any reference to later events | Forecast/reality boundary (`SL-CONST-01`). |
| "Wyoming was the most one-sided state: 99.8% Trump." (`SL-STATE-WY-01`) | "Wyoming was a safe Republican state in the results." | Describes the model output, not an election outcome (`SL-CONST-01`). |
| "Voter power was highest in Pennsylvania (8.48)." (`SL-STATE-PA-03`) | "A Pennsylvania voter was 8.48 times more likely to decide the election." | VPI is a relative likelihood index; do not restate it as an absolute multiple (`SL-DEF-05`). |
| "Thirteen states had intervals spanning both candidates." (`SL-DERIV-02`) | "Thirteen toss-up states." | Interval coverage is not the same as a 50/50 probability (`SL-DERIV-02`, `SL-DERIV-06`). |

Formatting rules: probabilities as percentages to one decimal (0.8431 -> 84.3%); margins in points
to two decimals with an explicit direction; always show the interval beside the probability; keep
the phrase "80% interval" wherever bounds appear and, if the tails explanation is used, cite
`SL-DEF-07`; label the snapshot date `2020-11-03` whenever a
number is presented; never label a displayed figure as a result (`SL-CONST-02`, `SL-DEF-03`).

## 7. Source-locator record and citation protocol {#Sec-7}

`source_ledger.csv` uses exactly the contract columns
`claim_id,claim,source_file,source_locator,support_type` (contract line 17). Conventions:

- **Claim IDs** are stable and prefixed by kind: `SL-PROV-*` provenance, `SL-SCOPE-*` frozen scope,
  `SL-DEF-*` field definitions, `SL-STATE-<ST>-*` single-record facts, `SL-DERIV-*` arithmetic over
  supplied fields, `SL-CAVEAT-*` data-quality limits, `SL-CONST-*` editorial constraints,
  `SL-AUD-*` audience and language decisions owned by this brief. IDs are never renumbered; a
  superseded claim keeps its ID and gains a new sibling.
- **Locator grammar** is `path#L<line>[:<field>]` for the CSV and the supplied documents, with `;`
  separating multiple locators and the first treated as primary; locators pointing at this brief
  use its section anchors instead, e.g. `story_brief.md#Sec-1`. Examples: `source/presidential_state_toplines_2020.csv#L41:margin`
  (Pennsylvania's forecast margin on data line 41) and
  `source/presidential_state_toplines_2020_README.md#L117-L119`.
- **Line anchors** are for the frozen file exactly as supplied. Snapshot rows occupy data lines
  2-52 (header is line 1), in the file's own order; the 2020-11-02 run starts at line 53. Useful
  anchors: Wyoming L2, Michigan L4, Georgia L15, Florida L16, D.C. L17, Pennsylvania L41, Ohio L44,
  Wisconsin L26, Arizona L23, North Carolina L46, Nevada L51, New Hampshire L50.
- **`support_type`** takes one of five values: `primary` (value read from a named source field),
  `documentation` (definition or transformation stated in a supplied README or the contract),
  `derived` (arithmetic over supplied fields, formula stated in the claim), `constraint` (production
  or editorial rule the feature must obey), `editorial_brief` (decision owned by this brief).
- **Citation rule for the newsroom**: every substantive sentence in `editorial_copy.md` and every
  explanatory annotation in the HTML carries at least one `claim_id`, in square brackets, e.g.
  "Pennsylvania's 80% interval still reached into Trump territory [SL-STATE-PA-01]."
- **Provenance claims**: `SL-PROV-01` (file identity and SHA-256, which anchors every line number in this
  ledger), `SL-PROV-02` (mirror transformations), `SL-PROV-03` (documented origin URLs), `SL-PROV-04`
  (harvester is provenance-only and must not be run). `SL-CONST-06` fixes the source-to-display field
  mapping rule for renamed columns.
- **Change control**: if a desired sentence has no supporting claim, request a new claim ID rather
  than restating a number. Sources must never be cited that are not in the local package, and the
  locator line numbers are valid only for the frozen file whose SHA-256 is recorded in
  `SL-PROV-01`; if the file changes, the ledger is regenerated.

## 8. Known limitations and data-quality flags {#Sec-8}

- Margin fields agree with the vote-share difference to within rounding - largest gap 1.1e-5 point
  (Arizona), none above 0.01 point - but the supplied margin interval cannot be rebuilt from the
  vote-share bounds in any of the 51 records: the bound gap runs from 4.62 points (D.C.) to 14.76
  points (Hawaii) at the bounds, and in Hawaii the two intervals also differ in width (29.45 vs 0.03
  points). Display the supplied margin and interval fields; never derive either (`SL-CAVEAT-01`,
  `SL-CAVEAT-06`).
- The 80% level may be explained in the conventional way - about one in ten modelled outcomes below
  the lower bound and one in ten above it - but tail shares must never be presented as counts read
  from the snapshot (`SL-DEF-07`).
- Four rows (Delaware, Arkansas, West Virginia, Oklahoma) store probabilities in scientific
  notation such as `5e-05`; parsers must read them as floats (`SL-CAVEAT-02`).
- Published precision is uneven, so low-order probability differences are noise (`SL-CAVEAT-04`).
- One blank conditional value exists in the snapshot: D.C.'s `win_ec_if_win_state_incumbent`
  (`SL-STATE-DC-01`); any conditional-value view must handle the blank rather than show zero.
- Tipping values sum to 0.984825, not 1; describe tipping as a per-state chance, never as a
  partition of all simulations (`SL-DERIV-04`).
- Five states have both tipping and VPI exactly 0.0 (Wyoming, Kansas, Idaho, Nebraska, D.C.), and
  every third-party field is empty (`SL-SCOPE-04`, `SL-DERIV-04`).
- The package is a mirror with renamed fields, coded model values and FIPS geography; treat the
  mirror's own README as the field authority (`SL-CAVEAT-05`).

## 9. Handoff obligations {#Sec-9}

- **Editors** - every sentence of `editorial_copy.md` cites at least one `SL-*` ID; use the say/do
  table in section 6; add no fact that is not in this ledger (`SL-CONST-03`). Request new IDs for
  new numbers.
- **Web and Digital Interface Designers** - bind interval display to `margin_lo`/`margin_hi` and
  label it 80% (`SL-DEF-03`); the tipping tooltip must use the decisive-vote wording (`SL-DEF-04`);
  no electoral-vote visualisation can be built from this package (`SL-DERIV-05`).
- **Web Developers** - every displayed number resolves to `forecast_snapshot.csv` and no metric is
  defined in the HTML; no third-party series; keep the snapshot label visible (`SL-CONST-02`,
  `SL-SCOPE-04`, `SL-SCOPE-05`).
- **Data Scientists** - retain the named source fields and their sign conventions, keep
  `us_state_fips`, handle scientific notation, keep blank conditionals blank, and write an
  unambiguous `snapshot_status` for the 2020-11-03 filter (`SL-DEF-02`, `SL-CAVEAT-02`,
  `SL-STATE-DC-01`).
- **Statisticians** - confirm the interval level, the simulation count and the tipping/VPI
  semantics against sections 2 and 3 before the copy is frozen; any new statistic needs a new
  ledger claim (`SL-DEF-03`, `SL-DEF-04`, `SL-DEF-05`, `SL-CAVEAT-03`).
- **Open channel** - News Analysts own new and amended claim IDs; send the sentence and the desired
  number and the ledger will be extended rather than edited in place.
