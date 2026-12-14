---
idea: 132-01_sharp-rally-fades-in-range
brief: 132_choppy-agitated-heavy-rally-covering-fade
data-instruments: LTC, ETH, ZEC, AAVE, GRT, DOGE, ALGO, BTC, AVAX, ATOM, INJ, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: e74b78c625b8
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, a day closing sharply up, large against its 20-day daily swing -> adapted: the choppy-agitated regime and the sharp up-close (day's return at least 2 of its 20-day standard deviations, the usual convention) are regime conditions, and the short is graded by that ratio inside them.
- Comparison: the day's return against the coin's usual daily swing over the past 20 days -> kept
- Outcome: price falls over the next 3 days, more the larger the rise -> kept
- Verdict transfer: yes: the short exists only on sharp up-days in the regime, is graded by the idea's ratio, and is held for the idea's 3 days.
Forecast: VolatilityScaledReturnComponent (period 1, vol_period 20) gives the day's return in 20-day standard deviations of daily returns. The detector's rule makes a bar active only when this value is at least 2. On every other bar the forecast is 0. On an active bar, the value is standardised over its past 60 values, then negated, then clipped at 0. The forecast is therefore always short or zero, and it grows with the size of the day's rise against its swing. Each short is held for the 3-bar horizon.
Config: 132-01_sharp-rally-fades-in-range_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The coin's 3-bar return after each case (a short bet, one per 3-bar grid cell), minus its normal 3-bar drift, signed for a short (positive = the price fell more than usual). Its t is computed with cases of the same day summed.
- Supporting check: Across cases, the Spearman correlation between the day's scaled rise (`last_history_value` of `rally_fade`) and the short-signed unusual 3-bar move is above 0.
- Confirm: The mean short-signed unusual move has t ≥ 2 and the supporting correlation is above 0.
- Reject: The mean short-signed unusual move has t ≤ -2, meaning sharp rallies are followed by further rises beyond the drift.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with a correlation at or below 0. Fewer than 30 cases is inconclusive whatever the t.
