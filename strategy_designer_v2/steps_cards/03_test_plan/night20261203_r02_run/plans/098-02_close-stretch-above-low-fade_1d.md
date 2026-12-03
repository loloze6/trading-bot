---
idea: 098-02_close-stretch-above-low-fade
brief: 098_choppy-calm-high-close-next-day-fade
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84986dbe897f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy calm market, the close sits far above the day's low -> kept: the regime comes from the header, and the height of the close above the low is the graded strength.
- Comparison: that height measured against the average daily range of the past 30 days -> kept: it is divided by the mean high-low range of the 30 prior bars.
- Outcome: the coin falls over the next day, more after a larger stretch -> kept: a short position graded by the stretch, horizon 1 bar.
- Verdict transfer: yes: the config measures exactly this stretch, inside the named regime, against the next day's return.
Forecast: One component, BreakoutInMeanRangesComponent with period 1, source "high", extreme "low", high_current 1, side "above", base_period 30 and base_exclude_current 1. Its value is (close − low of today) / the mean daily range of the 30 prior days. That value is never negative. It is standardised over its own past 60 values (target 10, cap 20) and then negated. The forecast is therefore 0 or negative (short only). It is 0 when the close is at the day's low and grows more short as the close stands more average ranges above the low. The size is about −10 at a usual stretch and up to −20 at twice the usual stretch. Code adds the choppy-calm regime, so the book is flat outside it.
Config: 098-02_close-stretch-above-low-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: This is measured on in-regime coin-days with a recorded component. It is the least-squares slope of the next-day return, minus the coin's mean daily return over all windows, on the stretch (`post_pipeline_value` of close_above_low, negated back to positive). Its t takes each day's cases together.
- Supporting check: The mean timing gain of the position must be above 0. That gain is the position held after the bar's trade × (next-day return − the coin's mean daily return).
- Confirm: The idea is confirmed when the slope is negative with t ≤ −2 and the supporting check's mean timing gain is above 0.
- Reject: The idea is rejected when the slope is positive with t ≥ +2, meaning higher closes are followed by larger rises than usual.
- Inconclusive: Any slope with |t| < 2 is inconclusive. So is a confirming slope whose check fails. A test with fewer than 300 in-regime coin-days, or fewer than 100 distinct days, is also inconclusive.
