---
idea: 110-03_recovery-overshoot-graded-rise
brief: 110_rising-agitated-fast-recovery-continues
data-instruments: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, agitated market, a sharp fall within the last few days, then the close back above its level from before that fall -> adapted: a regime rule requires the largest one-day fall of the last 5 days to be at least 2 usual moves and the close to be above every close of the 5 days before it, so the close stands above the level from before the fall day; "has gone back above" becomes "while it closes above"; the market regime is added by code.
- Comparison: the close against the pre-fall level, with a larger gap giving a larger rise -> kept: the forecast is graded by the close's percent distance above the prior 5-day closing high.
- Outcome: the coin rises over the next 5 days, more the further the close stands above -> kept: the bet is held 5 bars and judged on the 5-day return against the coin's drift.
- Verdict transfer: yes: the test measures the idea's own event and grading, inside its regime, over its 5-day horizon.
Forecast: The forecast is nonzero only on bars the detector puts in the "trending" slot. That needs two things: the largest one-day fall of the last 5 bars is at least 2 standard deviations of the 20-day returns, and the close is above the highest of the prior 5 closes. The code's regime vetoes also require a rising, agitated market. On those bars the forecast is the close's percent distance above the prior 5-day closing high, standardised over 60 bars (about 10 at a typical size) and clipped at 0, so it is long only. The forecast is near 0 when the close is just at the old level and grows linearly the further above it the close stands. Outside the situation it is 0.
Config: 110-03_recovery-overshoot-graded-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: For each case (a long bet: the forecast rises by at least 2 points, read once per 5-bar grid cell), take the coin's 5-day return from the signal bar's close minus the coin's mean 5-day return over all its windows. Its mean and t are computed with the cases of one day pooled.
- Supporting check: Across cases, the slope of that excess return on the forecast at the signal bar is positive.
- Confirm: The mean excess 5-day return is positive with t ≥ 2, and the slope is positive.
- Reject: The mean excess 5-day return is negative with t ≤ -2.
- Inconclusive: Anything else, including t between -2 and 2, or t ≥ 2 with a slope that is not positive. A verdict needs at least 30 distinct days with cases.
