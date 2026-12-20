---
idea: 134-02_large-down-day-next-rise
brief: 134_two-sided-shock-next-day-premium
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6a88efaa337f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the last day's fall, measured against the coin's 20-day standard deviation of daily returns -> adapted: the fall in usual moves, graded; zero on up and flat days; "large" kept as a graded dead zone, not a threshold.
- Comparison: the coin's usual drift, as stated in the brief -> kept: each next-day return is measured against the coin's mean daily return over all windows.
- Outcome: the coin rises over the next day, more the deeper the fall -> kept: long for one bar, sized by the depth of the fall.
- Verdict transfer: yes: the forecast is the idea's own fall-depth measure, and gains that grow with it confirm the idea, while losses beyond drift reject it.
Forecast: Bar t's one-day return divided by the standard deviation of the last 20 daily returns (VolatilityScaledReturnComponent, period 1, vol_period 20). This is then sign-flipped and clipped at 0, so the forecast is positive only after a down day and is exactly 0 on up and flat days. It is standardised over its past 60 values and passed through signed_power with exponent 2, so small falls give a near-zero long and deep falls a large one. The forecast is long only and grows with the square of the fall's depth in usual moves.
Config: 134-02_large-down-day-next-rise_1d_config.json
Criterion:
- Horizon: 1 bar
- Main measure: On every bar with a forecast above 0, take the position held times (the next-day return minus the coin's mean daily return over all windows). The measure is the mean of this excess gain. Its t is computed with the cases of one day summed together.
- Supporting check: Split the cases into the top and bottom thirds of forecast size. The mean next-day excess return of the top third must be greater than that of the bottom third (Welch t, top minus bottom).
- Confirm: The main measure has t ≥ 2 and the supporting check's difference is positive.
- Reject: The main measure has t ≤ -2.
- Inconclusive: A main-measure t between -2 and 2, or t ≥ 2 with a top-minus-bottom difference that is not positive. At least 300 down-day cases are required across all coins and windows; with fewer, the result is inconclusive.
