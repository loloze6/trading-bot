---
idea: 133-04_bottom-loser-rank-falls
brief: 133_relative-strength-carry-or-fade
data-instruments: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's rank among its market's coins by 7-day return, the lower the stronger -> replaced: by `CoinRankAmongCoinsComponent`, which averages the coin's one-day ranks over 7 days, not the rank of its 7-day return.
- Comparison: the other coins of its market over the same 7 days -> kept: the run's other coins, through the `other_coins` feed.
- Outcome: the coin falls over the next 7 days, more the nearer the bottom -> kept: a short graded by the rank, held 7 bars.
- Verdict transfer: no: a mean of daily ranks can differ widely from the 7-day return rank, for example when one large day drives the week, so the verdict would not be about the idea.
Reason: The coin's and the other coins' closes are in the `other_coins` feed, and a graded rank would fit as a strategies component. No catalogue component ranks the coin's 7-day return among the others' 7-day returns. `CoinRankAmongCoinsComponent` averages one-bar ranks, `CoinAgainstMarketComponent` measures the move against the average rather than a place in a ranking, and a weighted mean of components cannot build a rank of period returns.
