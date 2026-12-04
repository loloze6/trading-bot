---
idea: 107-02_deep-thin-fall-rebound
brief: 107_choppy-calm-quiet-dip-recovers
data-instruments: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, a 3-day fall divided by 3-day volume against its 20-day average -> kept: 3-day fall (in the coin's usual 3-day moves) times prior 20-day mean volume over 3-day mean volume, inside the brief's regime.
- Comparison: falls on lighter volume against falls of the same size on heavier volume -> kept: the volume ratio divides the fall, so lighter volume gives a larger reading.
- Outcome: the price rises over the next 5 days, more the larger the reading -> kept: long, graded by the reading, held 5 bars.
- Verdict transfer: yes: the forecast is the idea's own ratio inside its regime, and the test checks whether 5-day gains grow with it.
Forecast: One component, ThinVolumeScaledReturnComponent, with period 3, window 20, volume_period 3, base_near 3 and base_far 22. It gives the 3-day return, counted in the coin's usual 3-day moves over the last 20 bars, times the mean volume of the 20 bars before them (t-22..t-3) divided by the mean volume of the last 3 bars. It is standardised over its past 60 values and negated, so a fall reads positive. It is then clipped at 0 (long only). The forecast is zero after a 3-day rise. After a fall it is positive, and it grows with the depth of the fall and with how light the 3-day volume is against the 20-day average. Outside choppy calm the code-added regime keeps the book flat.
Config: 107-02_deep-thin-fall-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope of each case's 5-bar forward return on the forecast. - Cases are the bars at positions 0, 5, 10, ... of each window that have `regime_trend` choppy, `regime_agitation` calm and a forecast above 0. - The return is close[t+5]/close[t]-1 minus the coin's mean 5-bar return over all its windows. - The t is that of the regression slope (the slope over its standard error).
- Supporting check: The mean of the same excess 5-bar returns over all cases with a forecast above 0 is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less: gains shrink as the fall gets deeper and lighter.
- Inconclusive: A slope t between -2 and 2, or a slope t of 2 or more with a mean excess return at or below 0. Also any result with fewer than 30 cases.
