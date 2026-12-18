---
idea: 133-07_monthly-leader-rebalanced-down
brief: 133_relative-strength-carry-or-fade
data-instruments: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's 30-day return has run above the other coins' average 30-day return -> kept: the coin's 30-day log move minus the run's market move over 30 days; the market includes the coin, so this equals 11/12 of its lead over the others, the same sign and order.
- Comparison: against the average 30-day return of the other coins in its market -> kept: the other coins of the run's list, each weighted equally, over the same bars.
- Outcome: the coin falls over the next 7 days, more the wider the lead -> kept: a graded short held 7 bars, larger with the lead, and flat when the coin trails the market.
- Verdict transfer: yes: the forecast is the idea's lead, graded, short only where the idea speaks, and it is held over the idea's 7 days.
Forecast: `CoinAgainstMarketComponent` with period 30 gives the coin's 30-day log move minus the market's over the same 30 bars. It is standardised over its own last 60 values, then negated, then clipped at a maximum of 0. When the coin leads the market, the forecast is negative (short), and the short grows with the size of the lead up to the cap of -20. When the coin trails the market, or is level with it, the forecast is 0 (flat). It never goes long. No regime is used.
Config: 133-07_monthly-leader-rebalanced-down_1d_config.json
Criterion:
- Horizon: 7 bars
- Main measure: The cases are the bars at positions 0, 7, 14, ... of each window where the forecast is below 0. For each case, the gain is (forecast / 10) x (the coin's 7-bar return minus its normal 7-bar drift). The drift is the coin's mean 7-bar return over all its windows on the same grid. The measure is the mean gain, with its t computed with the cases of one day summed together.
- Supporting check: Split the short cases into thirds by |forecast|. The top third's mean excess 7-bar return minus the bottom third's must be below 0: a wider lead gives a larger fall.
- Confirm: The main measure's mean gain is above 0 with t >= 2, and the supporting check's difference is below 0.
- Reject: The main measure's mean gain is below 0 with t <= -2.
- Inconclusive: Every result with t between -2 and 2 is inconclusive. So is t >= 2 when the supporting check fails. The test needs at least 30 distinct days with short cases, and at least 100 cases across all coins; with fewer, the result is inconclusive.
