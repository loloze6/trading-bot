---
idea: 091-01_up-run-length-reverses-falling
brief: 091_downtrend-up-bar-run-fades
data-instruments: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a falling market, a run of consecutive rising 4h bars that has just ended -> adapted: "just ended" becomes "on the bar whose down close ends the up run", a regime; the falling market is the brief's profile.
- Comparison: longer runs against shorter runs, length measured in hours -> kept: the run's length in bars (4 hours each) sets the short's size.
- Outcome: the coin falls over the next three days, more after longer runs -> kept: an 18-bar horizon, short only.
- Verdict transfer: yes: the test measures whether the fall over 3 days grows with the length of the ended run, which is the idea's own claim.
Forecast: The regime is active only on a bar that closes below the prior close right after one or more rising bars. `PriorDownRunOnUpCloseComponent` (side "up", count) gives the length in bars of the up run that bar ends. On every other bar the regime is null and the forecast is 0. Inside the regime the forecast is minus the run length, standardised against its own past values. Those past values are mostly zeros, because about a quarter of bars end a run. The target is therefore 2.5, so that a 1-bar run gives about -5, a 2-bar run about -10, and a 4-bar run or longer the cap of -20. The forecast is never positive (short only), and its size grows with the run's length. Each bet is held for the 18-bar horizon. The falling profile is added by code.
Config: 091-01_up-run-length-reverses-falling_4h_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 18 bars
- Main measure: Use the cases: bets of the forecast, on the non-overlapping 18-bar grid of each window. Regress each case's 18-bar return, minus the coin's normal drift, on the ended run's length (`last_history_value` of run_len). The slope's t clusters cases by day.
- Supporting check: The mean unusual move over the cases, in the short direction, is positive with t ≥ 2 (day-clustered).
- Confirm: The slope has t ≤ -2, so longer runs are followed by larger falls than the drift, and the supporting check passes.
- Reject: The slope has t ≥ +2, so longer runs are followed by smaller falls. Or the mean unusual move in the short direction has t ≤ -2.
- Inconclusive: Any slope or mean with |t| < 2, or a confirming slope whose supporting check fails. At least 100 cases on at least 60 distinct days are needed; with fewer, the result is inconclusive.
