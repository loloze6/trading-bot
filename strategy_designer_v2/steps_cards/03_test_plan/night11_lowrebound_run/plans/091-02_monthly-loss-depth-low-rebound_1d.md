---
idea: 091-02_monthly-loss-depth-low-rebound
brief: 091_monthly-closing-low-rebound
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
---
Fidelity:
- Situation: close at or near the lowest close of the past 30 days -> kept: a regime whose rule is the close within 5 % of its 30-day closing low (no number given, so the common "within 5 % of the low" convention).
- Comparison: the more it has fallen over those 30 days -> kept: the forecast grows with the 30-day fall and is zero without a fall.
- Outcome: a larger rise over the next 5 days -> kept: 5-bar forward return against the coin's drift, long only.
- Verdict transfer: yes: the test measures whether, near the monthly closing low, deeper 30-day falls are followed by larger 5-day rises.
Forecast: The regime detector reads the close's distance above its lowest close of the last 30 bars, in percent (bar t included, so a new closing low reads 0). The idea is active only when that distance is 5 % or less; on every other bar the book is flat. Inside that regime the forecast is the 30-bar return in percent, standardised against its own past 60 values, then negated and clipped at 0. It is positive and grows with the depth of the 30-day fall. It is zero when the coin is not down over the 30 days, and it never goes below zero (long only).
Config: 091-02_monthly-loss-depth-low-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 5 bars
- Main measure: The cases are bars on a non-overlapping 5-bar grid per window where the regime is mean_reversion and the forecast is above 0. For each case, take the 5-bar forward return minus the coin's mean 5-bar return over all its windows, and regress it on the forecast. The measure is that slope's t, with cases from the same day summed into one.
- Supporting check: The mean excess 5-bar return over the cases (the unusual move) is above 0.
- Confirm: The slope's t is 2 or more, and the mean excess return is above 0.
- Reject: The slope's t is -2 or less.
- Inconclusive: Any slope t between -2 and 2, or a confirming slope with a mean excess return of 0 or less, is inconclusive. So are fewer than 30 independent cases, or cases falling on fewer than 30 distinct days.
