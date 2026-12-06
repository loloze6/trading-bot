---
idea: 096-01_close-near-mean-from-below
brief: 096_calm-downtrend-average-retest-fades
data-instruments: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, calm market with the close below its own 200-day mean -> kept: the code adds the regime, and the distance from the 200-day SMA is measured inside it (it is always below there).
- Comparison: the closer the close sits below the mean, against farther below -> kept: the short grows linearly as the standardised distance below the SMA200 shrinks.
- Outcome: the coin falls more over the next 5 days -> kept: a 5-bar horizon on daily bars, short only.
- Verdict transfer: yes: the forecast's size is the idea's closeness inside the idea's regime, judged on the 5-day fall, so either verdict carries over.
Forecast: Two components are combined inside the falling-calm regime. The first is the percent distance of the close from its 200-day SMA. It is standardised over 200 bars and negated, so it gives x from 0 to 20: 0 at the mean, about 10 at its usual distance, and 20 at twice the usual distance or more. The second is the constant offset, standardised and negated to -10, at weight 2. The forecast is (x - 20) / 3. It is about -6.7 with the close at the mean, about -3.3 at the usual distance, and 0 at twice the usual distance or more. The short is graded and grows the closer the close sits to the mean. The forecast is never positive, so the book is short only. Outside the regime the book is flat, which the code adds.
Config: 096-01_close-near-mean-from-below_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the in-regime bars with a forecast below 0, taken on each window's 5-bar grid (positions 0, 5, 10, ...). The cases are split at the median of the absolute forecast. The measure is the mean 5-bar forward return of the stronger half (closer to the mean) minus that of the weaker half (farther below), with Welch's t.
- Supporting check: The stronger half's mean 5-bar return, minus the coin's normal 5-bar drift (holding over all windows), is below 0.
- Confirm: The difference (stronger minus weaker) has t ≤ -2, and the supporting check passes.
- Reject: The difference has t ≥ +2, meaning closes nearer the mean fall less or rise more.
- Inconclusive: Any t between -2 and +2, or t ≤ -2 with the check failing. At least 60 grid cases (30 per half) on at least 3 coins are needed; with fewer, the result is inconclusive.
