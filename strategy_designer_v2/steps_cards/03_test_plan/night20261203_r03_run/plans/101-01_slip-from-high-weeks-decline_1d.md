---
idea: 101-01_slip-from-high-weeks-decline
brief: 101_rising-calm-peak-slip-continues
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 87c5186eb602
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, the close slipped below its highest close of the past 20 days, measured in 30-day usual daily moves -> kept
- Comparison: deeper slips against shallower slips, and against the coin's normal drift -> kept
- Outcome: a larger fall over the next 20 days the deeper the slip -> kept
- Verdict transfer: yes: the forecast is the idea's own graded slip, and it is held for the idea's 20-day horizon inside the idea's regime.
Forecast: The config uses one indicator, `VolatilityScaledDistanceFromHighComponent`. It takes the close minus the highest close of the last 20 daily bars, bar t included. It divides that by the high, then by the standard deviation of the last 30 daily returns. The result is the slip in usual daily moves. It is 0 at the 20-day high and never positive. `standardise` scales it against the mean absolute size of its past 60 values without centring it, so the forecast is never above zero and short only holds. The forecast is 0 with the close at the 20-day high and about -10 at a usual slip. It grows more negative, down to the cap of -20, as the slip deepens. Step 3's code adds the rising calm regime, and the book holds nothing outside it.
Config: 101-01_slip-from-high-weeks-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The sample is the bars where the forecast is below 0, taken on each window's non-overlapping 20-bar grid. For each case, take the coin's 20-bar forward return minus the coin's mean 20-bar return over all windows (its drift). Regress that drift-adjusted return on the forecast's size, abs(forecast). Report the slope and its t, with the cases of one day pooled.
- Supporting check: On the same grid, take the cases with forecast at or below -10 (a slip of at least the usual size). Their mean drift-adjusted 20-bar return must be below 0.
- Confirm: The slope is negative with t ≤ -2 (deeper slips are followed by larger falls than the drift), and the supporting check's mean is below 0.
- Reject: The slope is positive with t ≥ +2: deeper slips are followed by better 20-day returns than shallow ones, which is the recovery dip-buyers expect.
- Inconclusive: Any slope with t between -2 and +2 is inconclusive, and so is a confirming slope whose supporting check fails. The test needs at least 30 cases, spread over at least 15 distinct days; with fewer, the result is inconclusive.
