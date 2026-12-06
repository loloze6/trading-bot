---
idea: 102-01_long-lower-shadow-rise
brief: 102_choppy-calm-lower-wick-rises
data-instruments: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: c0b3f1e03443
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy calm market, a day whose lower shadow is long against the 20-day average daily range -> adapted: the shadow in 20-day mean bar ranges (LowerWickComponent) must be at least 0.5 to open a position, and is graded above that; the choppy calm regime is added by code.
- Comparison: the shadow against the coin's average daily range over the past 20 days -> kept
- Outcome: a rise over the next 3 days, larger after a longer shadow -> kept
- Verdict transfer: yes: the position exists only on long-shadow days in choppy calm markets, is held 3 days and grows with the shadow, so a gain or loss against holding answers the idea.
Forecast: The forecast uses one indicator: the day's lower shadow, min(open, close) − low, divided by the mean high − low of the last 20 bars, the current bar included (LowerWickComponent, relative_to "range", base_period 20). The detector's rule sends a bar to the active slot only when this value is 0.5 or more. That level is the hammer convention of a lower shadow covering about half or more of a typical range, because neither the idea nor the brief gives a number. Every other bar is flat. Inside the slot, the value is standardised against its own past 60 values (average size about 10) and clipped at 0, so the forecast is never negative. The forecast is positive and grows linearly with the shadow's length against the average range. It is zero on bars without a long shadow and outside choppy calm.
Config: 102-01_long-lower-shadow-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Take the cases (bets: a forecast rise of at least 2 points, read once per non-overlapping 3-bar grid cell of each window). For each case, compute the coin's 3-bar return from the signal bar's close minus the coin's normal 3-bar drift over all windows. Report the mean, with its t computed with cases on the same day summed.
- Supporting check: Across the cases, the least-squares slope of the excess 3-bar return on the signal bar's forecast is above 0.
- Confirm: The mean excess 3-bar return is above 0 with t ≥ 2, and the supporting slope is positive.
- Reject: The mean excess 3-bar return is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or a confirming mean whose slope is not positive, is inconclusive. At least 30 cases on at least 30 distinct days are required, else the result is inconclusive.
