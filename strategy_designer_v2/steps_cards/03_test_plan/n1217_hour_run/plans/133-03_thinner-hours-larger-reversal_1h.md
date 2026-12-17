---
idea: 133-03_thinner-hours-larger-reversal
brief: 133_quiet-hours-moves-reverse-in-session
data-instruments: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6805026a1aa8
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's move over the past four hours -> kept: the component's 4-bar return, scaled by the coin's usual 4-bar move.
- Comparison: habitual volume in those four hours against habitual volume across the whole day -> kept: the component reads the same four clock hours over the prior 30 days, divided by the mean volume of all hours of those days.
- Outcome: an opposite move over the next eight hours, larger for quieter hours at a given move size -> kept: an 8-bar horizon, with a forecast signed against the move that grows with move size and with quietness.
- Verdict transfer: yes: the forecast is the idea's own product of move and quietness, and the test is whether the 8-hour reversal grows with it, with quietness adding beyond the move.
Forecast: One component, `QuietHoursScaledReversalComponent`, with period 4, window 720, days 30 and step 24 (1h bars, 30 days, 24-hour slots). Its raw value is minus the 4-hour return in usual 4-hour moves over 30 days, times the days' mean volume over the mean volume of the same four clock hours on the 30 prior days. It is standardised over its last 500 values (min_periods 120) and given no further transform. The forecast is positive (long) after a fall and negative (short) after a rise, and zero for a flat move. Its size grows with the size of the move and with how habitually quiet those four hours are. It is ungated, because the idea is a steady relation rather than a condition.
Config: 133-03_thinner-hours-larger-reversal_1h_config.json
Criterion:
- Horizon: 8 bars
- Main measure: The slope of the coin's 8-bar forward return, minus the coin's mean 8-bar return over all windows, on the bar's forecast. Cases are on a non-overlapping 8-bar grid per window, all coins pooled, with a t-statistic on the slope.
- Supporting check: On the same grid, the forward 8-bar return (minus drift) is regressed on two variables: the raw value (`last_history_value`) and the plain scaled reversal, −(4-bar return)/(mean absolute 4-bar return over 720 bars). The plain reversal is recomputed from closes on bars that have 724 prior bars in their window. The check passes when the raw value's coefficient has t ≥ 2, meaning quietness adds reversal beyond move size.
- Confirm: The main slope is positive with t ≥ 2, and the supporting check passes.
- Reject: The main slope is negative with t ≤ −2 (moves continue), or the raw value's coefficient in the supporting check has t ≤ −2 (quiet-hour moves reverse less).
- Inconclusive: Any other result is inconclusive, including a main t between −2 and 2, or a main t ≥ 2 with the check's t between −2 and 2. At least 500 independent grid cases are needed; below that the result is inconclusive.
