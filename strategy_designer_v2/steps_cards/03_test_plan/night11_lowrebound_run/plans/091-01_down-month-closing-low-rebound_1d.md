---
idea: 091-01_down-month-closing-low-rebound
brief: 091_monthly-closing-low-rebound
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
---
Fidelity:
- Situation: a coin whose 30-day return is negative, closing near its 30-day closing low -> adapted: the negative 30-day return is a regime, and inside it nearness to the low is graded by proximity.
- Comparison: rise largest at a new 30-day closing low, smaller further above it -> kept: the proximity is highest (1) at a new low and falls as the close sits further above it.
- Outcome: price rises over the next 5 days -> kept: long only, held 5 bars.
- Verdict transfer: yes: the test measures the same condition, nearness and 5-day rise, and only makes the nearness graded.
Forecast: The regime detector computes the 30-day percent return (PriceEvolutionComponent, period 30, sf 1). When it is below 0, the bar is in `mean_reversion`; otherwise it is in `unknown`, which is flat. Inside the regime, the forecast is DistanceFromHigh with extreme "low", period 30, closes, the current bar included, form "proximity", power 1. That is 1/(1+D), where D is the percent distance of the close above the lowest close of the last 30 days. It equals 1 on a new 30-day closing low and shrinks smoothly as the close sits higher. The value is standardised over its past 60 values (target 10, cap 20). The forecast is always positive (long only): largest at a new closing low, smaller the further the close is above it, and zero whenever the 30-day return is not negative.
Config: 091-01_down-month-closing-low-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 5 bars
- Main measure: On the non-overlapping 5-bar grid of each window, take the cases where the regime is `mean_reversion`. For each case, compute the coin's 5-day return minus its mean 5-day return over all windows (holding the coin). Regress this excess return on the bar's forecast, with the slope's t computed with cases of the same day summed together. Costs are not included.
- Supporting check: Compare in-regime grid cases where `low_prox.last_history_value` equals 1 (a new 30-day closing low) with the other in-regime cases. The new-low cases' mean excess 5-day return minus the others' must be above 0.
- Confirm: The slope is positive with t ≥ 2, and the supporting check's difference is above 0.
- Reject: The slope is negative with t ≤ -2 (higher forecasts are followed by lower excess returns).
- Inconclusive: Any slope with t between -2 and 2 is inconclusive. A positive slope with t ≥ 2 whose new-low difference is not above 0 is also inconclusive. The test needs at least 150 in-regime grid cases, of which at least 20 are new-low cases; with fewer, it is inconclusive.
