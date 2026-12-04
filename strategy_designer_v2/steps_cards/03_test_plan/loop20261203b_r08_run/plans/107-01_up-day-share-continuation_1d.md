---
idea: 107-01_up-day-share-continuation
brief: 107_rising-calm-steady-up-days-continue
data-instruments: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1c5dc9d23891
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: share of up closes in the coin's last 20 days, in a rising, calm market -> kept: up-close share over 20 bars, with the rising calm regime added by code.
- Comparison: "the higher the share, the more", a graded relation -> kept: the forecast grows with the share above half.
- Outcome: the coin rises more over the next 10 days -> kept: 10-bar forward return, long only.
- Verdict transfer: yes: the config measures the same share in the same regime and bets on the same 10-day rise, graded by the share.
Forecast: One component, `UpBarShareOfRiseComponent` with `period` 20, `gate` "none" and `form` "centred". It is the share of up closes over the last 20 daily bars minus 0.5, so it is signed and grows in steps of 1/20. It is standardised against its own past 60 values, then clipped at 0 because the brief is long only. The forecast is 0 when half or fewer of the last 20 closes were up. It is positive and grows linearly as the share of up closes rises above half. It is never negative. Step 3's code adds the rising calm regime, so the book is flat outside it.
Config: 107-01_up-day-share-continuation_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Use the bars in the rising calm regime, on each window's non-overlapping 10-bar grid. On those bars, take the least-squares slope of the coin's 10-bar forward return, minus the coin's mean 10-bar return over all windows (holding), on the forecast (`post_pipeline_value`). Report the slope's t, with cases on the same day summed into one piece of evidence.
- Supporting check: On the same grid cases, the mean excess 10-bar return of cases with forecast above 0 minus that of cases with forecast 0 must be greater than 0.
- Confirm: The slope is positive with t >= 2, and the supporting check is positive.
- Reject: The slope is negative with t <= -2. That would mean steadier up runs are followed by weaker rises (exhaustion).
- Inconclusive: Any t between -2 and 2, or a positive slope with t >= 2 but a failed supporting check. The test also needs at least 40 independent grid cases, on at least 30 distinct days, in the regime; with fewer it is inconclusive.
