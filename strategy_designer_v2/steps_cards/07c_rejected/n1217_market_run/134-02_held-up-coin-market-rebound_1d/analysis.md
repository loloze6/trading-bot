---
line: 7.c no effect
backtest: 134-02_held-up-coin-market-rebound_1d
idea tested: 134-02_held-up-coin-market-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5936 USD
---
## Findings
- **F1:** The tested situation, a coin that held up while the market fell, is followed by a next-day excess return of only +0.35 % (t 1.34, 1807 cases on 818 days), while coins that fell more than the market return +0.52 % (t 1.68, 2234 cases on 825 days); by two days the held-up group is -0.13 % (t -0.26) and by five days it is -0.89 % (t -0.74), so the rebound is a one-day move that the held-up subset barely shares.
- **F2:** On market-down days, the next-day excess return grows with the depth of the market's fall against its 30-day usual swing, with slope -0.0049 per usual move (t -2.32, a deeper fall giving a larger rise), even with the coin's own standardised move in the same regression (slope -0.00002, t -0.01): the market's fall carries the rebound, not the coin's own fall.
- **F3:** By the size of the market's move (all coins, next day), falls of 1 to 1.5 usual moves are followed by +1.42 % (t 2.65, 123 days) and falls beyond 2 usual moves by +1.70 % (t 1.50, 114 days), while shallow falls (0 to 0.5 usual moves) give +0.34 % (t 1.06) and market up days give -0.36 % (t -1.92, 1193 days).
- **F4:** The rebound after a market-down day lives in agitated markets, at +0.89 % in choppy agitated (t 1.54), +0.86 % in falling agitated (t 1.56) and +0.86 % in rising agitated (t 1.72), against -0.09 %, -0.14 % and -0.29 % in the three calm regimes; for a coin's own deep fall on a market-down day it is +1.39 % when agitated (t 2.36, 170 days) against +0.20 % when calm (t 0.46, 224 days).
- **F5:** These one-day moves of about +0.9 % to +1.7 % per case in agitated markets or after deep market falls are 2.5 to 5 times the 0.34 % cost of a trade, whereas the tested held-up book's total move per case was +0.11 % (0.3 times the cost).
- **F6:** The effect is uneven across years, with the held-up group at +1.18 % in 2021 (t 2.03) but -0.65 % in 2018 (t -1.16) and -0.45 % in 2019 (t -1.11).

## Ideas
- `134-02.c1_agitated-market-fall-next-day-rebound` (from F2, F3, F4, F5): In an agitated market, on a day the crypto market as a whole falls, a coin rises over the next day, and the rise is larger the deeper the market's one-day fall is against its usual daily swing over the past 30 days.
- `134-02.c2_market-fall-depth-next-day-rebound` (from F1, F2, F3, F5): On a day the crypto market as a whole falls, a coin rises over the next day, whatever its own move that day, and the rise is larger the deeper the market's one-day fall is against its usual daily swing over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
