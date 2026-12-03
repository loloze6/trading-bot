---
idea: 096-02_rally-share-of-gap-fades
brief: 096_calm-downtrend-average-retest-fades
data-instruments: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d3495faf5f30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, calm market, the share of the 10-day-low-to-200-day-mean gap closed by today's close -> kept: the falling calm regime is added by code, and LowToAverageClosedShareComponent (10, 200) measures the share exactly.
- Comparison: larger share against smaller share, a rally near the average against one far below it -> kept: the forecast is graded by the share.
- Outcome: the coin falls more over the next 5 days -> kept: a short held 5 bars, judged on the coin's 5-day return.
- Verdict transfer: yes: the test measures the idea's own quantity, in its regime, over its horizon, so a confirm or a reject carries to the idea.
Forecast: The forecast is the share of the gap between the 10-day low and the 200-day SMA that the close has closed: (close − 10-day low) / (SMA200 − 10-day low), limited to 0..1. It is standardised against its own past 200 values and negated, so it is short only. It is 0 with the close at the 10-day low. The short grows linearly as the close climbs toward the average and is largest near it (about −10 at the usual share, capped at −20). Outside falling calm bars, the code's regime keeps the book flat.
Config: 096-02_rally-share-of-gap-fades_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On in-regime bars with a nonzero forecast, sampled on each window's non-overlapping 5-bar grid, regress the coin's 5-bar forward return, minus the coin's mean 5-bar return over all windows, on gap_closed's raw share (last_history_value). The measure is the slope's t.
- Supporting check: Over the same cases, the mean excess 5-bar return taken in the short's direction (negated) must be above 0.
- Confirm: The slope's t is −2 or less (larger share, larger excess fall) and the supporting check passes.
- Reject: The slope's t is +2 or more (larger share, larger excess rise).
- Inconclusive: A slope t between −2 and +2 is inconclusive. A confirming slope whose supporting check fails is also inconclusive. So is any result from fewer than 30 non-overlapping in-regime cases across all coins and windows.
