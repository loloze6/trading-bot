---
idea: 133-01_up-day-volume-share-rise
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, the share of the last 20 days' volume traded on up days -> adapted: the regime comes from the header; inside it the share's excess over half is graded, and the book is flat when the share is at or below half (long only).
- Comparison: a larger up-day share against a smaller one -> kept: the position grows with the share, so larger shares are compared with smaller ones.
- Outcome: price rises more over the next 5 days -> kept: 5 daily bars, long side, measured against the coin's normal drift.
- Verdict transfer: yes: the test measures this share in this regime and its link to the 5-day move, so a confirm or a reject carries over to the idea.
Forecast: One component, UpDayVolumeShareComponent (period 20, form "centred"). It computes the volume on up-close days over the last 20 days, as a share of all volume in those days, minus 0.5. It is standardised over the 60 values before the bar (min_periods 20), then clipped at 0 so the book is long only. The forecast is 0 when half or less of the recent volume traded on up days. It is positive and grows smoothly as the up-day share rises above half, up to the cap of 20. The regime code keeps it at 0 outside rising calm bars.
Config: 133-01_up-day-volume-share-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: - Sample: bars with regime_trend rising and regime_agitation calm, on the non-overlapping 5-bar grid of each window. - Outcome on each bar: the coin's 5-bar forward return minus that coin's mean 5-bar return over all its windows (holding). - Measure: the least-squares slope of that excess return on the bar's forecast, and the slope's t.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: - Any t between -2 and 2 is neither a confirm nor a reject. - The test is also inconclusive if there are fewer than 100 grid bars in the regime. - It is also inconclusive if fewer than 30 of those bars have a forecast above 0.
