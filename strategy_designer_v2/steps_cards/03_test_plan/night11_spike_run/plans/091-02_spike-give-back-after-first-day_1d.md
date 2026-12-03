---
idea: 091-02_spike-give-back-after-first-day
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
- Situation: in a falling market, a one-day rise measured in usual daily moves (return over the 30-day std of daily returns) -> kept: the rise day's return over the 30-day std of the returns ending that day, read one bar later; the falling market is the header's profile.
- Comparison: larger rises against smaller ones (the give-back grows with the rise) -> kept: the short is graded by the rise's size in usual moves.
- Outcome: the coin falls from the close of the day after the rise to 4 days after it -> kept: short from the close of the day after, held 3 bars.
- Verdict transfer: yes: the situation, its size, its timing and the 3-day give-back are measured as the idea states them.
Forecast: One component, `VolatilityScaledReturnComponent` with `period` 1, `vol_period` 30 and `lag` 1. On each day it reads yesterday's return divided by the standard deviation of the 30 daily returns ending yesterday. That value is standardised over its past 60 values (minimum 20). It is clipped at 0 so only rises count, then negated. The forecast is short only. It is zero after a down day or a flat day. It is more negative the larger yesterday's rise was in usual moves, up to -20. The position is opened at the close of the day after the rise. The header's profile ("falling") is added by code, so the book is flat outside a falling market.
Config: 091-02_spike-give-back-after-first-day_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 3 bars
- Main measure: The unusual move per case. A case is a short bet: the forecast falls by at least 2 points on the short side, read once per 3-bar grid cell. The unusual move is the coin's 3-bar return from the case bar's close, minus the coin's normal 3-bar drift over all windows, with its sign flipped so that a fall is positive. Its mean is tested with a t, with cases on the same day pooled into one.
- Supporting check: Split the cases by the size of the forecast at the case bar. The mean unusual move of the larger half minus that of the smaller half is tested with Welch's t.
- Confirm: The main measure's mean unusual move is positive with t >= 2, and the check's difference is positive with Welch t >= 1.5.
- Reject: The main measure's mean unusual move is negative with t <= -2: cases rise more than the drift. Or the check's difference is negative with Welch t <= -1.5: larger rises are given back less.
- Inconclusive: Any other result. That includes a main t between -2 and 2, and a confirmed main measure with a check t between -1.5 and 1.5. The test needs at least 100 cases falling on at least 60 distinct days; with fewer, it is inconclusive.
