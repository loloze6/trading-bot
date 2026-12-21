---
idea: 133-02_low-funding-precedes-rise
brief: 133_crowded-funding-positioning-unwinds
data-instruments: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 236147623983
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's perpetual funding over the last day, below its usual level -> kept
- Comparison: against the coin's own mean funding over the past 90 days -> kept
- Outcome: the coin rises more than usual over the next 5 days, more so the further below -> kept
- Verdict transfer: yes: the forecast is the 1-day funding's shortfall under its prior 90-day mean, long-only and graded, so the test confirms or rejects the idea's relation directly.
Forecast: One component, FundingRateComponent with period 1, base_period 90, scale "bp" and exclude_current 1. It outputs minus the day's funding minus the mean funding of the 90 prior days, in basis points. It is positive when funding is below its usual level and grows with the shortfall. The component is standardised against its past 91 values. It is then clipped at 0, so it is long-only: zero when funding is at or above its 90-day mean, and larger the further funding falls below that mean. It runs ungated, on every bar.
Config: 133-02_low-funding-precedes-rise_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Cases are the bars at positions 0, 5, 10, ... of each window, all coins pooled. For each case, take the coin's 5-day return minus the coin's mean 5-day return over all its windows. Regress that excess return on the forecast at the case bar (post_pipeline_value). Report the slope's t, with the cases of one day summed together.
- Supporting check: On cases with a forecast above 0, the mean excess 5-day return weighted by the forecast must be above 0.
- Confirm: The slope's t is 2 or more, and the supporting check passes.
- Reject: The slope's t is -2 or less: a larger funding shortfall is followed by worse-than-usual 5-day moves.
- Inconclusive: A t between -2 and 2, or a t of 2 or more with the supporting check failing, is neither a confirm nor a reject. Fewer than 200 cases with a forecast above 0, or fewer than 100 distinct days among them, is also inconclusive.
