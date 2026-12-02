---
idea: 092-01_falling-market-spike-day-two-rise
brief: 092_falling-market-big-rise-day-two-continuation
data-instruments: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a falling market, a one-day rise that is large against the coin's usual daily moves -> adapted: "after the rise" made "while the rise day is yesterday". The rise is the day's return in 20-day standard deviations, read with a 1-bar lag. The profile `falling` is kept, and a regime holds only rises of 2 or more usual moves (the convention), graded by their size inside it.
- Comparison: larger rises against smaller ones (ordinary up days carry nothing) -> kept: the book is flat below 2 usual moves, and the size of each case grows with the rise.
- Outcome: a further rise on day two, from the close of the day after the rise to the next close, larger for larger rises -> kept: the position is taken at the close of the day after the rise and held 1 bar.
- Verdict transfer: yes: the book holds exactly the day-two return after large rises in a falling market, sized by the rise.
Forecast: The indicator is the one-day return of the previous bar divided by the standard deviation of the 20 daily returns ending on that bar (VolatilityScaledReturnComponent, period 1, vol_period 20, lag 1). The regime is active only when that lagged rise is 2 usual moves or more, so the book is flat on every other bar. Inside the regime the forecast is the same value standardised over its past 60 values with target 4, because the mean absolute daily move is about 0.8 usual moves. A 2-move rise then gives about 10, 3 moves about 15, and 4 moves or more the cap of 20. The forecast is always positive (long) and grows linearly with the rise. It is zero outside the regime, and the code keeps it zero outside the falling profile.
Config: 092-01_falling-market-spike-day-two-rise_1d_config.json
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 1 bars
- Main measure: The cases are the bars with forecast > 0 (the day after a large rise in a falling market). For each case, take the next-bar return minus the coin's mean daily return over all windows. Report the mean of this excess and its t, with the cases of one day taken together.
- Supporting check: The correlation across cases between the forecast and that excess next-bar return is above 0.
- Confirm: The mean excess day-two return is positive with t ≥ 2 over at least 30 cases, and the correlation with the forecast is above 0.
- Reject: The mean excess day-two return is negative with t ≤ -2 over at least 30 cases: the jump is given back.
- Inconclusive: Any t between -2 and 2, or a confirming mean whose correlation is not above 0, or fewer than 30 cases.
