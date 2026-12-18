---
line: 7.c no effect
backtest: 133-01_laggard-catches-broad-rise_1d
idea tested: 133-01_laggard-catches-broad-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4628 USD
---
## Findings
- **F1:** Laggards did not catch up after a broad rise. On the 5-day grid after a broad up move, laggards beat their drift by +0.80 % (t 0.89, 231 days) and leaders by +1.52 % (t 1.26, 219 days). The laggard's 5-day move relative to the market's average was about 0 in every size tercile of the rise (+0.16 %, +0.20 %, −0.02 %).
- **F2:** What moved the laggard was the market itself continuing, not the gap closing. After a broad rise the run's coins kept rising over the next 5 days by +1.8 % to +2.6 % on average. The laggard's total move (+2.6 % to +3.3 %) tracks that continuation, while its move relative to the market stays near 0.
- **F3:** Across every coin, the 5-day move beyond drift rises with the size of the run's 3-day move against its usual swing. By quintile of that ratio it goes −1.37 %, −1.56 %, +1.13 %, +1.38 %, +2.85 % (t −0.83, −1.44, 0.72, 1.19, 1.46; 70–82 days each). In a rising regime the spread is wider: −1.99 % (t −1.36) in the bottom quintile against +5.83 % (t 1.63, 53 days) in the top.
- **F4:** After a broad 3-day fall, coins kept falling relative to their drift whether they led or lagged. Over 5 days leaders moved −2.16 % (t −2.34, 197 days) and laggards −1.53 % (t −1.62, 191 days). All five gap quintiles of the down move were negative (−1.20 % to −2.68 %), so a laggard does not hold its ground.
- **F5:** The tested laggard-after-a-rise situation pays only in a rising, agitated market, and more over 10 days than 5:
- **F6:** The plan's own grading by breadth and by gap points the wrong way. Laggards' 5-day excess fell across breadth terciles (+1.68 %, +0.48 %, −0.21 %), and the gap quintiles show no order (+0.68 %, +1.45 %, −0.51 %, +1.33 %, +2.93 %). The result also swings by year (2017 +4.76 %, 2018 −2.64 %).
- **F7:** The trade cost is small against the continuation move. One trade cost 0.32 %, while the market-continuation moves in F3 and F5 are 1.4 % to 13 % per case in total, so a book on the continuation is not capped by cost the way the 0.23 % unusual move of the tested idea is.

## Ideas
- `133-01.c1_coins-follow-broad-common-moves` (from F2, F3, F4, F7): When the run's coins have moved together over the last 3 days, a coin moves the same way as that common move over the next 5 days. The move is larger the bigger the coins' average 3-day move is against its usual 3-day swing.
- `133-01.c2_laggard-rises-in-agitated-uptrend` (from F5, F3, F2): In a rising, agitated market, when most of the run's coins have risen together over the last 3 days and this coin has risen less than their average, it rises over the next 10 days. The rise is larger the bigger the average 3-day rise is against the market's usual 3-day swing.
- `133-01.c3_broad-falls-keep-going` (from F4, F2): After most of the run's coins have fallen together over the last 3 days, a coin falls over the next 5 days. The fall is larger the more of the coins took part in the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
