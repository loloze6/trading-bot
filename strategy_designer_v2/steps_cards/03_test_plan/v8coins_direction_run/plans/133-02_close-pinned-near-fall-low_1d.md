---
idea: 133-02_close-pinned-near-fall-low
brief: 133_rising-agitated-feeble-rebound-fails
data-instruments: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a sharp fall over the last three days, inside a rising, agitated market -> adapted: the regime is added by code, and the fall is a condition: the 3-day return ending 3 bars ago is at least 2 usual 3-day moves down (20-day swing).
- Comparison: how close the close stays to the fall's low over the three days after it -> kept: nearness of the close to the lowest low of the fall and the three days after it, in percent.
- Outcome: the coin falls over the next five days, more the closer the close is to the low -> kept: a short held 5 bars, sized by that nearness.
- Verdict transfer: yes: the book shorts only after sharp falls in the named regime, sized by the weakness of the rebound, so its 5-bar results answer the idea in both directions.
Forecast: The forecast is flat on every bar outside two conditions. The first is the rising, agitated regime, which code adds. The second is a sharp fall: the 3-day return ending 3 bars ago, divided by the 20-day one-bar swing times √3, is at or below -2. Inside both conditions the forecast is short. It is the close's proximity to the lowest low of the last 6 bars (the fall and the three days after it), 1/(1+D) with D the percent above that low, standardised over its past 60 values and negated. It grows towards the short cap as the close sits nearer the low, and it shrinks towards 0 as the rebound lifts the close away from the low.
Config: 133-02_close-pinned-near-fall-low_1d_config.json
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On each signal (a short bet of the forecast, read once per 5-bar grid cell), the coin's 5-bar return from the signal's close minus the coin's normal 5-bar drift, signed short. Its mean is tested with a t that takes the cases of one day together, before costs.
- Supporting check: Among the cases, the drift-adjusted 5-bar return of the half with the larger |forecast| (close nearest the low) minus that of the smaller half is below 0.
- Confirm: The mean short-signed drift-adjusted return has t ≥ 2 and the supporting check passes (difference below 0).
- Reject: The mean short-signed drift-adjusted return has t ≤ -2: after feeble rebounds the coin rises more than its normal drift.
- Inconclusive: Any t between -2 and 2, or a confirming t where the check fails. Fewer than 30 cases across all coins and windows is inconclusive whatever the t.
