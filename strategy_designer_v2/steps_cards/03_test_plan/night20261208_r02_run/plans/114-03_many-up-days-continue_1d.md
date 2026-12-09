---
idea: 114-03_many-up-days-continue
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the share of the past 28 days that closed up, while the 28-day return is positive -> kept: a regime holds only bars whose 28-day return is above 0, and inside it the up-close share over 28 bars sets the size.
- Comparison: many small up days against a few big ones, at the same positive return -> kept: a higher up-close share gives a larger position than a lower one.
- Outcome: the coin rises more over the next 14 days -> kept: each bet is held 14 daily bars, and the test is judged against holding the coin.
- Verdict transfer: yes: the condition, the graded measure and the horizon are the idea's own, so a rise that grows with the share confirms it and a fall that grows with the share rejects it.
Forecast: A regime rule passes only bars whose 28-day close-to-close return (`PriceEvolutionOnPeriodComponent`, 28) is above 0. All other bars are flat. Inside the regime, the forecast is the share of up closes over the last 28 bars (`UpBarShareOfRiseComponent`, period 28, no gate, form "share"). It is standardised against its own past 60 values, so a usual share gives about +10 and a higher share gives up to +20. The forecast is never negative: it is long only, and larger the more of the 28 days closed up. It is zero outside a positive 28-day return.
Config: 114-03_many-up-days-continue_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: The slope, with its t, of the coin's 14-bar forward return minus the coin's mean 14-bar return over all windows (holding), regressed on the forecast. It uses in-regime bars only (forecast > 0), on the non-overlapping 14-bar grid of each window, with all coins pooled.
- Supporting check: On the same cases, the mean excess 14-bar return of the top third of forecasts is above that of the bottom third.
- Confirm: The slope is positive with t ≥ 2, and the supporting check passes.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive, as is a positive slope whose supporting check fails. At least 200 in-regime grid cases are needed; with fewer, the result is inconclusive.
