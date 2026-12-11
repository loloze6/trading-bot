---
idea: 123-02_lower-highs-count-weekly-fall
brief: 123_lower-highs-spread-the-decline
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, many of the last 10 days with a high below the prior day's high -> kept: the regime is added by code, and the forecast is the share of the last 10 days with a lower high.
- Comparison: more lower highs against fewer, within the same market -> kept: the position is graded by the count, and the measure compares outcomes across counts.
- Outcome: a larger fall over the next 7 days, spread over the days rather than all on the next day -> kept: the horizon is 7 bars, and a check looks at days 2 to 7.
- Verdict transfer: yes: the test grades a short position by the count of lower highs inside the named regime and judges the 7-day fall against that count.
Forecast: The forecast uses one component, `UpBarShareOfRiseComponent`, with `period` 10, `gate` "none", `form` "share", `source` "high" and `side` "down". It is the share of the last 10 days whose high was below the prior day's high, from 0 to 1. The share is standardised against its own past 60 values (target 10) and then negated, so the forecast is short only. It is 0 when no day of the 10 made a lower high, and grows more negative as the count rises, about -10 at the usual count and up to -20 at the cap. The regime (falling agitated) is added by code and keeps the book flat outside it.
Config: 123-02_lower-highs-count-weekly-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: The data are in-regime bars on a non-overlapping 7-bar grid per window, all coins pooled. For each bar, take the short gain: minus the coin's 7-day return from that bar's close, minus the short gain of holding the coin, which is the coin's mean 7-day return over all windows. Regress this drift-adjusted short gain on the size of the forecast (|forecast|) and read the slope's t.
- Supporting check: The same slope, measured on the return from close[t+1] to close[t+7] (the decline after the next day), is above 0.
- Confirm: The confirm needs two results. The main slope is positive with t ≥ 2, over at least 100 cases. The supporting slope on days 2 to 7 is above 0.
- Reject: The main slope is negative with t ≤ -2, over at least 100 cases. Larger counts of lower highs then bring smaller falls or rises.
- Inconclusive: These results are inconclusive: - a main slope with |t| < 2; - a confirming main slope whose days-2-to-7 slope is not above 0; - fewer than 100 non-overlapping in-regime cases.
