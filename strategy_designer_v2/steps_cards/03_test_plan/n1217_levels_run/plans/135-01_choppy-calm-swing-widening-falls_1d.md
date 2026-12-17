---
idea: 135-01_choppy-calm-swing-widening-falls
brief: 135_choppy-calm-waking-swing-breakdown
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, the last 10 days' swing has widened against the past 90 days' swing -> adapted: the regime is kept by code, and the widening is graded as the 10-day over 90-day return std, minus 1, kept only when above 0
- Comparison: the 10-day swing against the 90-day swing -> kept
- Outcome: the coin falls over the next 10 days, more with more widening -> kept
- Verdict transfer: yes: the test measures inside the regime whether the forecast's size, set by the widening, tracks the 10-day fall, against the coin's own drift.
Forecast: One component, RecentToPriorVolatilityRatioComponent. It uses `vol_period` 10 and `base_period` 90 with `base_lag` 0, so the base is the past 90 days and includes the recent 10. Its form is "centred": the std of the last 10 daily returns over the std of the last 90, minus 1. It is standardised over its own past 90 values, then negated, then clipped at max 0. The forecast is negative (short) only when the 10-day swing is wider than the 90-day swing, and the short grows with the widening. It is 0 when the swing is equal or narrower. The code adds the choppy calm regime, so the forecast is 0 outside it. It is never positive, because the brief is short only.
Config: 135-01_choppy-calm-swing-widening-falls_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Cases are the bars on a non-overlapping 10-bar grid in each window where the regime is choppy calm. For each case, take the coin's 10-bar return minus its mean 10-bar return over all windows. Regress that excess return on the forecast at that bar. The measure is the slope's t. The idea predicts a positive slope: a more negative forecast should be followed by a lower excess return.
- Supporting check: On grid cases with forecast ≤ -2, the mean 10-bar excess return must be below 0.
- Confirm: The slope's t is 2 or more, and the supporting check passes.
- Reject: The slope's t is -2 or less: larger widening is followed by higher excess returns.
- Inconclusive: Any t between -2 and 2 is inconclusive, as is a t of 2 or more with the check failing. The test also needs at least 30 grid cases in the regime, with at least 15 of them having a forecast ≤ -2; with fewer, the result is inconclusive.
