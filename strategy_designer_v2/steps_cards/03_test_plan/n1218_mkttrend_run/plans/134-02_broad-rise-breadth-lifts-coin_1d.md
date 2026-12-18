---
idea: 134-02_broad-rise-breadth-lifts-coin
brief: 134_agitated-uptrend-market-push-carries
data-instruments: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: share of the run's coins that rose over the past 20 days, in a rising agitated market -> replaced: no component counts the coins with a positive 20-day return; `CoinsMovingTogetherComponent` averages daily up-minus-down breadth instead.
- Comparison: larger share against smaller share, whatever the coin's own 20-day return -> kept: the forecast would be graded by the share alone, with no term for the coin's own return.
- Outcome: the coin rises over the next 10 days -> kept: held as a 10-bar horizon on daily bars.
- Verdict transfer: no: the available breadth component averages one-day breadth, so a result on it would not judge the share of coins up over 20 days.
Reason: The idea needs the share of the run's coins whose 20-day return is positive. The other coins' closes are in the `other_coins` feed, so the data exists. No catalogue component, alone or combined, counts coins by their own 20-day return. `CoinsMovingTogetherComponent` averages daily breadth, and `MarketMoveComponent` sums the average move, which is a size and not a share.
