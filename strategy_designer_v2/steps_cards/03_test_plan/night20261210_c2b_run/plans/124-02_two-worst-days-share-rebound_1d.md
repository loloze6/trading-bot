---
idea: 124-02_two-worst-days-share-rebound
brief: 124_concentrated-fall-burst-rebound
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 783ef515fd2a
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling agitated market, the close is down over the last 10 days -> kept: the regime line confines the book, and the component is exactly 0 unless close[t] < close[t-10].
- Comparison: the share of the 10-day fall made by its two worst daily sessions together -> kept: TopLossesShareOfFallComponent (period 10, k 2, "share") is the two largest one-day losses over the net 10-day fall.
- Outcome: the larger that share, the more the coin rises over the next 5 days -> kept: a long position graded by the share, held 5 daily bars.
- Verdict transfer: yes: the forecast is the idea's own share inside its own situation, so a graded gain over 5 days confirms it and a graded loss rejects it.
Forecast: The forecast comes from one indicator, TopLossesShareOfFallComponent with period 10, k 2 and form "share". On a bar whose close is below the close 10 days earlier, it is the sum of the two largest one-day price drops in those 10 days divided by the net 10-day fall. On every other bar it is 0. The value is standardised against its own past 60 values (target 10, cap 20) and clipped at 0, because the brief is long only. So the forecast is 0 when the coin has not fallen over 10 days. During a fall it is positive, and it grows as more of the fall sits in the two worst sessions. The code adds the regime, so outside falling agitated bars the forecast is 0.
Config: 124-02_two-worst-days-share-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope of the 5-bar forward return on the forecast, for a coin in excess of its mean 5-bar return over all windows. Cases are the bars with forecast > 0 on each window's non-overlapping 5-bar grid. The slope is pooled over coins, before costs, and given with its t and the number of cases.
- Supporting check: On the same grid, the mean excess 5-bar return of the cases with forecast > 0 minus the mean on regime bars with forecast 0 (ordinary days in the same market). The check passes when this difference is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes, with at least 30 cases.
- Reject: The slope's t is -2 or less, with at least 30 cases.
- Inconclusive: Any slope t between -2 and 2, or a confirming slope whose supporting check fails. Fewer than 30 cases with forecast > 0 on the grid is also inconclusive.
