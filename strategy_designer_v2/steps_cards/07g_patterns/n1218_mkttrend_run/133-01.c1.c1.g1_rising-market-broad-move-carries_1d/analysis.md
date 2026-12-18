---
line: 7.g patterns
backtest: 133-01.c1.c1.g1_rising-market-broad-move-carries_1d
idea tested: 133-01.c1.c1.g1_rising-market-broad-move-carries
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5089 USD
---
## Findings
- **F1:** In choppy calm bars, the gap between a coin and the market predicts the coin's next move. The gap is the other coins' average 3-day log move minus the coin's own, scaled by its usual size. Measured the workflow's way (gap times excess 3-day forward return, summed per grid day), it gives t 2.83 on 148 independent days (253 cases), and the gap weighted by breadth gives t 2.79. The effect grows with the gap: strength per |gap| tercile is 0.002, 0.133 and 0.275 of the coin's usual 3-day move, over 84, 84 and 85 cases.
- **F2:** In choppy calm bars, the coin closes the gap by moving itself, not by the market coming back to it. The coin's 3-day return minus the other coins' runs from −1.08 % in the lowest gap quintile to +1.31 % in the highest (t 1.63 on that relative measure). Its excess return runs from −2.15 % to +2.36 %.
- **F3:** Coins ahead of a fall (gap below 0) carry more of the choppy-calm effect than coins behind a rise. When the coin had not yet followed a fall, the signed excess return is +1.83 % (t 2.99, 117 cases). When it lagged a rise, it is +0.80 % (t 1.02, 136 cases).
- **F4:** The choppy-calm laggard effect is not stable and lives only in calm, non-rising markets. By half it is t 0.83 in w1–w9 (53 days) against 2.76 in w10–w18 (95 days). By coin it ranges from BCH t 2.43, XMR 2.07 and LTC 1.66 to BTC 0.65, DOGE −0.48 and TRX −0.95. Over all trends in calm markets it gives t 2.7 (380 days), but in rising markets it is t 0.01 (426 days) and in rising agitated t −0.33.
- **F5:** Inside the rising trend, the tested broad-move signal works when agitated or unsettled, not when calm. On the grid it gives t 2.72 over 426 days in rising markets: rising agitated t 1.75 (280 days), rising with agitation unknown t 3.05 (192 days), rising calm t 0.43 (192 days). The top quintile of the scaled market move earns an excess +2.79 % (w1–w9) and +8.44 % (w10–w18) in agitated markets, against −1.66 % and −0.77 % in calm ones.
- **F6:** The book on rising days splits the same way. After a rising agitated close it earns 19.2 bps a day (t 2.75, 1,904 coin-days). After a rising calm close it earns −3.7 bps (t −0.37, 1,092 coin-days).
- **F7:** In rising markets the effect is convex, concentrated in the largest broad rises. Excess 3-day return by decile of the scaled market move is near 0 or negative in deciles 1–7 (−1.08 % to +1.81 %), then +3.36 %, +7.23 % and +1.62 % in the top three. The long-only part of the signal gives t 2.12 (216 days) in w1–w9 and 1.77 (210 days) in w10–w18.
- **F8:** Weekday returns are high late in the week but repeat an idea already held. Coin returns are high on Friday and Saturday (55.8 bps t 3.50 and 60.7 bps t 4.35, coin-days not independent). This repeats the held idea "rising market late week gain", so it is left out.

## Ideas
- `133-01.c1.c1.g1.g1_calm-chop-laggard-catches-up` (from F1, F2, F3, F4): In a calm, choppy market, the further a coin's 3-day return sits from the other coins' average 3-day return, against the usual size of that gap, the further the coin itself moves toward the others' side over the next 3 days. It rises when it trailed them and falls when it ran ahead of them.
- `133-01.c1.c1.g1.g2_agitated-rise-broad-move-carries` (from F5, F6, F7): In a rising, agitated market, the larger the run's coins' average 3-day move is against its usual 3-day swing, the further a coin moves the same way over the next 3 days: up after broad rises, down after broad falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
