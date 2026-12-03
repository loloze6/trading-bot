---
idea: 103-01_scaled-sharp-drop-rebound
brief: 103_choppy-agitated-sharp-fall-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's one-day fall, in a choppy, agitated market -> kept: the fall is graded from zero; code adds the regime.
- Comparison: the fall against the coin's average absolute daily return over the past 20 days -> kept: `MeanAbsScaledReturnComponent` with `period` 1 and `window` 20.
- Outcome: a larger rise over the next day, growing fastest among the deepest falls -> kept: a long position over 1 bar, made convex in the fall by `signed_power`.
- Verdict transfer: yes: the forecast is the idea's scaled fall, made convex and held for one day inside the idea's own regime.
Forecast: The day's return is divided by the mean absolute daily return of the last 20 days, bar t included. That number is put on the forecast scale by `standardise` (window 60, min_periods 20) and then negated, so a fall reads positive. It is clipped at 0, so the strategy is long only and flat on up and flat days. `signed_power` with exponent 2 and pivot 10 then makes it convex. A fall of about the usual size gives a forecast near 10, a small fall gives close to 0, and the deepest falls give up to 40 before the final clip at 20. Step 3's code adds the regime, so the book is flat outside choppy, agitated bars.
Config: 103-01_scaled-sharp-drop-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: On every bar with forecast above 0, regress the next day's return minus the coin's mean daily return over all its windows on the forecast. The main measure is that slope's t, with all coins pooled.
- Supporting check: Among the same bars, the mean next-day excess return of the top fifth by forecast minus that of the other four fifths must be above 0. This is the convexity the idea claims.
- Confirm: The slope's t is 2 or more and the top-fifth minus rest difference is above 0.
- Reject: The slope's t is -2 or less.
- Inconclusive: A slope t between -2 and 2, or a t of 2 or more with the check not passing. The minimum is 150 bars with forecast above 0, falling on at least 60 distinct days; below that the result is inconclusive.
