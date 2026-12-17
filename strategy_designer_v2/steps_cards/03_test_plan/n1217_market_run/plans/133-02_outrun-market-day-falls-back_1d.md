---
idea: 133-02_outrun-market-day-falls-back
brief: 133_market-gap-reverses
data-instruments: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1505deb65340
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's one-day return runs ahead of the market's average one-day move -> kept: the coin's 1-day log move minus the market's (CoinAgainstMarketComponent, period 1), and there is a position only when that gap is above zero.
- Comparison: the gap from the market's equal-weighted average move, the further ahead the larger -> kept: the gap's size, graded from 0, sets the position's size.
- Outcome: the coin falls over the next three days, more after a larger gap -> kept: a short held 3 daily bars, judged against the coin's normal 3-day drift.
- Verdict transfer: yes: the config measures exactly the coin's gap above the market's move, shorts only on a positive gap in proportion to it, and holds for the idea's three days.
Forecast: The forecast uses one indicator, CoinAgainstMarketComponent with period 1. This is the coin's log return over the bar minus the market's log return over the same bar. The market is the equal-weighted average of the 25 coins in the group. The indicator is standardised over its past 60 values (min_periods 20), so a gap of the usual size reads about 10. It is then negated and clipped at a maximum of 0. When the coin outran the market, the forecast is negative (short), and it grows in size with the gap up to the cap of -20. When the coin matched the market or fell behind it, the forecast is exactly 0 (flat). The forecast is continuous at 0, so the short position grows from nothing with the gap and has no jump. There is no regime condition, and the book never goes long.
Config: 133-02_outrun-market-day-falls-back_1d_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The cases are taken on a non-overlapping 3-bar grid within each window, on cells where the forecast is below 0. For each case, take the coin's return over the next 3 bars minus the coin's mean 3-bar return over all its windows, and count it in the short direction. Average these values weighted by the absolute forecast. The t-statistic is computed with the cases of the same day summed together.
- Supporting check: Among the same cases, fit a least-squares slope of the drift-removed 3-bar return on the forecast. The slope must be above 0, meaning a more negative forecast (a larger gap) is followed by a larger fall.
- Confirm: The weighted mean short-side excess return is above 0 with t ≥ 2, and the slope is above 0.
- Reject: The weighted mean short-side excess return is below 0 with t ≤ -2: the gap continues instead of reversing.
- Inconclusive: Any t between -2 and 2 is inconclusive. A confirming main measure with a slope at or below 0 is also inconclusive. At least 300 cases on at least 100 distinct days are required; with fewer, the result is inconclusive.
