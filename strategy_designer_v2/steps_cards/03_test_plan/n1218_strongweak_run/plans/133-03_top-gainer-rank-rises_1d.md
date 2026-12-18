---
idea: 133-03_top-gainer-rank-rises
brief: 133_relative-strength-carry-or-fade
data-instruments: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's place in its market's ranking by 7-day return, nearer the top larger -> replaced: the catalogue only ranks one-day moves and averages those ranks over 7 days (`CoinRankAmongCoinsComponent`); nothing ranks the 7-day return itself.
- Comparison: the other coins of its market over the same 7 days -> kept: the run's other coins are read through the `other_coins` feed.
- Outcome: the coin rises over the next 7 days, more the nearer the top -> kept: a 7-bar horizon on daily bars, graded by rank.
- Verdict transfer: no: a mean of daily ranks is not the rank of the 7-day return, so neither a confirm nor a reject would carry over to the idea.
Reason: The data is in the coin's bars and its `other_coins` feed, and a graded rank fits the config, but no component ranks a coin's 7-day return among the other coins. `CoinRankAmongCoinsComponent` averages one-day ranks, and `CoinAgainstMarketComponent` and `CoinBehindLeadersComponent` measure return gaps, not rank. Rank is not a weighted mean of these, so no composition builds it.
