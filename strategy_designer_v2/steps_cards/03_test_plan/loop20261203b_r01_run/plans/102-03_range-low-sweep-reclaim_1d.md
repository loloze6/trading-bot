---
idea: 102-03_range-low-sweep-reclaim
brief: 102_choppy-agitated-lower-wick-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy agitated market, a day's low breaks below the prior 20-day lowest low and its close comes back above that low -> kept
- Comparison: depth of the break against the average daily range of the past 20 days -> kept
- Outcome: a rise over the next 3 days, larger the deeper the break -> kept
- Verdict transfer: yes: the config builds the idea's exact event on the idea's own scale, and holds each bet for the idea's 3 days.
Forecast: The forecast uses `ReclaimedPriorLowPierceDepthComponent` with period 20 and base "mean_bar_range". It reads (prior 20-day low − today's low) / the prior 20 days' mean daily range, on a day whose low went under that prior low and whose close is back at or above it. On every other day it is 0. The pierce-and-reclaim day is the idea's condition, so it is a regime rule (component above 0 → `mean_reversion`). Every other bar is `unknown`, which is flat. Step 3's code adds the choppy agitated vetoes on top. Inside the regime, the forecast is the same depth, standardised over its own past 500 values with min_periods 120. The values are mostly zeros, so `target` is 0.3 instead of 10; otherwise every event would sit at the cap of 20 and the forecast would be on/off. This scale is set from the component's own sparsity, not from returns. A clip at 0 keeps it long only. So the forecast is positive only on a sweep-and-reclaim day. It is 0 at a break of zero depth and grows linearly with the depth in average daily ranges, up to 20. It is zero everywhere else. Each bet is held 3 bars.
Config: 102-03_range-low-sweep-reclaim_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: On case bars (a forecast rise of at least 2 points, one per 3-bar grid cell per window), the coin's 3-bar return from that close minus the coin's mean 3-bar return over all windows, before costs. The cases of one day are summed into one deviation, and the t is computed over the days.
- Supporting check: The least-squares slope of that excess 3-bar return on the case's forecast (`post_pipeline_value`) is above 0: deeper sweeps rise more.
- Confirm: Mean excess 3-bar return > 0 with t ≥ 2 over at least 30 case-days, and the slope is above 0.
- Reject: Mean excess 3-bar return < 0 with t ≤ -2 over at least 30 case-days.
- Inconclusive: Any t between -2 and 2, a confirming mean with a slope at or below 0, or fewer than 30 case-days; at least 30 case-days are required for any verdict.
