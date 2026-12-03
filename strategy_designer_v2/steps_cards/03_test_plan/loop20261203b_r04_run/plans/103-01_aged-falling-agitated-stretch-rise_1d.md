---
idea: 103-01_aged-falling-agitated-stretch-rise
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
- Situation: a coin in a falling, agitated stretch, and how many days it has lasted -> kept: the regime holds the stretch, and inside it the forecast is the stretch's age (days below the 200-day mean and above the swing median, whichever run is shorter).
- Comparison: older stretches against younger ones ("the more days, the larger") -> kept: the position grows linearly with the stretch's age.
- Outcome: the coin rises more over the next 5 days -> kept: horizon of 5 daily bars, long only.
- Verdict transfer: yes: the config's age is the same 200-day-mean and 90-day-swing stretch the regime uses, so the test grades exactly the idea's quantity.
Forecast: The forecast uses one component, BelowAverageAgitatedAgeComponent, with period 200, vol_period 90, lookback_period 365, max_bars 365 and offset 19. Its raw value is the number of consecutive days the close has been below its 200-day SMA and the 90-day swing has been above its past-year median, whichever run is shorter, minus 19. It is 1 on the first day the regime counts (a 20-day stretch) and rises by 1 each further day. It is standardised over its past 365 values (min_periods 91), so a stretch of usual age reads about 10. It is clipped at 0, so the strategy is long only. The added regime keeps the book flat outside the falling, agitated regime. Inside the regime the forecast is positive and grows steadily with the stretch's age: a fresh stretch holds a small position and an old one a large one. It is never negative.
Config: 103-01_aged-falling-agitated-stretch-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use bars inside the regime with a non-zero forecast, on each window's non-overlapping 5-bar grid. Take the coin's 5-bar return minus its mean 5-bar return over all windows (holding the coin). Measure the t of the slope of that excess return on the forecast (post_pipeline_value), with each day's cases taken together.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2, on at least 40 grid cases falling on at least 20 distinct days. Older stretches then earn more above holding than younger ones.
- Reject: The slope is negative with t ≤ -2, on the same minimum of cases. Older stretches then earn less than younger ones.
- Inconclusive: A slope t between -2 and 2, or fewer than 40 grid cases or 20 distinct days.
