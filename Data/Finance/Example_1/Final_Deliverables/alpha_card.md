# Alpha Card: Short-Term Reversal Strategy

## Alpha Expression
```
rank(-ts_delta(close, 5))
```

## Configuration
- **Universe**: US_LIQUID_2000
- **Delay**: 1 day
- **Neutralization**: Exchange
- **Decay**: 3 days
- **Truncation**: 0.01

## Performance Summary (Validation Period: 2020-01-01 to 2020-12-31)

### Overall Score
- **Final Score**: 88.74/100
- **Fitness**: 2.41 = Sharpe × √(|Return|/max(Turnover, 0.125))

### Component Scores
- **Fitness Score**: 100.0% (weight: 0.60)
- **Stability Score**: 100.0% (weight: 0.20)
- **Subuniverse Score**: 100.0% (weight: 0.15)
- **Coverage Score**: 90.1% (weight: 0.05)

### Risk-Adjusted Returns
- **Sharpe Ratio**: 2.28
- **Annualized Return**: 30.39%
- **Annualized Volatility**: 11.97%
- **Turnover**: 27.1%
- **Maximum Drawdown**: 5.5%

### Predictive Power
- **Mean Rank IC**: 0.0103
- **Positive IC Rate**: 52.0%
- **Coverage**: 98.0%

### Stability Metrics
- **Median Monthly Sharpe**: 1.06
- **Minimum Exchange Sharpe**: 1.67

### Penalties
- **Drawdown Penalty**: 1.00 (no penalty)
- **Baseline Penalty**: 0.892 (10.8% reduction due to correlation with reversal_5d baseline)
- **Max Baseline Correlation**: 0.724 (with reversal_5d)

### Risk Gate Status
✓ All risk gates passed:
- Coverage ≥ 90%: PASS (98.0%)
- Turnover ≤ 150%: PASS (27.1%)
- Maximum Drawdown < 35%: PASS (5.5%)

## Baseline Self-Correlation Analysis
The alpha shows moderate correlation with the documented reversal_5d baseline:

| Baseline | Correlation |
|----------|-------------|
| reversal_5d | 0.724 |
| liquidity_volume | 0.653 |
| momentum_20d | -0.567 |
| volatility_20d | -0.501 |
| liquidity_static | -0.377 |

Maximum absolute correlation of 0.724 (with reversal_5d) triggers a baseline penalty. The penalty factor of 0.892 reflects the linear fade from 1.0 at |r|=0.70 to 0.10 at |r|=0.90, calculated as: 1.0 - (|0.724| - 0.70) / (0.90 - 0.70) * 0.90 = 0.892.

## Point-in-Time Controls
- **Training Cutoff**: 2019-12-31
- **Validation Cutoff**: 2020-12-31
- **SEC available_date**: Respected for all fundamental fields
- **Evaluator-Only Period**: 2021-01-04 to 2026-08-26 (no performance claims made)

## Known Limitations
- **Survivorship Bias**: The US_LIQUID_2000 universe contains a documented survivorship limitation. Assets that delisted or fell out of the liquid universe during the evaluation period may not be fully represented.
- **Universe Constraint**: Strategy is specifically designed for the US_LIQUID_2000 universe and may not generalize to other markets or universe definitions.
- **Baseline Correlation**: The 0.724 correlation with the reversal_5d baseline indicates the alpha captures a similar mean-reversion effect. While construction differences (exchange neutralization, 3-day decay) provide some differentiation, the signal overlaps substantially with a documented trivial baseline.

## Strategy Rationale
This alpha captures short-term mean reversion effects in liquid US equities. The 5-day price change is inverted and ranked within each exchange, targeting stocks that have recently declined relative to their exchange peers. Exchange neutralization controls for broad market movements, while the 3-day decay and 1% truncation provide portfolio stability and risk management.

## Comparison to Documented Baseline
The reversal_5d baseline is defined as `rank(-ts_delta(close, 5))` with no neutralization and default decay. This alpha applies the same core signal but adds:
- Exchange neutralization (removes market/exchange-level effects)
- 3-day decay (faster position turnover)
- 1% truncation (tighter concentration limit)

These construction differences reduce but do not eliminate the correlation with the baseline, resulting in an 10.8% score penalty.
