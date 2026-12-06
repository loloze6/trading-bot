---
idea: 109-01_chop-closing-range-position-rises
brief: 109_choppy-agitated-month-high-hold-rises
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 85ae75332ca5
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, where the close sits in its 30-day closing range -> kept: Donchian position over 30 closes, inside the regime the code adds.
- Comparison: higher in the range against lower in the range, "the more" -> kept: graded by range position, and judged against holding the coin.
- Outcome: the coin rises over the next 5 days, more the nearer the top -> kept: 5-bar forward return, held 5 bars.
- Verdict transfer: yes: the forecast is the idea's range position itself, cut to its long side as the brief requires, and judged on the same bars.
Forecast: The forecast reads where today's close sits within the range of the last 30 closes, current bar included: -1 at the lowest close, 0 at the middle, +1 at the highest. It is standardised against its own last 60 values and clipped at 0 because the brief is long only. It is zero when the close is at or below the middle of the month's closing range. Above the middle it grows steadily as the close nears the top, to about +20 at the high. The code adds the choppy agitated regime, so the book is flat on every bar outside that regime.
Config: 109-01_chop-closing-range-position-rises_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope of the coin's 5-bar forward return, minus the coin's mean 5-bar return over all windows (holding), on the forecast (post_pipeline_value of range_pos). The sample is the bars where regime_trend is choppy and regime_agitation is agitated, on a non-overlapping 5-bar grid per window. Bars with forecast 0 (close in the lower half) stay in as the comparison. The t uses cases of one day summed together.
- Supporting check: The mean excess 5-bar return of the grid cases whose forecast is in the top third of positive forecasts is above 0.
- Confirm: The slope's t is 2 or more, and the supporting check passes.
- Reject: The slope's t is -2 or less.
- Inconclusive: A slope t between -2 and 2 is inconclusive, and so is a t of 2 or more with the check failing. At least 100 regime grid cases on at least 50 distinct days are needed, with at least 30 of them at a positive forecast; fewer is inconclusive.
