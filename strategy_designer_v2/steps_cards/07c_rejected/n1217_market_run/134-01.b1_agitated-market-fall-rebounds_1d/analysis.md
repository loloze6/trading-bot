---
line: 7.c no effect
backtest: 134-01.b1_agitated-market-fall-rebounds_1d
idea tested: 134-01.b1_agitated-market-fall-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5325 USD
---
## Findings
- **F1:** In the agitated regime, the plain mean next-day excess return after a market down day is +0.77 % (t 2.10 by day, 865 cases, 394 days), but it does not grow with the fall's depth. The Spearman correlation of depth and next-day excess is −0.002. By depth in usual market moves, the means are +0.77 % (0 to −0.75), +0.66 % (−0.75 to −1.5) and +0.53 % (−1.5 to −2.5). Only the deepest bucket stands out, at +1.73 % (below −2.5; t 2.19, 53 cases, 32 days). The weighting by depth adds nothing (+0.76 % weighted against +0.77 % plain), and on all windows the step-5 test gives t 0.75.
- **F2:** In the calm regime the market-wide fall continues instead of rebounding. The coin's excess return over the next 10 days is −4.29 % (t −2.31 by day, 111 non-overlapping cases, 55 days), over 5 days −1.63 % (t −1.58, 212 cases), and over 1 day −0.14 % (t −0.61, 968 cases). Over the same horizons the agitated regime gives +0.99 %, +0.16 % and +0.77 %.
- **F3:** The rebound sits in the non-rising agitated trends. After a market fall the next-day excess is +1.11 % in falling agitated (t 1.82 by day, 151 cases, 66 days) and +1.10 % in choppy agitated (t 1.68, 212 cases, 133 days). In rising agitated it is only +0.52 % (t 1.21, 502 cases, 306 days), and in falling calm it is −0.22 % (502 cases). This matches the brief's lean: strongest in falling or agitated markets, weakest in rising, crowded ones.
- **F4:** Over all regimes, the next-day excess depends on the year. It is negative after market falls in 2016 (−0.40 %, 154 cases), 2018 (−0.47 %, 273) and 2019 (−0.33 %, 447). It is positive in 2020 (+0.63 %, 491) and 2021 (+0.80 %, 745). In the agitated regime every year is positive, but only 2020 reaches t 2.01.
- **F5:** Within agitated market falls, the coins that fell more than the market rebounded most. The fell-more third gained +1.22 % the next day (t 2.39, 288 cases). The middle third gained +0.35 % (t 0.87) and the fell-less third +0.72 % (t 1.48). The brief's claim that only the shared fall carries the rebound is not clean.
- **F6:** The idea's size is below the cost of a trade. The total move per case is +0.25 %, against a cost of 0.34 % per trade (0.7 times the cost). The unusual move is +0.16 % (t 0.65, 692 days, strength 0.029). Only the deepest agitated falls (F1, +1.73 %) and the calm 10-day continuation (F2, −4.29 %) carry moves several times the cost.

## Ideas
- `134-01.b1.c1_calm-market-fall-continues` (from F2, F6): After a day on which the crypto market as a whole falls, while the coin is in a calm market, the coin keeps falling over the next 10 days, and the fall is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days.
- `134-01.b1.c2_falling-agitated-fall-rebounds` (from F1, F3, F6): After a day on which the crypto market as a whole falls, the coin rises over the next day, and the rise is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days, only while the coin is in a falling, agitated market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
