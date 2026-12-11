---
idea: 123-02_weakness-far-from-climax-continues
brief: 123_falling-market-weakness-until-climax
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1f915a44dd21
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, a coin's larger 20-day drop -> kept: the regime line confines the book to falling, and the 20-day fall in percent grades the position.
- Comparison: stronger the more days since the biggest volume-times-range day of the past 60 days, with 90-day bases -> kept: the fall is multiplied by (1 + days since that day), FallTimesClimaxAgeComponent.
- Outcome: a larger further fall over the next 10 days -> kept: a short held for 10 daily bars.
- Verdict transfer: yes: the component is the idea's own product of fall depth and climax age, short inside the falling regime over 10 days.
Forecast: The forecast uses FallTimesClimaxAgeComponent with fall_period 20, window 60 and base_period 90. Its value is the 20-day fall in percent times (1 + the days since the largest volume-ratio x range-ratio day of the last 60 days). It is standardised against its own past 149 values and then negated. The forecast is 0 when the coin did not fall over 20 days. Otherwise it is negative (short). The short grows with the depth of the fall and with the age of the last climax. It is never positive. The falling regime is added by code, so the book is flat outside it.
Config: 123-02_weakness-far-from-climax-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Use grid bars at positions 0, 10, 20, ... of each window where the forecast is below 0. For each, take the coin's 10-bar return from that close minus its mean 10-bar return over all windows, and flip the sign (the short's excess gain). Average these, weighted by |forecast|. Compute t with each day's cases summed together.
- Supporting check: The same short excess gain, averaged over cases with |forecast| above the median of active cases, minus the average over cases below it, is above 0.
- Confirm: The weighted mean short excess gain has t >= 2 and the supporting difference is above 0.
- Reject: The weighted mean short excess gain has t <= -2, meaning coins further from a climax rose more than their drift.
- Inconclusive: Any t between -2 and 2, or t >= 2 with the stronger half not above the weaker half, is inconclusive. Fewer than 30 independent grid cases is also inconclusive, and so is having cases from fewer than 5 windows.
