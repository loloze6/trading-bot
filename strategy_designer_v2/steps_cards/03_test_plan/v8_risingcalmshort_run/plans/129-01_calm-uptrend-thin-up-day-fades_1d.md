---
idea: 129-01_calm-uptrend-thin-up-day-fades
brief: 129_rising-calm-thin-volume-up-day-fades
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: an up day, in a rising calm market, on volume lighter than the coin's own 30-day average -> adapted: the up-and-thin day is a regime condition, and inside it the position is graded by how thin the volume is.
- Comparison: that day's volume against its own 30-day average volume -> kept
- Outcome: a fall over the next 5 days, larger the lighter the volume -> kept
- Verdict transfer: yes: the book is short only on thin up days in rising calm markets, sized by thinness and held 5 days, so its 5-day result tests exactly the claimed fall and its grading.
Forecast: The regime detector selects only bars that are both up days and thin-volume days. An up day is a 1-day close change above 0. A thin day has volume[t] below the mean of the prior 30 days' volume. The step-3 code adds rising calm on top of this. On every other bar the forecast is 0. Inside the regime there is one component: ln(volume[t] / mean of the prior 30 volumes). It is standardised over its own past 60 values, with no centring. In this regime the ratio is always below 1, so the log is negative and the forecast is short. It is near 0 when volume barely misses its average and grows more negative as the day's volume thins. It is capped at -20. Each bet is held 5 bars.
Config: 129-01_calm-uptrend-thin-up-day-fades_1d_config.json
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The coin's 5-bar return after each case's close, minus its normal 5-bar drift, taken in the short direction. A case is a bet: a fall of the forecast of at least 2 points, read once per non-overlapping 5-bar grid cell. Its mean is tested with t, with cases on the same day summed into one.
- Supporting check: Across cases, the slope of that short-direction excess return on |forecast| must be positive. This checks that thinner volume brings a larger fall.
- Confirm: The mean short-direction excess return is above 0 with t >= 2, and the slope on |forecast| is positive.
- Reject: The mean short-direction excess return is below 0 with t <= -2. This means thin up days are followed by a rise beyond the drift.
- Inconclusive: The idea is neither confirmed nor rejected if t is between -2 and 2, or if t >= 2 but the slope is not positive. A verdict needs at least 30 distinct days with cases across all coins and windows; fewer is inconclusive.
