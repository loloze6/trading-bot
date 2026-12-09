---
idea: 114-01_smooth-rise-keeps-rising
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 87456e3aeeef
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: how much the coin rose over the past 28 days, and how smoothly -> kept: the 28-day return times the efficiency ratio, signed, on every day.
- Comparison: the net 28-day gain as a share of the sum of absolute daily moves -> kept: the raw Kaufman efficiency ratio over 28 bars weights the return.
- Outcome: the coin keeps rising over the next 14 days, more the smoother and larger the rise -> kept: the position follows the forecast and is held 14 bars.
- Verdict transfer: yes: the forecast is the idea's own product of size and smoothness, and the brief's down-side mirror is the same relation with a negative sign.
Forecast: The forecast uses one indicator, `EfficiencyWeightedReturnComponent` with period 28. It is the 28-day simple return times the 28-day efficiency ratio, which is the absolute net move divided by the sum of absolute daily moves. - It is positive after a rise and negative after a fall. - It is near 0 when the path was choppy or the move was flat. - It grows with both the size of the move and its smoothness. - It is standardised against its own last 60 values, so an average reading is about ±10, capped at ±20. - It applies on every bar, with no regime.
Config: 114-01_smooth-rise-keeps-rising_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: - Sample: on each window's 14-bar grid (rows 0, 14, 28, ...), each coin's next-14-bar return minus that coin's mean 14-bar return over all its windows. - Regression: that excess return on the bar's recorded forecast, all coins pooled. - Result: the t of the slope, with cases on the same date summed per day.
- Supporting check: The same slope, estimated only on grid bars where |forecast| is below its median across all cases, must be above 0. This tests the brief's condition that the effect holds on ordinary days, not just on extremes.
- Confirm: The main slope's t is 2 or more, and the supporting check's slope is above 0.
- Reject: The main slope's t is -2 or less.
- Inconclusive: - A main slope t between -2 and 2 is inconclusive. - A t of 2 or more is also inconclusive when the ordinary-day slope is 0 or below. - At least 300 grid cases are needed; with fewer, the result is inconclusive.
