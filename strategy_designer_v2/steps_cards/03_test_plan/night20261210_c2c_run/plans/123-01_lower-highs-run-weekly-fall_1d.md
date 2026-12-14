---
idea: 123-01_lower-highs-run-weekly-fall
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
- Situation: in a falling, agitated market, the number of days in a row the daily high was below the day before -> kept: the regime is added by code, and the run is counted by `UpCloseStreakLengthComponent` (side "down", source "high")
- Comparison: longer runs against shorter ones, and against other days of the same market -> kept: the forecast is graded by run length and judged against holding the coin on the regime's days
- Outcome: the coin falls over the next 7 days, more the longer the run, and not only on the next day -> kept: short, held 7 bars
- Verdict transfer: yes: the config shorts in proportion to the run of lower highs, only in falling agitated bars, over 7 days, which is exactly the idea's claim
Forecast: The run of consecutive lower daily highs ending today (`UpCloseStreakLengthComponent`, side "down", source "high", base "none", max_bars 30) is standardised over its past 60 values and negated. The forecast is 0 when today's high is not below yesterday's. It is negative and grows in size with each further lower high, so it is short only. It applies only inside the falling agitated regime, which code adds.
Config: 123-01_lower-highs-run-weekly-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: - Setting: bars in the falling agitated regime, on the 7-bar non-overlapping grid of each window. - Response: the coin's 7-bar forward return minus the coin's mean 7-bar return over all windows (holding). - Predictor: the run length (`debug_info.components.lower_highs_run.last_history_value`). - Estimate: the least-squares slope of the response on the predictor and its t, all coins pooled.
- Supporting check: On the same cases, the slope of the excess return from close[t+1] to close[t+7] on the run length is below 0. This shows that the decline does not all come on the next day.
- Confirm: The main slope is negative with t ≤ -2, and the supporting check's slope is below 0.
- Reject: The main slope is positive with t ≥ +2, meaning longer runs of lower highs are followed by more rise than holding.
- Inconclusive: - Any main t between -2 and +2. - A confirming main slope whose supporting check fails. - Fewer than 100 grid cases in the regime. - Fewer than 30 cases with a run of 2 or more.
