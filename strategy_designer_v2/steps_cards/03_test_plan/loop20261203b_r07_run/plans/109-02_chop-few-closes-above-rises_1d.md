---
idea: 109-02_chop-few-closes-above-rises
brief: 109_choppy-agitated-month-high-hold-rises
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 5637d829b3a4
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, agitated market, with few of the past 30 daily closes above today's close -> kept: the regime line confines the book, and the share of the prior 30 closes at or below today's close is measured.
- Comparison: fewer closes above today against more -> kept: the position grows as fewer prior closes sit above today's close.
- Outcome: the coin rises more over the next 5 days -> kept: the 5-day forward return against holding the coin, long only as the brief says.
- Verdict transfer: yes: the forecast is the idea's own count, graded, inside its regime, judged on its 5-day horizon.
Forecast: Inside the choppy, agitated regime, the forecast is `CloseRankInWindowComponent` with period 30, standardised over its past 60 values with min_periods 20. The raw value is the share of the prior 30 daily closes at or below today's close. It is 0 when every prior close of the month was higher and 1 when none was. It moves in steps of 1/30. - The value is never negative, so the forecast is long only. - It is near 0 when the close sits under the whole month's closes. - It is about +10 at the coin's usual rank, rising toward 20 as fewer of the month's closes sit above today's close. - The book holds nothing outside the regime; code adds the regime.
Config: 109-02_chop-few-closes-above-rises_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On the non-overlapping 5-bar grid of each window, take regime bars with a recorded forecast. Regress the coin's 5-bar forward return, minus that coin's mean 5-bar return over all windows, on the forecast; the measure is the slope's t.
- Supporting check: none
- Confirm: The slope of the excess 5-bar return on the forecast has t >= 2, before costs.
- Reject: The slope has t <= -2, meaning larger positions near the month high are followed by weaker returns than holding.
- Inconclusive: A slope t between -2 and 2 is inconclusive. Fewer than 100 independent 5-bar cases inside the regime, all coins together, is also inconclusive.
