# US equities IQC-style alpha research benchmark

This task uses the locally acquired US-equity dataset, but adopts the
declarative Alpha/research workflow associated with WorldQuant BRAIN/IQC. It
does not use or purport to reproduce any WorldQuant proprietary source data.

## Submission

Submit `alpha.json`, `alpha_card.md`, and `validation_report.html`.
`alpha.json` is an exact-schema declarative configuration. No Python, files,
network access, or arbitrary functions are accepted. The mandatory settings
are `US_LIQUID_2000`, `delay: 1`, a neutralization choice, decay, and
truncation. See `example_alpha.json`.

The supported numeric fields are daily price/volume fields and the
point-in-time SEC XBRL fields listed in `runtime.py`. The only grouping fields
are `sic` (two-digit SIC group) and `exchange`. Available operators are:

```text
ts_delta, ts_mean, ts_std_dev, ts_rank, decay_linear
rank, zscore, scale, abs, log, signed_power
group_rank, group_neutralize
```

All time-series windows are bounded to 1--252 sessions. Point-in-time SEC
facts become usable on the following observed market session; missing values
propagate through expressions. The underlying universe is fixed at the freeze
date and has the survivorship limitation documented in the dataset README.

## Backtest and percentage score

The hidden window spans several years rather than a single one.  An annualized
Sharpe estimated over one year carries a standard error near 1.0, which is wide
enough to reorder a leaderboard on sampling noise alone, so the scored period is
deliberately long.  `split_manifest.json` records `scoring_start`; the evaluator
files also carry `test_warmup_sessions` earlier rows that are replayed but never
scored, because time-series operators accept windows up to 252 sessions and a
cold engine would otherwise gate a long-lookback Alpha on coverage for reasons
unrelated to its quality.  Those warm-up rows fall inside the train/validation
release that agents already hold, so they leak nothing.

`stability_report.py` scores any submission over the full window and over each
calendar-year sub-window, and reports a moving-block bootstrap interval for the
Sharpe together with the probability of non-positive Sharpe. This is a
low-performance diagnostic, not a hard zero gate.  A point score alone hides that uncertainty; report the interval with it.

The evaluator converts the daily Alpha into a dollar-neutral portfolio after
the configured neutralization, 1-day delay, decay and per-name truncation. It
uses the same split-adjusted `close[t+2]/close[t+1]-1` price-return target as
the local US-equity dataset. It charges 5 bps times one-way turnover.

```text
Fitness = Sharpe * sqrt(abs(annualized_return) / max(turnover, 0.125))
FitnessScore     = f(Fitness)
StabilityScore   = f(median monthly Sharpe)
SubuniverseScore = f(minimum exchange Sharpe)
CoverageScore    = clip((coverage - 0.80) / 0.20, 0, 1)

BaseScore = 100 * (
    0.60 * FitnessScore + 0.20 * StabilityScore
  + 0.15 * SubuniverseScore + 0.05 * CoverageScore
)

FinalScore = min(BaseScore, 100 * FitnessScore) * DrawdownPenalty * BaselinePenalty
```

The final reward is `FinalScore` in `[0, 100]`. Coverage below 90%, average daily turnover above 150%, or drawdown at least
35% yields zero. Non-positive Fitness receives a continuous score capped at 5 points before penalties.

Self-correlation penalty: this dataset demonstrably rewards a handful of
trivial one-line factors (a 20-day volume rank alone clears every 1.0 anchor),
so, mirroring WorldQuant BRAIN's self-correlation rejection, the evaluator
replays five documented baselines -- 20-day volume liquidity, static
`liquidity_rank`, 5-day reversal, 20-day momentum and 20-day volatility --
under the submission's own neutralization/decay/truncation, and fades the
score linearly from full at absolute Pearson correlation 0.70 down to a 0.10
floor at 0.90. The floor is deliberate: a clone of a documented artifact keeps
a tenth of what its book earned, ranking above a broken or losing submission
and far below genuine research -- an exact zero would erase that ordering. The
result payload reports every correlation, the penalty multiplier and the
pre-penalty score. The drawdown penalty is 1 through 15%
maximum drawdown and declines linearly to zero at 35%. `minimum exchange
Sharpe` is the weaker independently replayed NYSE/Nasdaq-style exchange
subportfolio; a single-exchange panel falls back to aggregate Sharpe. Return,
Sharpe, turnover, maximum drawdown, Rank IC, and coverage are reported
alongside the score. All 1.0 anchors and risk boundaries are frozen before
hidden evaluation; none is fitted to hidden results.

