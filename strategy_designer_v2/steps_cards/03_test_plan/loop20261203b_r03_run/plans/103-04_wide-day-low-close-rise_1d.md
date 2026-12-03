---
idea: 103-04_wide-day-low-close-rise
brief: 103_rising-agitated-wide-day-either-way
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 2566d61df44e
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, agitated market, a day closing in the lower half of its high-to-low range -> kept: the header regime plus a detector rule, close location below 0.5, with no position outside it.
- Comparison: the day's range against the average daily range of the past 20 days -> kept: today's range over the 20-day mean bar range, minus 1, graded and clipped at 0 for long only (the mean includes today).
- Outcome: the coin rises more over the next 5 days, by more for a wider day -> kept: 5-bar return above the coin's normal drift, growing with the forecast.
- Verdict transfer: yes: the config holds long only on lower-half closes in the regime, sized by the range multiple, so its 5-day result answers the idea both ways.
Forecast: Only on days that close in the lower half of their own high-to-low range (CloseLocationInRangeComponent, reference "low", below 0.5; the code adds the rising-agitated vetoes) does the book hold anything. On every other bar the forecast is 0. Inside that situation the forecast comes from MeanBarRangeRatioComponent (long_period 20, short_period 1, absolute range, form "expansion"). That is today's range over its 20-day mean range, minus 1. It is standardised over 60 values (min 20), so a day as wide as usual reads 0 and twice usual reads well above 10. It is then clipped at 0 (long only). The forecast is positive and grows with how much wider than usual the day is. It is 0 for a day at or below the usual width. It is never negative.
Config: 103-04_wide-day-low-close-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move per case: the coin's 5-bar return from the signal bar's close, minus the coin's normal 5-bar drift over all its windows (holding the coin). It is measured over the cases (forecast rises of at least the band, one per 5-bar grid cell). Its t uses the cases of one day taken together.
- Supporting check: Split the cases at the median forecast. The mean unusual move of the upper half minus that of the lower half must be above 0. This checks that the rise grows with the range width.
- Confirm: Both of these hold: - the mean unusual move is above 0 with t ≥ 2, over at least 30 cases; - the upper-half minus lower-half difference is above 0.
- Reject: The mean unusual move is below 0 with t ≤ -2, over at least 30 cases.
- Inconclusive: Any of these is inconclusive: - a t between -2 and 2; - a positive t ≥ 2 whose upper-minus-lower difference is 0 or below; - fewer than 30 cases on fewer than 20 distinct days.
