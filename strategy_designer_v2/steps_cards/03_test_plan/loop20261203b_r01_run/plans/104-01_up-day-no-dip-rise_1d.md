---
idea: 104-01_up-day-no-dip-rise
brief: 104_choppy-agitated-no-dip-up-day-continues
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: an up day in a choppy, agitated market -> kept: the regime line covers choppy agitated, and a detector rule keeps only bars that close above their open.
- Comparison: the distance from the day's open down to its low, against the coin's 20-day average daily range -> kept: the lower wick (open minus low on an up day) over the mean range of the last 20 days.
- Outcome: the smaller that dip, the larger the rise over the next 3 days -> kept: the long position grows as the dip shrinks and is held 3 bars.
- Verdict transfer: yes: up days in the regime whose larger positions (shallower dips) earn more over 3 days confirm the idea, and earning less refutes it.
Forecast: The forecast is computed only on up days (close above open) inside the choppy agitated regime, and is 0 on every other bar. Its input is the day's lower shadow in 20-day mean daily ranges (`LowerWickComponent`, relative_to "range", base_period 20). On an up day that shadow is the open-to-low dip. It is standardised over its past 60 values (about 10 at a usual dip, capped at 20). A constant of +10 with weight 2 is added and the standardised dip is subtracted with weight -1, so the forecast is 20 minus the standardised dip. It is 20 (fully long, at the cap) when the day never dipped below its open, about 10 at a usual dip, and 0 at twice the usual dip or more. It falls continuously as the dip deepens and is never negative, which keeps it long only.
Config: 104-01_up-day-no-dip-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Take the cases: forecast rises of at least 2 points, read once per 3-bar grid cell of each window. For each case, take the coin's 3-day return from the signal bar's close minus the coin's mean 3-day return over all windows. Compare the cases in the top third of forecast (shallowest dips) with those in the bottom third (deepest dips), as a Welch t on the difference top minus bottom.
- Supporting check: The forecast-weighted mean of the cases' excess 3-day return is above 0.
- Confirm: Welch t of top minus bottom third is 2 or more, and the supporting check passes.
- Reject: Welch t of top minus bottom third is -2 or less.
- Inconclusive: A t between -2 and 2, or a t of 2 or more with the check failing, is inconclusive. Fewer than 30 cases in either third is also inconclusive.
