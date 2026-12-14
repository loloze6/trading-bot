---
line: 7.b inconclusive
backtest: 039-02.d3.b1.b1.b1.g1_pinned-high-close-giveback_1d
idea tested: 039-02.d3.b1.b1.b1.g1_pinned-high-close-giveback
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2435 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar. The largest shorts' mean next-day excess return is -0.55 % (t -1.02, 102 cases on 85 days), and its supporting difference is -0.84 % (passed). The result is unclear for lack of strength, not because it points the wrong way.
- **F2:** In choppy agitated markets the effect is present and graded across the whole range. The correlation of close location with next-day excess return is -0.088 (t -2.17, 600 non-overlapping coin-days). Closes in the top fifth of the range (location above 0.8) are followed by -1.25 % (t -2.05, 76 cases), and closes in the bottom fifth by +1.52 % (t 2.67, 90 cases).
- **F3:** The effect does not grow at the very top as the plan's steep dead zone assumes. Closes at location 0.8 to 0.9 give -2.53 % (t -2.17, 30 cases), but those at 0.9 to 1.0 give only -0.42 % (t -0.65, 46 cases). The cubic grading therefore puts its largest shorts where the move is weaker, which dilutes the measured cases.
- **F4:** The effect is spread thinly rather than living in one coin or one period, so too few cases is the limit. Within choppy agitated, high closes are followed by a fall in 5 of 6 coins: ZEC -1.75 % (28 cases), LTC -1.71 % (18), BTC -0.92 % (14), ETH +0.04 % (12). Most windows with cases are negative (w14 -2.36 %, w15 -2.10 %, w17 -1.41 % on 38 cases), and none reaches significance alone.
- **F5:** The relation belongs to the brief's market and is absent in rising markets. The close-location correlation is -0.088 in choppy agitated against +0.002 in rising agitated (2,215 cases) and +0.021 in rising calm. Choppy agitated is only 6 % of the coins' days, so the test held few cases even with 12 coins.
- **F6:** Holding one day keeps the move per case barely above cost. The idea's size per case is +0.57 % unusual move (t 2.13, 316 days) and +0.42 % total, 1.9 and 1.4 times the 0.31 % cost of a trade. At 2, 3 and 5 days the top-of-range bins show no consistent fall (for example 0.9 to 1.0 at 3 days +0.92 %), so a longer horizon does not enlarge the move.

## Ideas
- `039-02.d3.b1.b1.b1.g1.b1_pinned-high-giveback-more-coins` (from F1, F2, F4, F5): In a choppy, agitated market, the nearer a coin closes to the very top of its day's high-low range, the larger its fall over the next day. The fall grows sharply as the close approaches the day's high and is negligible for closes only somewhat above the middle.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
