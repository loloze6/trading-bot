---
idea: 091-01_falling-market-spike-give-back
brief: 091_falling-month-big-rise-fades
data-instruments: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: a one-day rise in usual daily moves, in a falling market -> kept: the profile "falling" is added by code, and the rise is the daily return over the 30-day standard deviation of daily returns, counted on up days only.
- Comparison: the rise measured against the coin's usual daily move (30-day std) -> kept
- Outcome: the coin falls over the next 3 days, more so the bigger the rise -> kept: a short graded by the rise's size, held 3 bars.
- Verdict transfer: yes: the forecast is exactly the short the idea calls for, sized by the rise in usual moves, inside the falling profile, judged over its own 3-day horizon.
Forecast: One component, VolatilityScaledReturnComponent (period 1, vol_period 30), gives the day's return divided by the standard deviation of the last 30 daily returns. It is standardised over its past 60 values (min 20), clipped at 0 so that down days give 0, then negated. The forecast is therefore 0 on down or flat days and negative on up days. Its size grows linearly with the rise in usual moves, reaching -20 at the cap. It is never positive (short only). Code keeps the book flat outside the falling profile.
Config: 091-01_falling-market-spike-give-back_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 3 bars
- Main measure: Per case (a short bet, one per 3-bar grid cell), the coin's 3-bar return from the signal bar's close minus the coin's normal 3-bar drift over all windows, in the short direction (the unusual move). Its mean and its t, with cases on the same day summed into one.
- Supporting check: Split the cases at the median absolute forecast of the cases. The mean unusual move of the larger-rise half minus that of the smaller-rise half is above 0.
- Confirm: The mean unusual move is positive with t >= 2, and the supporting check passes (the larger-rise cases give back more).
- Reject: The mean unusual move is negative with t <= -2, meaning large rises in falling markets carry on.
- Inconclusive: Any t between -2 and +2 is inconclusive, and so is a positive t >= 2 whose size check fails. Fewer than 30 distinct days with cases is also inconclusive, whatever the t.
