---
idea: 122-01_heavy-volume-up-day-continues
brief: 122_rising-market-volume-confirmed-rise-continues
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising market, a day the coin closes up, graded by that day's volume against its past-30-day average -> adapted: the up close is a regime rule, "after" becomes "while", and the forecast is graded by the volume ratio.
- Comparison: heavier-volume up days against ordinary-volume up days -> kept: up days are compared across the volume ratio, all of them inside the rising regime.
- Outcome: the coin rises more over the next 5 days, the heavier the volume -> kept: the 5-bar forward return, judged against holding the coin.
- Verdict transfer: yes: the forecast exists only on up days in a rising market and is sized by the idea's own volume ratio, so a rising or flat gradient of the 5-day return across that ratio answers the idea directly.
Forecast: The forecast is computed only when two things hold: the coin is in a rising market (code adds this regime) and today's close is above yesterday's (a detector rule on the 1-bar price change being above 0). On all other bars the forecast is 0. On those bars the forecast is today's volume divided by the mean volume of the 30 days before today (VolumeRatioComponent, period 30, exclude_current 1). It is standardised over the 60 prior values (min_periods 20). The ratio is never negative, so the forecast is always positive (long only). It is about +10 on a usual-volume up day and grows with heavier volume, up to +20. Each bet is held for the idea's 5 days.
Config: 122-01_heavy-volume-up-day-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are bars with a forecast above 0 (an up day in the rising regime) that fall on each window's 5-bar grid. For each case, take the coin's 5-bar forward return minus the coin's mean 5-bar return over all windows. Split the cases into thirds by the recorded volume ratio (`last_history_value`). The measure is Welch's t of the top third minus the bottom third.
- Supporting check: The top third's mean excess 5-bar return (over the coin's mean) is above 0.
- Confirm: The top third minus the bottom third is positive with Welch t ≥ 2, and the supporting check passes.
- Reject: The top third minus the bottom third has Welch t ≤ -2: heavier-volume rises do worse, which is the exhaustion reading.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with a top-third mean at or below 0. At least 100 cases in each third (300 in total) are needed, otherwise the result is inconclusive.
