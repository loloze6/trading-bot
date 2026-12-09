---
line: 7.b inconclusive
backtest: 114-02.g1.b1_sharp-fall-rebound-more-coins_1d
idea tested: 114-02.g1.b1_sharp-fall-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3698 USD
---
## Findings
- **F1:** The tested slope is on the idea's side but short of the bar (t 1.28, 1,929 cases with forecast > 0 on 911 days), and in my rebuild every rising regime shows the same positive slope of next-day excess return on the scaled fall: rising calm +82 bp per usual move (t 2.57, 723 bars, 427 days), rising agitated +72 bp (t 1.84, 1,189 bars, 552 days) and rising unknown +109 bp (t 1.75, 493 bars).
- **F2:** Taken together, the rising trend gives t 3.28 in windows w10–w18 (+92 bp, 2,080 bars, 631 days), but only t 0.26 in w1–w9 (325 bars); the earlier windows are too few to show the effect.
- **F3:** The slope is positive on all 7 coins of the record in the rising trend (ADA t 2.56, TRX t 2.92, XMR t 2.27, ATOM 1.65, ETH 1.37, DOGE 0.67, BCH 0.85), so the effect is broad and small, not carried by one coin.
- **F4:** Falls larger than one usual move are followed by excess returns in both agitation states of the rising trend (agitated +133 bp, t 2.25, 140 cases; calm +149 bp, t 2.84, 87 cases), while choppy calm is negative (−64 bp, t −0.57); the effect follows the rising trend, not the agitation.
- **F5:** The record holds only 7 coins (ADA, ATOM, BCH, DOGE, ETH, TRX, XMR), and in the explore half they give 1,189 rising-agitated bars; the 19 coins of folds A–D (BTC, LTC, XRP, ZEC, LINK, SOL, AVAX and others) were not used, so more data is available.
- **F6:** Holding longer does not help: the mean excess move after falls in rising agitated is +33 bp over 2 days (t 0.64), +49 bp over 3 days (t 0.79) and +56 bp over 5 days (t 0.74), against +0.25 % unusual (+0.35 % total) over 1 day, which is about one trade's cost of 0.34 %.
- **F7:** The brief's own turn-of-month effect is weak here: across all regimes, days at the turn earn +9.8 bp against +1.8 bp on other days (t 0.28, 564 bars), and in the rising trend the first 3 days of a month are negative (−40 bp, t −0.83).

## Ideas
- `114-02.g1.b1.b1_sharp-fall-rebound-all-coins` (from F1, F3, F5): In a rising, agitated market, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next day.
- `114-02.g1.b1.b2_sharp-fall-rebound-rising-market` (from F1, F2, F4): In a rising market, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
