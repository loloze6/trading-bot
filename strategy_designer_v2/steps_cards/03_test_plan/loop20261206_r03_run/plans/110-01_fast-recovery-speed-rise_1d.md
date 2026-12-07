---
idea: 110-01_fast-recovery-speed-rise
brief: 110_rising-agitated-fast-recovery-continues
data-instruments: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a sharp fall of the last few days, then the close regains its pre-fall level, in a rising agitated market -> adapted: a detector rule "a one-day fall of 2 usual moves or more within the last 5 days, and the close at or above all of the prior 5 closes", with "after" read as "while"; the code adds the regime.
- Comparison: the rise is larger the fewer days the recovery took -> replaced: no catalogue component grades the forecast by the days from the fall to the reclaim, so only another quantity could size it.
- Outcome: the coin rises over the next 5 days, long only -> kept: held for 5 bars on daily bars.
- Verdict transfer: no: without grading by recovery speed, the test cannot confirm or reject "larger the fewer days", which is the idea's core claim and one of the brief's reject conditions.
Reason: The recovery event itself can be built as a regime condition from the catalogue (`LargestScaledRiseInWindowComponent` with `side` "down", and `CloseRankInWindowComponent`). No graded component measures how fast the reclaim came. `BarsSinceLowComponent` and `PriorDownRunOnUpCloseComponent` give a few whole-day values that jump, so they are refused as forecast sources. Splitting the days into separate regime slots would make the position jump between fixed levels.
