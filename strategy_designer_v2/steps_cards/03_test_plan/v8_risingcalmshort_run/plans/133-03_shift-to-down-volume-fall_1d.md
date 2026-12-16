---
idea: 133-03_shift-to-down-volume-fall
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 2f0d204ad899
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: rising calm market, down-day share of volume over the past 5 days risen above that of the 20 days before -> kept: the regime is the brief's line, and DownDayVolumeShareComponent (period 5, prior_period 20) gives the shift itself.
- Comparison: the 5-day down-day volume share against the share over the 20 days before -> kept: it is that component's difference of the two adjacent windows.
- Outcome: the more the shift, the more the price falls over the next 2 days -> kept: a short position graded by the shift, held 2 bars.
- Verdict transfer: yes: the test measures this shift, in this regime, against the 2-day fall, so a confirm or a reject carries over to the idea.
Forecast: The forecast uses one component, DownDayVolumeShareComponent with period 5 and prior_period 20. It is the down-close share of the last 5 days' volume minus that share over the 20 days before them. The component is standardised over 60 bars (min_periods 20), clipped at 0, then negated. The forecast is negative (short) only when recent volume has shifted onto down days, and the short grows with the size of the shift. It is 0 when the shift is zero or onto up days, so the forecast never goes long. The rising calm regime is added by code, and the book is flat outside it.
Config: 133-03_shift-to-down-volume-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: Use non-overlapping 2-bar grid bars (positions 0, 2, 4, … of each window) that are in the rising calm regime and have a forecast below 0. On each such bar, compute the coin's 2-bar return minus the coin's mean 2-bar return over all windows. Weight it by the short's size (-forecast / 10), so that a fall earns a positive gain. The measure is the mean of these weighted gains and its t, with cases on the same day summed into one day's evidence.
- Supporting check: none
- Confirm: The mean position-weighted excess gain of the short is above 0, with t >= 2, over at least 30 independent cases.
- Reject: The mean position-weighted excess gain is below 0, with t <= -2 (larger shifts are followed by rises beyond drift), over at least 30 independent cases.
- Inconclusive: The result is inconclusive when -2 < t < 2, whatever the sign of the mean. It is also inconclusive when there are fewer than 30 independent cases (grid bars in the regime with a short forecast), whatever the t.
