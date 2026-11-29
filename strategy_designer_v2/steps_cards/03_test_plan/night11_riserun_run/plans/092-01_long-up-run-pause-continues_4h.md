---
idea: 092-01_long-up-run-pause-continues
brief: 092_long-up-bar-run-pause-continues
data-instruments: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
---
Fidelity:
- Situation: the first down 4h bar that ends an unbroken run of rising bars -> adapted: the regime is active only on that bar, through `PriorDownRunOnUpCloseComponent` (side "up") >= 1; the bet is held for the horizon.
- Comparison: the more rising bars the run lasted, the larger the rise -> kept: the forecast is graded by the run's count of up bars, not by its gain.
- Outcome: the coin rises over the next three days -> kept: long-only, held 18 bars and judged against the coin's normal drift.
- Verdict transfer: yes: the test bets only on run-ending down bars, sized by run length, over the idea's own 3 days, so a confirm or a reject speaks to the idea itself.
Forecast: On every 4h bar the component counts the rising bars in the run that the current bar broke by closing lower (`PriorDownRunOnUpCloseComponent`, side "up", form "count", max_bars 30). The count is 0 on every bar that does not end an up run. The detector selects the `trending` regime only when that count is at least 1, that is, only on the first down bar after an up run; every other bar is flat. Inside the regime the count is standardised over its past 60 values, which are mostly zeros. The target is set to 1 instead of 10 so the forecast does not sit at the cap: it is about 2 for a one-bar run and grows linearly with the run's length, reaching about 20 near ten bars. It is never negative (long only), and each bet is held for 18 bars.
Config: 092-01_long-up-run-pause-continues_4h_config.json
Criterion:
- Horizon: 18 bars
- Main measure: The unusual move per case: the coin's 18-bar return from the close of each bet bar, minus the coin's mean 18-bar return over all its windows. It is taken once per 18-bar grid cell, and its t-statistic groups the cases of one day together.
- Supporting check: Among the cases, the mean unusual move of runs of 4 or more up bars minus that of runs of 1 to 2 bars, using Welch's t. The check passes if that difference is above 0.
- Confirm: The mean unusual move is positive with t >= 2, and the supporting check passes.
- Reject: The mean unusual move is negative with t <= -2.
- Inconclusive: Every other result is inconclusive, including t between -2 and 2, or t >= 2 when the longer runs do not beat the shorter ones. The test needs at least 100 cases falling on at least 30 distinct days; with fewer, it is inconclusive.
