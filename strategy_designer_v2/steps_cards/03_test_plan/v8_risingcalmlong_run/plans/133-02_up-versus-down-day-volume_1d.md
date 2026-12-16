---
idea: 133-02_up-versus-down-day-volume
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, up-day volume heavier than down-day volume over 20 days -> kept (the brief's regime is added by code; the 20-day up-day vs down-day mean volume ratio is measured as stated, graded by its size)
- Comparison: average volume on up days against average volume on down days -> kept (the ratio of the two means, as a log)
- Outcome: price rises over the next 5 days, more the heavier the lean -> kept (long only per the brief; horizon 5 bars)
- Verdict transfer: yes: the forecast is the idea's own ratio inside its own regime, held for its own 5 days, so a confirm or a reject of the graded relation is one for the idea.
Forecast: The forecast uses one indicator, UpDownMeanVolumeRatioComponent with period 20 and form "log". It is the log of the mean volume of the last 20 days' up days over the mean volume of their down days. It is standardised against its own past 60 values (min_periods 20), so a typical lean is about 10. It is then clipped at 0, because the brief is long only. The forecast is positive and grows with how much heavier the up days trade than the down days. It is zero when up days trade at or below the down days' volume. Code adds the rising calm regime, and the book is flat outside it.
Config: 133-02_up-versus-down-day-volume_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the bars at positions 0, 5, 10, ... of each window that are in rising calm (`regime_trend` rising, `regime_agitation` calm) and have a recorded forecast. On each, take the coin's 5-day forward return minus the coin's mean 5-day return over all windows. Regress that excess return on the bar's forecast and report the slope's t, with the number of cases.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2, on at least 30 cases.
- Reject: The slope is negative with t ≤ -2, on at least 30 cases.
- Inconclusive: Any t between -2 and 2, or fewer than 30 cases in the regime, is inconclusive.
