---
idea: 101-02_slip-from-high-staged-slide
brief: 101_rising-calm-peak-slip-continues
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, the close slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves -> kept
- Comparison: deeper slips against shallower slips (graded) -> kept
- Outcome: a larger fall from the fifth to the twentieth day after -> kept
- Verdict transfer: yes: the forecast is the slip itself in usual moves, held 20 days inside rising calm bars, and the measure reads exactly the day-5-to-day-20 return against slip depth.
Forecast: The forecast uses one indicator, VolatilityScaledDistanceFromHighComponent with period 20, vol_period 30, source "close", exclude_current 0, base "level" and scale "usual_moves". It gives the close's distance below its highest close of the last 20 days, bar t included, divided by the standard deviation of the last 30 daily returns. It is 0 at a new 20-day closing high and more negative the deeper the slip. Standardise (window 60, min_periods 20) puts it on the forecast scale while keeping its sign. A clip at a maximum of 0 keeps it short only. The forecast is therefore 0 at the high and a short that grows smoothly with the depth of the slip, about -10 for a usual slip and up to -20 for twice that. Step 3's code adds the rising-calm regime, so the book is flat on every other bar.
Config: 101-02_slip-from-high-staged-slide_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The cases are the bars of rising-calm regime days on a non-overlapping 20-bar grid in each window. For each case, take the coin's return from close[t+5] to close[t+20], minus the coin's mean 15-day return over all windows. Regress this excess return on the forecast at t (post_pipeline_value of "slip"). Report the slope's t and the number of cases.
- Supporting check: On the same cases, the mean excess day-5-to-day-20 return of the deepest third of slips (most negative forecast) minus that of the shallowest third must be below 0.
- Confirm: Confirm if the slope is positive with t ≥ 2 (deeper slip, more negative forecast, lower later return) and the deepest-minus-shallowest difference is below 0.
- Reject: Reject if the slope is negative with t ≤ -2 (deeper slips are followed by better weeks, as dip-buying would predict).
- Inconclusive: Any slope with |t| < 2 is inconclusive. So is a confirming slope whose supporting check fails. Fewer than 40 grid cases is also inconclusive, whatever the t.
