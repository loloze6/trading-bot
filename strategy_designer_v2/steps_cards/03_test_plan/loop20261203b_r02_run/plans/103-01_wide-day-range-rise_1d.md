---
idea: 103-01_wide-day-range-rise
brief: 103_choppy-calm-wide-day-attention-lift
data-instruments: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day's high-to-low range, in a choppy calm market -> kept
- Comparison: against the coin's average daily range of the past 20 days -> adapted: made graded as the day's range over its 20-day mean minus 1, long only above zero
- Outcome: a larger rise over the next 5 days, the wider the day -> kept
- Verdict transfer: yes: the forecast grows with the day's range against its 20-day average inside the choppy calm regime, and is judged on the next 5 days' return.
Forecast: The forecast uses one indicator, MeanBarRangeRatioComponent, with absolute ranges, short_period 1 and long_period 20, in the form "expansion". Its value is the day's high-low range divided by the mean high-low range of the last 20 days (today included), minus 1. The value is standardised over its past 60 values, so a usual excess reads about 10, capped at 20. It is then clipped at 0, which makes the forecast long only. The forecast is 0 on days no wider than the 20-day average. It is positive, and grows in step with the excess, on days wider than that average. It is never negative. Step 3's code confines the forecast to the choppy calm regime and keeps the book flat everywhere else.
Config: 103-01_wide-day-range-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the non-overlapping 5-bar grid of each window, using only bars whose regime_trend is choppy and regime_agitation is calm. For each grid bar, take the coin's 5-bar forward return minus that coin's mean 5-bar return over all its windows. Regress this excess return on the bar's forecast (forecast 0 bars included) and read the slope's t-statistic. Before computing t, sum the bars of one day into one case.
- Supporting check: On grid bars with forecast > 0, the mean excess 5-bar return is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less.
- Inconclusive: Any slope t between -2 and 2 is inconclusive. A slope t of 2 or more with the check failing is also inconclusive. So is any result with fewer than 100 independent day-cases on the grid in the regime, or fewer than 30 cases with forecast > 0.
