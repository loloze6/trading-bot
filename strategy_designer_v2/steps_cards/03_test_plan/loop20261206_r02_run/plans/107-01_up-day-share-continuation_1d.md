---
idea: 107-01_up-day-share-continuation
brief: 107_rising-calm-steady-up-days-continue
data-instruments: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: share of up closes over the last 20 days, in a rising calm market -> adapted: the rising calm regime is added by code; inside it the 20-day up-close share, centred at one half, is graded.
- Comparison: a higher share against a lower share -> kept: the forecast grows with the share and is zero when up days are not the majority.
- Outcome: the coin rises more over the next 10 days -> kept: the 10-day forward return is measured against the share, and the position is held 10 bars.
- Verdict transfer: yes: the test measures the idea's own share, regime and horizon, so a confirm or a reject carries straight over to the idea.
Forecast: The forecast uses one component, UpBarShareOfRiseComponent with period 20, gate "none" and form "centred". Its value is the share of up closes over the last 20 days minus 0.5. It is standardised over its 60 past values and clipped at 0, because the brief is long only. The forecast is zero when 10 or fewer of the last 20 days closed up. Above that it is positive and grows in steps of 1/20 for each further up close, up to the cap. Outside the rising calm regime, which code adds, it is zero.
Config: 107-01_up-day-share-continuation_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The slope of the coin's 10-day forward return on the forecast. The return is taken minus the coin's mean 10-day return over all windows. The sample is the non-overlapping 10-bar grid of in-regime bars, all coins pooled, and the result is read as the slope's t.
- Supporting check: On the days of the regime, the book's Sharpe before costs must exceed the Sharpe of holding the same coins on the same coin-days.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less. Higher shares would then be followed by weaker 10-day returns.
- Inconclusive: Any t between -2 and 2, or a t of 2 or more with the check failing, is inconclusive. The test also needs at least 100 grid cases in the regime, with at least 30 of them having a forecast above 0; fewer cases are inconclusive.
