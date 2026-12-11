---
idea: 123-04_lower-highs-two-week-fall
brief: 123_lower-highs-spread-the-decline
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a run of consecutive lower daily highs in a falling, agitated market -> kept: the length of the run of lower highs ending at the bar; the falling agitated regime is a condition added by the regime line.
- Comparison: longer runs against shorter runs, and against other days of the same market -> kept: the short position grows with the run's length and is zero on regime days with no run.
- Outcome: the coin falls over the next 14 days, more after longer runs -> kept: each bet is held 14 daily bars and judged on the 14-bar return.
- Verdict transfer: yes: the forecast is the run length itself, inside the named regime, held over the named horizon, so a result on it is a result on the idea.
Forecast: The forecast counts the consecutive daily bars, up to and including the current bar, whose high was below the previous bar's high (`UpCloseStreakLengthComponent`, side "down", source "high", lag 0, max_bars 30). It is standardised over its past 60 values, so an average run reads about 10, capped at 20, and then negated. The forecast is therefore 0 on any bar whose high is not lower than the day before. It is negative (short) during a run of lower highs, and grows more negative with each further lower high. It is never positive, which matches the short-only brief. The regime line keeps the book flat outside falling agitated bars.
Config: 123-04_lower-highs-two-week-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 14 bars
- Main measure: The sample is the non-overlapping 14-bar grid of each window, on bars in the falling agitated regime (from the record's regime columns). On it, take the least-squares slope of the coin's 14-bar forward return, minus its normal 14-bar drift over all windows, on the forecast. Report its t, with cases on the same day summed into one.
- Supporting check: On grid bars with a forecast below 0, the mean of the return from bar t+1 to t+14, minus drift, weighted by the size of the forecast, must be below 0. This shows the decline is not all on the next day.
- Confirm: The slope is positive with t ≥ 2: a more negative forecast is followed by a lower excess 14-bar return. The supporting check must also pass.
- Reject: The slope is negative with t ≤ -2: longer runs of lower highs are followed by higher excess returns.
- Inconclusive: Any slope with t between -2 and 2 is inconclusive. A confirming slope whose supporting check fails is also inconclusive. At least 30 grid cases with a forecast below 0, on at least 30 distinct days, are needed; with fewer, the result is inconclusive.
