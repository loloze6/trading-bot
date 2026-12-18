---
line: 7.g patterns
backtest: 133-06.b2.b1_next-day-underrun-bounce-falling-market_1d
idea tested: 133-06.b2.b1_next-day-underrun-bounce-falling-market
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6203 USD
---
## Findings
- **F1:** The tested effect sits almost entirely on the days the whole market fell sharply against its own usual daily swing. In the lowest tenth of the other coins' average one-day move, divided by that average's 60-day swing, the next-day excess is +143 bps (t 1.83, 737 cases, 189 days), and in the next tenth it is +73 bps (t 1.50, 246 days). The other eight tenths lie between −44 and +9 bps, none with |t| above 1.2. On the raw market move, the lowest fifth gives +116 bps (t 2.50, 439 days) and the other four fifths give −60 to −1 bps.
- **F2:** On those sharp-fall days (the lowest fifth of the scaled market move), the third of coins furthest below the group gains +225 bps the next day (t 2.20, 244 days). The middle third gains +34 bps (t 0.88) and the top third +66 bps (t 1.44), so the shortfall adds to the rise only where the market fall is large.
- **F3:** The book holds a position on 42–50 % of the bars in the market-move tenths 0 to 3 and on 26 % in tenth 4. Tenths 2 to 4 give a next-day excess of only −21 to +9 bps, below the 0.34 % cost of a trade, so a large share of its trades is taken on mild down days that cannot pay.
- **F4:** Per case, the total move is +0.38 %, 1.1 times the 0.34 % cost of a trade, and the unusual move is +0.26 % (t 1.61, 1570 days), 0.8 times that cost. The F1–F2 cases, at +143 to +225 bps, are 4 to 6 times the cost.
- **F5:** In the idea's situation the next-day excess grows with the coin's own 30-day swing. By swing fifth it is −49 bps (t −0.81), +6 bps, +48 bps (t 1.70), +70 bps (t 2.38, 253 days) and +254 bps (t 1.83, 216 days).
- **F6:** The sharp-fall rebound is not steady across years. On the lowest-fifth market days it is +427 bps in 2017 (t 2.94, 48 days), +35 bps in 2018 (t 0.59), −21 bps in 2019 (t −0.40), +130 bps in 2020 (t 1.94) and +158 bps in 2021 (t 1.26).
- **F7:** One other pattern showed up: in a calm market, after the market's strongest up days (its top fifth in swings), the next-day excess is −94 bps (t −2.45, 168 days). In an agitated market the same days give +59 bps (t 1.27). Among the roughly 100 cells examined, this does not stand out from chance, so I propose no idea from it.

## Ideas
- `133-06.b2.b1.g1_laggard-rebound-after-deep-market-fall` (from F1, F2, F3, F4, F5): A coin whose one-day return falls below the other coins' average, on a day when the other coins' average one-day fall is large against that average's usual daily swing over the past two months, rises over the next day. The larger that fall, measured in usual swings, and the larger the coin's shortfall under the group, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
