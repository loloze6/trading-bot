---
idea: 123-03_lower-highs-delayed-fall
brief: 123_lower-highs-spread-the-decline
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a run of consecutive lower daily highs in a falling, agitated market -> adapted: the run's length (lower highs ending on the signal day) is the graded forecast; the regime is added by code.
- Comparison: longer runs against shorter runs -> kept: the position grows with the run's length.
- Outcome: a fall from the close one day after the signal to the close seven days after -> kept: the signal is read with a one-bar lag, and the short is held 6 bars from that close.
- Verdict transfer: yes: the test bets on exactly the window the idea names, and sizes the bet by the run length the idea grades.
Forecast: The forecast is the number of consecutive daily highs below the prior day's high, counting back from yesterday (the signal day), capped at 30. It uses `UpCloseStreakLengthComponent` with side "down", source "high", lag 1 and base "none". This count is standardised against its own past 60 values and negated, so the forecast is short only. It is 0 when yesterday's high was not lower than the high before it, and grows more negative with each further lower high in the run. Outside the falling, agitated regime the code keeps the book flat. The short is opened at the close one day after the signal and held 6 bars, to the close seven days after the signal.
Config: 123-03_lower-highs-delayed-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 6 bars
- Main measure: The cases are the bars where the forecast is below 0, taken on each window's non-overlapping 6-bar grid. For each case, take the coin's return over the next 6 bars minus its normal 6-bar drift (its mean 6-bar return over all windows), sign-flipped so that a fall counts as positive. Regress this excess fall on the case's absolute forecast. The measure is the slope's t, with cases on the same day summed together.
- Supporting check: The mean excess fall over all the cases (the unusual move in the short direction) is above 0.
- Confirm: The idea is confirmed when the slope's t is 2 or more, with at least 30 cases on at least 20 distinct days, and the supporting check passes.
- Reject: The idea is rejected when the slope's t is -2 or less, with at least 30 cases on at least 20 distinct days.
- Inconclusive: Any slope t between -2 and 2 is inconclusive, as is a t of 2 or more with a mean excess fall at or below 0. So is any result from fewer than 30 cases, or from cases on fewer than 20 distinct days.
