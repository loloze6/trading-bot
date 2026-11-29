---
idea: 093-01_month-fall-scaled-continuation
brief: 093_moderate-monthly-falls-keep-sliding
data-instruments: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
---
Fidelity:
- Situation: a coin's negative 30-day return, the more negative the larger -> kept: the 30-day return over the 20-day standard deviation of daily returns, clipped at 0, graded by depth.
- Comparison: measured in the coin's own usual daily moves -> kept: divided by the coin's own daily-return standard deviation (the constant sqrt(30) cancels under standardise).
- Outcome: the price falls over the next 3 days, more for deeper falls -> kept: a short position held 3 bars, sized by depth.
- Verdict transfer: yes: the forecast is exactly the idea's graded depth, so a deeper-is-weaker relation in the next 3 days confirms it, and its reverse rejects it.
Forecast: One component, `VolatilityScaledReturnComponent` (period 30, vol_period 20). It gives the 30-day return in the coin's usual moves. It is standardised against its own past 60 values, then clipped at a maximum of 0. The forecast is therefore 0 whenever the coin has not fallen over 30 days. It is negative (short) after a 30-day fall, and its size grows linearly with the depth of the fall in usual moves, up to the cap of -20. It is never positive (short only).
Config: 093-01_month-fall-scaled-continuation_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 3 bars
- Main measure: The sample is the non-overlapping 3-bar grid of each window, on bars with forecast < 0, all coins pooled. On it, fit a least-squares slope of the coin's excess 3-bar forward return on the forecast. The excess return is close[t+3]/close[t] - 1 minus the coin's mean 3-bar return over all its windows. The idea predicts a positive slope: a more negative forecast (a deeper fall) comes with a lower next return.
- Supporting check: On the same grid bars, the mean excess 3-bar return must be below 0 (the short's unusual move is positive).
- Confirm: The slope's t is +2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less, meaning deeper falls are followed by stronger next days than shallow ones.
- Inconclusive: Any slope t between -2 and +2, or a confirming slope with the supporting check failing. At least 300 grid cases with forecast < 0 are needed, else inconclusive.
