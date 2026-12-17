---
idea: 133-01_high-funding-gap-then-falls
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's average funding rate over the last day -> replaced: on daily bars the feed gives only the day's last hourly rate, not the day's mean.
- Comparison: that rate against its own average over the past 90 days -> replaced: no composition gives the gap, because each component is standardised on its own scale and weights cannot sum to zero.
- Outcome: the price falls over the next 7 days, more the larger the gap -> kept: a graded short held 7 bars, judged against holding the coin.
- Verdict transfer: no: a test on the last print minus a separately rescaled 90-day mean measures another quantity, so neither a confirm nor a reject would carry to the idea.
Reason: The funding data is in each coin's own feed, and a graded contrarian gap fits the config's logic. No component, and no combination of components, computes the 1-day mean funding minus its 90-day mean on one scale. `FundingRateComponent` on daily bars reads only the day's last rate, and subtracting two separately standardised funding components is not the gap.
