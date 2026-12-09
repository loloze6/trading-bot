---
line: 7.g patterns
backtest: 114-03.g2.b1.b1_young-decline-bounce-full-coin-set_1d
idea tested: 114-03.g2.b1.b1_young-decline-bounce-full-coin-set
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4348 USD
---
## Findings
- **F1:** The tested idea showed no effect in this data: on falling-market grid cells, the 10-day excess return by age of the falling state did not shrink as the state aged (uncensored ages 0–20 days: +0.49 %, t 0.21, n 39; 20–40 days: +4.48 %, t 1.34, n 18; 40–80 days: -0.43 %, n 13), and the verdict's size is +0.24 % per case (t 0.21), 0.8 times the 0.30 % cost of a trade.
- **F2:** In choppy markets, on non-overlapping 10-day grid cells, the coin's 10-day return was below its own mean in both agitation states (agitated: -3.74 %, t -2.16, 58 cases on 33 days; calm: -3.40 %, t -1.38, 56 cases on 32 days), and in 5 of the 6 coins (BCH -7.08 % t -2.77, XMR -3.90 %, BTC -3.30 %, LTC -3.19 %, ZEC -1.48 %).
- **F3:** Inside choppy markets, the 10-day fall was graded by the coin's past 30-day return: the bottom third gave -6.88 % (t -2.19, 33 cases, 18 days), the middle third -4.80 % (t -1.78) and the top third -1.44 % (t -0.74); the 20-day range position matched this (lowest third -7.14 %, t -2.12, against -0.58 % and -1.02 % for the other two).
- **F4:** The choppy stretches that followed a rising state fell most over the next 10 days (after a rising agitated state: -5.01 %, t -2.36, 39 cases on 24 days; after a rising calm state: -5.14 %, t -1.50), while choppy stretches that followed a falling agitated state rose (+2.19 %, t 1.14).
- **F5:** Next-day reversals after the largest one-day falls were strongest in falling agitated markets (+1.53 %, t 3.62, 95 coin-days) and also present in choppy markets (+1.38 %, t 2.12 clustered, 278 coin-days on 164 days); the falling agitated case is already held by 5 long strategies on the regime map.
- **F6:** In falling markets the 10-day bounce continuation the idea bets on showed up only in the agitated state's top third of 10-day rises (+4.57 %, t 2.77, 15 cases), too thin to stand out against the roughly 100 cells examined.

## Ideas
- `114-03.g2.b1.b1.g1_choppy-slide-keeps-falling` (from F2, F3, F4): In a choppy market, the larger the coin's fall over the past 30 days, the larger its further fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
