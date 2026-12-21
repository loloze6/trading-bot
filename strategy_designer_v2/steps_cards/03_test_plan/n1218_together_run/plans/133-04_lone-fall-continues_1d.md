---
idea: 133-04_lone-fall-continues
brief: 133_broad-moves-revert-lone-moves-continue
data-instruments: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: fbb0c4690bf6
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: coin fell over the last 3 days while the run's other coins were split or mostly rose -> kept: a regime holds the book only while the coin's 3-day return is below 0 and the share of other coins that fell over the same 3 bars is at most one half.
- Comparison: the depth of its 3-day fall and the share of coins that fell with it -> adapted: graded inside the regime, with a larger short the deeper the fall and the fewer the coins that fell with it.
- Outcome: the coin keeps falling over the next 5 days -> kept: a short position held for 5 daily bars.
- Verdict transfer: yes: the regime is exactly the idea's situation, the short is its outcome and the grading is its stated size relation, so the test's verdict is the idea's.
Forecast: The forecast is zero outside the situation, that is unless the coin's 3-day return is below 0 and at most half of the run's other coins fell over the same 3 bars. Inside the situation it is the equal-weight mean of two parts, each standardised against its own past 60 values. The first part is the coin's 3-day percent return, which is negative there. The second part is the share of other coins that fell over 3 bars minus 0.5. It is 0 when exactly half fell and -0.5 when none fell, so it is negative or zero there. The forecast is therefore always short or zero inside the regime. The short grows as the coin's 3-day fall deepens and as fewer coins fell with it.
Config: 133-04_lone-fall-continues_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Use the non-overlapping 5-bar grid of each window and take the grid bars where forecast < 0. On each, take the coin's 5-bar return, subtract the coin's mean 5-bar return over all its windows, and negate the result (short side). Report the mean and its t, with the cases of one day summed together.
- Supporting check: On the same cases, the least-squares slope of that drift-adjusted short return on |forecast| is above 0, so deeper and lonelier falls are followed by larger further falls.
- Confirm: The mean drift-adjusted short return is above 0 with t >= 2, and the supporting slope is above 0.
- Reject: The mean drift-adjusted short return is below 0 with t <= -2, meaning lone falls reverse.
- Inconclusive: Any t between -2 and 2, or t >= 2 with a slope at or below 0. At least 100 independent grid cases are needed across coins and windows; fewer is inconclusive.
