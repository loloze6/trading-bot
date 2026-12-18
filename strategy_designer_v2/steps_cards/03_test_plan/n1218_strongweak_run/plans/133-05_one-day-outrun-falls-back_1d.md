---
idea: 133-05_one-day-outrun-falls-back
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
- Situation: a coin's one-day return above the other coins' average one-day return -> kept: `CoinAgainstMarketComponent` over 1 bar; its average counts the coin itself, which only scales the gap by a fixed factor that `standardise` removes.
- Comparison: the average one-day return of the other coins in its market -> kept: the equal-weighted mean of the run's coins' one-day log moves, from the `other_coins` feed.
- Outcome: the coin falls over the next 2 days, more the larger the jump -> kept: a short position graded by the gap, held 2 bars.
- Verdict transfer: yes: the forecast is the idea's own gap, graded, short only above the group, held over the idea's 2-day horizon.
Forecast: The forecast is built from one component, the coin's one-day log return minus the average one-day log move of the run's coins (`CoinAgainstMarketComponent`, period 1). It is standardised over its past 60 values (window 60, min_periods 20), which puts an average gap at about 10. It is then negated and clipped at a maximum of 0. The forecast is negative (short) when the coin beat the group that day, and it grows linearly with the size of that outrun, up to the cap of -20. It is 0 when the coin matched or lagged the group. It is never long.
Config: 133-05_one-day-outrun-falls-back_1d_config.json
Criterion:
- Horizon: 2 bars
- Main measure: The unusual move of the idea's cases, read in the short direction. A case is a short bet: the forecast falls by 2 points or more. Cases are read on each window's non-overlapping 2-bar grid. For each case, take minus the coin's 2-bar return from the signal bar's close, then subtract minus the coin's normal 2-bar drift (holding the coin). Report the mean of these values and its t, with the cases of one day summed together.
- Supporting check: The case's unusual move must grow with the size of the bet. The least-squares slope of the unusual move on |forecast| at the signal bar, over all cases, must be above 0.
- Confirm: The mean unusual move is positive (the coin falls more than its drift) with a t of 2 or more, and the slope on |forecast| is above 0.
- Reject: The mean unusual move is negative (the coin keeps rising beyond its drift) with a t of -2 or less.
- Inconclusive: Any t between -2 and 2, or a confirming t with a slope of 0 or below. Fewer than 100 distinct days carrying cases, across all coins and windows, is also inconclusive whatever the t.
