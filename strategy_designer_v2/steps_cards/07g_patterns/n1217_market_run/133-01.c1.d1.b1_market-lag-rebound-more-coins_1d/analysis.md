---
line: 7.g patterns
backtest: 133-01.c1.d1.b1_market-lag-rebound-more-coins_1d
idea tested: 133-01.c1.d1.b1_market-lag-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4707 USD
---
## Findings
- **F1:** Across all regimes, the coin's next-day return falls as the market's own fall that day grows (the market's daily move measured in its usual 60-day size). In a day-level regression the slope on the market's down part is -0.0048 per usual move (robust t -2.54, 1812 days); the slope on its up part is +0.0026 (t 1.42). So the shared fall is partly given back, which is the opposite of the brief's claim that the shared part is not.
- **F2:** This rebound after a market-wide fall lives in rising and choppy markets, not falling ones. The down-part slope is -0.0078 (t -2.70, 1034 days) in rising, -0.0063 (t -2.73, 908 days) in choppy and -0.0017 (t -0.82, 842 days) in falling. In rising, a market rise is also followed by a coin rise (up-part slope +0.0059, t 2.18).
- **F3:** The rebound after a market fall points the same way across periods, but only over one day. The down-part slope is negative in 5 of 6 years (2020 alone t -3.63) and in 12 of 18 windows. It fades over longer holds: t -0.89 over 2 days (902 days) and +0.47 over 3 days (590 days).
- **F4:** Pooled over coin-days, the coin's next-day excess return loads on the market's move (t -7.57, n 8027) and not on the coin's own gap from the market (t 1.03). With both standardised and read per day, the gap adds nothing in rising markets (t -0.27, 1023 days) and only weakly in choppy ones (t -2.09, 895 days). The brief's gap effect is not the part that carries the next day's move.
- **F5:** In rising markets the next-day excess return is not graded by the gap. The coins that lagged most (lowest gap quintile) gain +0.84 % (t 2.41, 496 cases), but those that beat the market most (highest quintile) also gain +0.68 % (t 1.52, 515), and the middle quintiles run -0.16 % to +0.47 %. Both extremes rise, so the gain is not a reversal of the gap.
- **F6:** The tested book cannot pay with its present move. Per case, the total move is +0.24 % and the unusual move +0.09 % (t 0.58, 1500 days), against a cost of 0.34 % per trade. The market-fall effect is larger: a fall of twice the market's usual daily move implies about +1.6 % the next day in rising markets (slope -0.0078 per usual move, F2), several times that cost.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c1.d1.b1.g1_market-wide-dip-next-day-rebound` (from F1, F2, F3, F6): In a rising market, after a day on which the crypto market as a whole falls, a coin rises over the next day, and the larger the market's one-day fall measured against the market's usual one-day move, the larger the coin's rise.
- `133-01.c1.d1.b1.g2_choppy-market-dip-rebound` (from F1, F2, F3): In a choppy market, after a day on which the crypto market as a whole falls, a coin rises over the next day, and the larger the market's one-day fall measured against the market's usual one-day move, the larger the coin's rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
