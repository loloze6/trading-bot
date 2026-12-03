---
idea: 102-02_close-far-above-low
brief: 102_choppy-calm-lower-wick-rises
data-instruments: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, a day whose low lies far below its close, as a share of the day's high-to-low range -> kept: the close's place in the day's range, (close − low) / (high − low). "Far below" is a regime rule at the upper third of the range, the usual convention. The header adds the choppy-calm regime.
- Comparison: the larger the share bought back from the low, the larger the rise -> kept: inside the situation the forecast grows with that share.
- Outcome: the price rises over the next 3 days -> kept: a long position held 3 bars on 1d bars.
- Verdict transfer: yes: the test measures the idea's own share, inside its own situation, over its own horizon, long only.
Forecast: One component, `CloseLocationInRangeComponent` (`reference` "low"), gives (close − low) / (high − low) for the day. A rule on that same reading in the regime detector selects the bars where it is at least 0.667, so the close sits in the upper third of the day's range. The header's choppy-calm regime is added by code. On every other bar the forecast is 0. Inside the situation, the share is standardised against its own past 60 values (about +10 at its usual size of about 0.5). This puts the forecast at about +13 at a share of 0.67, rising to about +20 with the close at the day's high. A clip at 0 keeps it long only. So the forecast is positive only in the situation and grows with the share bought back.
Config: 102-02_close-far-above-low_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Each case is a signal (a forecast rise of at least 2 points), counted once per 3-bar grid cell of each window. For each case, take the coin's 3-bar return from the signal bar's close minus the coin's mean 3-bar return over all its windows (holding the coin). The measure is the mean of these excess returns before costs, with its t; cases on the same day are summed into one.
- Supporting check: Regress the cases' excess 3-bar return on the forecast at the signal bar. The check passes when the slope is positive (a larger share brings a larger rise).
- Confirm: The mean excess 3-bar return is above 0 with t ≥ 2, on at least 30 independent days of cases, and the supporting slope is positive.
- Reject: The mean excess 3-bar return is below 0 with t ≤ −2, on at least 30 independent days of cases.
- Inconclusive: Any t between −2 and 2 is inconclusive. So is a confirming mean whose slope is not positive, or fewer than 30 independent days of cases.
