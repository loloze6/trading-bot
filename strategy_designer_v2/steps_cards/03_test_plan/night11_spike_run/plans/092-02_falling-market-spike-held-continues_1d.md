---
idea: 092-02_falling-market-spike-held-continues
brief: 092_falling-market-big-rise-day-two-continuation
data-instruments: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a falling market, the day after a one-day rise that is large against the coin's usual daily moves -> kept: the profile "falling" is added by code, and a regime holds the bars whose previous day's return is at least 2 usual daily moves (20-day standard deviation, convention).
- Comparison: how well the next day holds the gain, together with the size of the rise -> kept: the two-day return from the close before the rise to the close of the next day, in usual moves, graded inside the regime.
- Outcome: the one-day return on the second day after the rise, upward -> kept: the return from the next day's close over 1 bar.
- Verdict transfer: yes: the book holds only on post-spike days in a falling market, sized by the rise kept through day one, and is judged on the day-two return.
Forecast: The forecast exists only when two conditions hold. The coin is in the falling profile, and yesterday's one-day return, in units of its 20-day standard deviation of daily returns, is at least 2. On those bars the forecast is the return of the last two days (close[t]/close[t-2]-1) in usual moves (VolatilityScaledReturnComponent, period 2, vol_period 20), standardised (window 60, min 20) and clipped at 0. It grows with the size of the rise and with how much of it today kept. It is near 0 when today gave the gain back entirely, and capped at 20. It is zero on every other bar, and it is long only.
Config: 092-02_falling-market-spike-held-continues_1d_config.json
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 1 bar
- Main measure: On the regime bars (regime "trending" inside the profile), take the next-day return close[t+1]/close[t]-1 minus the coin's mean daily return over all windows. Compare the cases whose held_rise post_pipeline_value is at or above the median of those cases with the ones below it, using Welch's t (upper minus lower).
- Supporting check: The mean excess next-day return (over the coin's mean daily return) of the regime bars with forecast > 0 is above 0.
- Confirm: Welch t ≥ 2 (upper half minus lower half), and the supporting check passes.
- Reject: Welch t ≤ -2, meaning a better-held rise is followed by a smaller day-two return.
- Inconclusive: A t between -2 and 2, or a confirming t with a failed check, decides nothing. So do fewer than 60 regime cases, or fewer than 30 in either half.