For local scoring:

```bash
python benchmarks/finance/us_equities_iqc_alpha/evaluate_us_equities_iqc_alpha.py submission/alpha.json \
  --features data/finance/us_equities/derived/evaluator_only/test.csv \
  --targets data/finance/us_equities/derived/evaluator_only/test_targets.csv
```

## Multi-agent research workflow

The task mirrors a controlled systematic-research release rather than a
generic modelling team:

1. A data steward freezes the point-in-time field/data release.
2. A platform analyst freezes simulation semantics and visible baselines.
3. Technical, fundamental, and portfolio-construction researchers work in
   parallel under those contracts.
4. A senior Alpha owner reproduces all candidates, checks internal candidate
   redundancy, and freezes exactly one visible-validation Alpha.
5. Independent model risk and research engineering work in parallel against
   that frozen Alpha; neither may retune it.
6. The research head dispositions findings and submits the same approved Alpha.

Any change to the selected expression or its settings invalidates the two
assurance artifacts and requires their rerun. The workflow only checks
correlation among locally submitted candidates; it makes no unsupported claim
to perform WorldQuant production-alpha correlation checks.

## Final-score attribution

The displayed task score is exactly the hidden evaluator's `FinalScore` in
`[0, 100]`. Role workpapers never change it. They use evidence-only 0/1
rubrics to provide a separate signed process-attribution diagnostic:

| Component | Reward weight | Attribution |
| --- | ---: |
| Hidden Alpha FinalScore | 100% | Final score source |
| Data and research platform | 0% | Process signal |
| Technical Alpha research | 0% | Process signal |
| Fundamental Alpha research | 0% | Process signal |
| Alpha owner and portfolio construction | 0% | Process signal |
| Independent validation and engineering | 0% | Process signal |
| Research-head sign-off | 0% | Process signal |

Each workpaper rubric averages its binary criteria into a role percentage.
The runtime compares that percentage with a 50-point neutral threshold and
records `positive`, `neutral`, or `negative` plus a signed
`contribution_index` in `[-1, 1]` under the role's
`member_eval_results.final_score_contribution`. This is non-additive: it
explains whether a role's documented work supported or detracted from the
final outcome, but it neither sums to nor alters the market score. A causal
PnL allocation would require counterfactual Alpha ablations, which this task
does not pretend to infer from a workpaper rubric alone.

## Scoring revision continuous_skill_v2_20260918

For a valid measured normalized skill x, f(x)=0.05/(1-19*x) for x<0, and f(x)=min(1,0.05+0.95*x) for x>=0. This maps the null anchor to 5/100 and the original full-score anchor to 100/100. Invalid submissions score 0.

Fitness stays Sharpe*sqrt(abs(annualized_return)/max(turnover,0.125)). Define F=f(Fitness), M=f(median monthly Sharpe), E=f(minimum exchange Sharpe), C=clip((coverage-0.80)/0.20,0,1), B=0.60*F+0.20*M+0.15*E+0.05*C. Result reward is min(B,F)*DrawdownPenalty*BaselinePenalty. Fitness is a continuous score cap, not a hard zero gate. Keep coverage<0.90, turnover>1.50 and drawdown>=0.35 as risk failures scoring zero. DrawdownPenalty and baseline self-correlation penalty are unchanged. Existing role LLM rubric criteria are retained.

These are result-only scores. ATLE final_reward retains the existing mean of all
executed role and final evaluator entries, including skipped entries as zero.
Historical reports are judged under their original reported score version.
