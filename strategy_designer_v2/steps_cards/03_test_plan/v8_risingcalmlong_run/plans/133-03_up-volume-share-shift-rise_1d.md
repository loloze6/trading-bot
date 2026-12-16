---
idea: 133-03_up-volume-share-shift-rise
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: be138404034c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a coin's up-day share of volume has grown -> kept: the brief's regime holds it, and the growth is graded by its size, zero when the share has not grown.
- Comparison: the up-day volume share of the last 10 days against the 20 days before -> kept: `UpDayVolumeShareComponent` "change" computes exactly this difference.
- Outcome: the price rises over the next 5 days -> kept: each bet is held 5 daily bars, long only.
- Verdict transfer: yes: the forecast grows with the idea's own measure inside its regime, so a test of its 5-day returns confirms or rejects the idea itself.
Forecast: The forecast uses one component, `UpDayVolumeShareComponent` with `form` "change", `period` 10 and `base_period` 20. Its raw value is the share of volume traded on up-close days over the last 10 days, minus the same share over the 20 days before them. It is standardised against its own past 60 values (`min_periods` 20), so a usual size reads about 10, capped at 20. It is then clipped at 0, because the brief is long only. The forecast is positive and grows linearly with the shift of volume toward up days. It is 0 when the up-day share has not grown. It never goes below zero. Step 3's code adds the rising calm regime, so the book is flat outside it.
Config: 133-03_up-volume-share-shift-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope of the coin's 5-bar forward excess return on the forecast. The data is the non-overlapping 5-bar grid of each window, using only in-regime bars (`regime_trend` rising, `regime_agitation` calm), with forecast 0 bars included. The excess return is close[t+5]/close[t]-1 minus the coin's mean 5-bar return over all its windows. The slope's t treats cases on the same day as one.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive, including a slope near zero. The test needs at least 150 in-regime grid cases, with at least 60 of them at a forecast above 0. Fewer than that is inconclusive whatever the t.
