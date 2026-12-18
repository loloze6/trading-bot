---
idea: 133-03_sustained-long-carry-precedes-decline
brief: 133_crowded-funding-positioning-unwinds
data-instruments: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: funding paid by perpetual longs, totalled over the last 7 days -> kept: the 7-day mean of the bars' funding, which is the 7-day total divided by 7.
- Comparison: against the coin's usual 7-day total over the past 90 days -> kept: the latest 7-day reading divided by the mean size of its 90 prior readings, centred at that usual level.
- Outcome: the more above usual, the more the price falls over the next 5 days -> kept: a graded short, held 5 bars, judged against the coin's own 5-day drift.
- Verdict transfer: yes: the forecast is the idea's own ratio and horizon, so a graded link between it and the next 5 days' excess return confirms or rejects the idea itself.
Forecast: The first indicator is FundingRateComponent with period 7: minus the mean daily funding of the last 7 days, in bp. `standardise` (window 90, min_periods 22) divides it by its mean absolute value over the 90 prior days and multiplies by 10. While funding stays positive this reads -10 × (7-day total / usual 7-day total). The second component is a constant +10 (BuyAndHoldStrategy, standardised), with equal weight. The forecast is (standardised funding + 10) / 2: - it is 0 when the 7-day total equals its usual level; - it is negative (short) when the total is above usual, -5 at twice usual; - it is positive (long) when the total is below usual, larger when funding turns negative, up to +15; - its size grows linearly with the gap from usual. There is no regime: the idea is a steady relation and applies on every bar.
Config: 133-03_sustained-long-carry-precedes-decline_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: On each window's non-overlapping 5-bar grid, the slope of the coin's 5-bar forward return minus its mean 5-bar return (all windows) on the forecast at the grid bar, all coins pooled. The t is computed with cases on the same day taken together.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2: higher forecasts, meaning funding further below usual, are followed by better excess 5-day returns.
- Reject: The slope is negative with t ≤ -2: funding above usual is followed by better excess returns, so positioning persists.
- Inconclusive: Any t between -2 and +2 is inconclusive, including a slope near zero. At least 300 non-overlapping cases with a non-zero forecast are needed, spread over at least 100 distinct days; fewer than that is inconclusive.
