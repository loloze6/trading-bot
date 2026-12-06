---
idea: 096-03_rejection-times-volume-decline
brief: 096_rising-agitated-rejected-new-high
data-instruments: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 96a8bca727d3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, a day making a new 20-day high, its upper shadow in mean 20-day ranges times its volume over its 20-day mean -> kept: the regime is added by code, and NewHighGatedUpperWickVolumeComponent is exactly this product, 0 off new-high days.
- Comparison: the shadow against the past 20 days' mean range, and the volume against its 20-day average -> kept: both bases exclude the day itself, as in the component.
- Outcome: the fall over the next 3 days grows with the product -> kept: a short position graded by the product, held 3 bars.
- Verdict transfer: yes: the forecast is the idea's own product, inside the idea's own regime, short only, judged on the 3-day fall.
Forecast: One component, NewHighGatedUpperWickVolumeComponent (period 20, base_period 20, volume_period 20). On a bar whose high beats the prior 20 highs, it is the upper shadow in prior 20-day mean ranges times the day's volume over its prior 20-day mean volume. It is 0 on every other bar. It is standardised and then negated, so the forecast is short only. - The forecast is 0 on days with no new 20-day high, and 0 on a new high with no upper shadow. - On a new high it grows more negative with the length of the shadow and with the weight of the volume. - standardise uses window 250 and min_periods 62. The component is nonzero on only about 1 bar in 21 (a random walk's chance of a new 20-bar high). A 60-bar window would often hold no new high, give a zero denominator and erase the signal. - standardise uses target 0.5 (10 / 21). Without it, a typical new-high reading would sit pinned at the -20 cap instead of being graded near -10. - The regime "rising agitated" is added by code.
Config: 096-03_rejection-times-volume-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Least-squares slope of the case's 3-bar return minus the coin's normal 3-bar drift, regressed on the case's forecast magnitude (abs forecast). A case is a signal bar (a short bet, forecast falling at least 2 points), read once per 3-bar grid cell of each window. The t is computed with the cases of one day summed together.
- Supporting check: The mean unusual move of the cases in the short direction (the drift-adjusted 3-bar fall) is above 0.
- Confirm: The slope is negative with t ≤ -2 (a larger product brings a larger fall), and the supporting check passes.
- Reject: The slope is positive with t ≥ +2 (a larger product brings a smaller fall or a rise).
- Inconclusive: Any slope with |t| < 2, or a confirming slope whose supporting check fails. Fewer than 30 cases, or cases falling on fewer than 20 distinct days, is inconclusive whatever the t.
