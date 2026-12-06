---
idea: 107-03_unusual-up-day-share-rise
brief: 107_rising-calm-steady-up-days-continue
data-instruments: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's share of up closes over its last 20 days, in a rising, calm market -> kept
- Comparison: that share against the coin's own share over the past 90 days -> kept
- Outcome: the further above, the more the coin rises over the next 10 days -> kept
- Verdict transfer: yes: the forecast is the 20-day up-close share minus the 90-day share, held 10 days inside rising calm, so a positive or negative slope of 10-day returns on it answers the idea directly.
Forecast: The forecast uses one component, `UpBarShareOfRiseComponent`, with `gate` "none", `form` "share", `period` 20 and `long_period` 90. Its raw value is the share of up closes over the last 20 bars minus the share over the last 90 bars, bar t included in both. It is standardised against its own past 91 values, which keeps the sign, and then clipped at 0 because the brief is long only. The forecast is positive and grows in proportion as the 20-day share rises further above the 90-day share. It is 0 when the recent share is at or below the coin's own longer-run share. Step 3's code adds the rising calm regime, so the book is flat outside it.
Config: 107-03_unusual-up-day-share-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Build one grid per window at positions 0, 10, 20, ..., and keep the bars in rising calm (`regime_trend` rising, `regime_agitation` calm). Pool these cases over all coins and windows. Regress the coin's 10-bar forward return minus its mean 10-bar return over all windows (holding the coin) on the recorded `forecast`. Read the slope and its t.
- Supporting check: Add the coin's 20-bar past return, close[t]/close[t-20]-1 from the same window, as a second regressor. The forecast's coefficient must stay above 0, so that steadiness adds to the size of the past rise.
- Confirm: The idea is confirmed when the slope has t ≥ 2 on at least 100 cases and the forecast's coefficient in the supporting check is above 0.
- Reject: The idea is rejected when the slope has t ≤ -2 on at least 100 cases.
- Inconclusive: The result is inconclusive when the slope's t lies between -2 and 2, or when t ≥ 2 but the supporting check's coefficient is 0 or below. It is also inconclusive with fewer than 100 grid cases in rising calm, or fewer than 30 of them with a forecast above 0.
