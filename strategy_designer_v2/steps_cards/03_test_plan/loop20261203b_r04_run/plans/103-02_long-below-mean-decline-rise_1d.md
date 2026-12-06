---
idea: 103-02_long-below-mean-decline-rise
brief: 103_falling-agitated-stretch-age-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: ea0cac3a7894
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market, with the count of days in a row the close has stayed below its 200-day mean -> kept: the header's regime gates it, and the count is MovingAverageAgeComponent(200), capped at 365 days, a cap reached by rare stretches only.
- Comparison: the more days in a row below the mean, the larger the rise -> kept: the long position grows with the run's length inside the regime.
- Outcome: the coin rises over the next 5 days -> kept: the horizon is 5 bars on daily bars.
- Verdict transfer: yes: the forecast is the run's age inside the named regime, held 5 days, so a rise that grows with it confirms the idea and a fall that grows with it rejects it.
Forecast: One component, MovingAverageAgeComponent(period 200, max_bars 365). It reads -n while the close has been below its 200-day SMA for the last n days. The steps are: - standardise it against its own past 500 values (min_periods 120); - negate it, so a longer run below the mean gives a larger positive value; - clip it at 0, so the book is long only. Inside the falling, agitated regime the run is at least 20 days, so the forecast is always positive there. It grows in proportion to the run's age, from small at about 20 days to the cap of 20 for the oldest stretches. Outside the regime, the regime code keeps the book flat.
Config: 103-02_long-below-mean-decline-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use the bars where the forecast is positive, on the non-overlapping 5-bar grid of each window. For each case, take the coin's 5-day return minus the coin's mean 5-day return over all its windows (holding). Fit the slope of that excess return on the forecast at the case's bar, all coins pooled, and report its t with the number of cases.
- Supporting check: none
- Confirm: The slope is positive with t >= 2: excess 5-day returns rise with the age of the run below the mean.
- Reject: The slope is negative with t <= -2: older stretches are followed by smaller rises, or by larger falls.
- Inconclusive: A slope with -2 < t < 2 is inconclusive, as is any result from fewer than 40 independent 5-bar cases (at least 15 distinct dates).
