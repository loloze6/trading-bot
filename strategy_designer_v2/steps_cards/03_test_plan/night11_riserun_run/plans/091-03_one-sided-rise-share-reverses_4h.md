---
idea: 091-03_one-sided-rise-share-reverses
brief: 091_downtrend-up-bar-run-fades
data-instruments: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 6273076d1c09
---
Fidelity:
- Situation: a falling market, and the coin rose over the past day (6 bars), with a large share of rising 4h bars -> replaced: no component counts the share of up bars in a window.
- Comparison: rises with fewer down bars mixed in against rises with more -> kept: graded by that share, once it can be computed.
- Outcome: the coin falls over the next three days (18 bars), short -> kept.
- Verdict transfer: no: the only nearby components measure something else, so neither a confirm nor a reject would carry back to the idea.
Reason: Every input is in the coin's closes: the falling profile, the past day's rise (a regime rule on `PriceEvolutionComponent` with period 6) and the 3-day short. What is missing is the idea's strength, the share of the past day's 4h bars that closed up. The candidates measure other things: `UpCloseStreakLengthComponent` (only the consecutive run ending now), `UpDayVolumeShareComponent` and `DownDayVolumeShareComponent` (volume-weighted, not a count), and `TopGainsShareOfRiseComponent` and `LossShareBeyondLargestComponent` (concentration of the moves). No weighted combination of these counts up bars.
