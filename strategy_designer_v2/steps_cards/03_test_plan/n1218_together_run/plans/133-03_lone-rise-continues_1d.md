---
idea: 133-03_lone-rise-continues
brief: 133_broad-moves-revert-lone-moves-continue
data-instruments: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin rose over the last 3 days while the run's other coins were split or mostly fell -> kept: a regime holds only bars where the 3-day return is above 0 and the run's 3-day breadth (rose minus fell, share of coins) is at or below 0.
- Comparison: the share of the run's coins that rose with it, smaller is stronger -> kept: the run's 3-day breadth (`CoinsMovingTogetherComponent`), negated so that a smaller share gives a larger position.
- Outcome: the coin keeps rising over the next 5 days, more the bigger its 3-day rise -> kept: a long held 5 bars, sized by the 3-day rise and the breadth.
- Verdict transfer: yes: the test holds positions only in the idea's situation, sized by both of its strengths, and judges the 5-day rise that follows against the coin's normal drift.
Forecast: The position exists only on bars where the coin's 3-day return is above 0 and the run's 3-day breadth is at or below 0. Breadth is the mean over the last 3 days of (coins that rose minus coins that fell) divided by the coins counted. On those bars the forecast is the equal-weight mean of two parts, each standardised against its own past values (window 60, min_periods 20) and clipped at 0: - the 3-day percent return, which is positive and grows with the rise; - the negated 3-day breadth, which is 0 when the market is split and grows as more of the run's coins fell. The forecast is long only and graded in both parts: larger for a bigger lone rise against a weaker market. It is zero outside the situation.
Config: 133-03_lone-rise-continues_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The mean excess 5-bar return on cases. A case is a bar on each window's non-overlapping 5-bar grid where the forecast is above 0. The excess return is close[t+5]/close[t]-1 minus the coin's mean 5-bar return over all its windows (the return from holding the coin). Its t-statistic sums each day's cases into one.
- Supporting check: Split the cases at the median forecast. The mean excess return of the upper half minus that of the lower half must be above 0.
- Confirm: The mean excess return is above 0 with t ≥ 2, and the upper half beats the lower half.
- Reject: The mean excess return is below 0 with t ≤ -2, meaning lone rises reverse.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is t ≥ 2 when the upper half fails to beat the lower half. The test also needs at least 100 cases on at least 60 distinct days; with fewer, the result is inconclusive.
