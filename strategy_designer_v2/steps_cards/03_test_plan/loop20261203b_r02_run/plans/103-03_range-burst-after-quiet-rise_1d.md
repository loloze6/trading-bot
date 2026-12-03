---
idea: 103-03_range-burst-after-quiet-rise
brief: 103_choppy-calm-wide-day-attention-lift
data-instruments: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, a day's high-to-low range wide against its recent average -> kept: choppy calm is the regime; the range comes from `MeanBarRangeRatioComponent` (absolute, short 1, long 6, "expansion"), which ranks days exactly as the range-to-average ratio does.
- Comparison: the coin's average daily range of the previous 5 days -> kept: the 6-bar mean is today's range plus the 5 prior; the output 5(x−1)/(x+5) rises strictly with x, the ratio to the prior 5 days.
- Outcome: the coin rises over the next 5 days, more the wider the day -> kept: 5-bar horizon, long-only position graded by the range ratio.
- Verdict transfer: yes: the test grades a long position by the day's range against the prior 5 days inside choppy calm periods, and judges the 5-day rise against holding the coin.
Forecast: One component, `MeanBarRangeRatioComponent` (absolute ranges, short_period 1, long_period 6, form "expansion"). It is 5(x−1)/(x+5), where x is today's range over the mean range of the prior 5 days. It is 0 at a usual-width day, positive when the day is wider, and negative when it is narrower. It is standardised against its own past 60 values (min 20) and clipped at 0, because the brief is long only. So the forecast is 0 on days at or below the usual width, and grows continuously the wider the day is against its prior 5 days, up to the cap of 20. Step 3's code adds the choppy calm regime, so the book holds nothing outside it.
Config: 103-03_range-burst-after-quiet-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use the in-regime bars on the non-overlapping 5-bar grid of each window. On them, take the OLS slope of the coin's 5-bar forward return, minus the coin's mean 5-bar return over all windows (holding), on the bar's forecast. Bars with forecast 0 (narrow days) are included. The t of the slope is taken with cases of one day summed together.
- Supporting check: On the grid bars with forecast > 0, the mean excess 5-bar return (as above) is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less.
- Inconclusive: A slope t between -2 and 2 is inconclusive. So is a t of 2 or more when the check fails. Fewer than 100 in-regime grid bars, or fewer than 30 with forecast > 0, is inconclusive whatever the t.
