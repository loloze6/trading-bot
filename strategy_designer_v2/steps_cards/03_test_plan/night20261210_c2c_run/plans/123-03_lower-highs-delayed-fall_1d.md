---
idea: 123-03_lower-highs-delayed-fall
brief: 123_lower-highs-spread-the-decline
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling agitated market, a run of consecutive lower daily highs, longer is stronger -> replaced: no component counts lower highs; the nearest counts lower closes, a different quantity
- Comparison: longer runs against shorter runs, and against other days of the same market -> kept: the graded size compares run lengths inside the regime
- Outcome: the coin falls from the close one day after the signal to the close seven days after it -> replaced: no component delays a run count, so a position opened at the signal's close also earns day 1, which the idea excludes
- Verdict transfer: no: a test on lower-close runs held from the signal's close would not confirm or reject a claim about lower-high runs measured from day 1 to day 7.
Reason: The run length of consecutive lower daily highs comes only from the coin's own `high` column, and the config could hold it as a graded short inside the falling agitated regime. But no catalogue component counts a streak of lower highs, and none combine to do it: `UpCloseStreakLengthComponent` and `DownStreakLossInUsualMovesComponent` read closes, and `HighAbovePriorHighComponent` reads only one bar. Nothing can delay such a count by one bar to start the outcome at the close one day after the signal.
