---
idea: 133-06_one-day-underrun-bounces-back
brief: 133_relative-strength-carry-or-fade
data-instruments: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's one-day return falls below the other coins' average one-day return -> kept: the coin's one-day log move minus the run's average move, which is proportional to the gap to the others' average.
- Comparison: the average one-day return of the other coins in its market -> kept: the other coins' closes are read from the other_coins feed on the same bar.
- Outcome: the coin rises over the next 2 days, more after a larger drop -> kept: 2-bar horizon, with the position growing as the drop under the group grows.
- Verdict transfer: yes: the forecast is the idea's own gap, long only on the lagging side, held for the idea's 2 days.
Forecast: The forecast uses CoinAgainstMarketComponent with period 1. Its raw value is the coin's one-day log move minus the average one-day log move of the run's coins. That average includes the coin itself, which only shrinks the gap by a constant factor of about 11/12. The value is standardised over its last 60 values (min_periods 20), negated so that a lag reads positive, and clipped at 0. The forecast is 0 when the coin matched or beat the group. When the coin fell under the group, the forecast is positive and grows in proportion to how far it fell behind, relative to the gap's usual size, up to 20. It is never short. It runs on every bar, with no regime.
Config: 133-06_one-day-underrun-bounces-back_1d_config.json
Criterion:
- Horizon: 2 bars
- Main measure: The slope of the coin's 2-bar forward return, minus the coin's mean 2-bar return over all windows, on the bar's forecast. It is pooled over coins on the non-overlapping 2-bar grid of each window. Its t is computed with the cases of one day taken together.
- Supporting check: On grid bars with forecast > 0, the forecast-weighted mean of the coin's 2-bar return minus the other coins' average 2-bar return over the same bars (from other_close_k) must be above 0.
- Confirm: The slope is positive with t ≥ 2, and the supporting check is above 0.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: Any slope with |t| < 2, or a positive slope with t ≥ 2 while the check is not above 0. At least 300 distinct days with forecast > 0 on the grid are required; with fewer, the result is inconclusive.
