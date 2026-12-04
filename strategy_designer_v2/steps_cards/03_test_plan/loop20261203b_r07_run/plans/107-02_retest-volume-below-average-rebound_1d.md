---
idea: 107-02_retest-volume-below-average-rebound
brief: 107_choppy-agitated-light-volume-retest
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 85ae75332ca5
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in choppy agitated chop, a close back in the area of the past 30 days' heavy-volume low, not well below it -> kept: a detector rule holds the position only while the close is within 2% of the prior 30-day low and that low's day traded at least 1.5 times its prior 20-day mean volume (convention levels); code adds the choppy agitated regime
- Comparison: the retest day's volume against the coin's average daily volume over the past 20 days, lighter meaning larger -> kept: the log of today's volume over the prior 20-day mean, negated and clipped at 0, sets the size
- Outcome: price rises over the next 5 days -> kept: long only, held 5 bars
- Verdict transfer: yes: each part is measured as stated, so a confirm or reject here is one for the idea.
Forecast: The position exists only on bars inside the situation. Those are bars where the close is between 2% below and 2% above the lowest low of the prior 30 bars, and that low's bar traded at least 1.5 times the mean volume of the 20 bars before it. Code also requires a choppy agitated regime. On those bars the forecast is long and graded by lightness. The input is ln(today's volume / mean volume of the prior 20 bars). It is standardised over 60 bars and negated, so a lighter day is larger. It is clipped at 0, so a day at or above usual volume gives 0. Size grows continuously as the day gets lighter, up to the cap. On every other bar the forecast is 0.
Config: 107-02_retest-volume-below-average-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the bets (forecast rises of at least 2 points), one per 5-bar grid cell. For each case, take the coin's 5-day return from the signal close minus its mean 5-day return over all windows (holding the coin). Measure the mean of this excess with its t, clustering cases by day.
- Supporting check: Among the cases, the mean excess return of those whose forecast is above the cases' median is higher than that of those below it (difference > 0).
- Confirm: Mean excess 5-day return > 0 with t ≥ 2, and the supporting check passes.
- Reject: Mean excess 5-day return < 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with the supporting check failing. Also inconclusive with fewer than 20 cases (on at least 20 distinct days).
