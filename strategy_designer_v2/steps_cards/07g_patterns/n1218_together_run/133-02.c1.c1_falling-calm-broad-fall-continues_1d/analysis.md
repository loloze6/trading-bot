---
line: 7.g patterns
backtest: 133-02.c1.c1_falling-calm-broad-fall-continues_1d
idea tested: 133-02.c1.c1_falling-calm-broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4745 USD
---
## Findings
- **F1:** The coin rebounds after a lone fall, the opposite of what the brief expects. When a coin fell over 3 days while at most 20 % of the other coins fell, its move over the next 10 days, signed as a continuation of its fall, was -9.49 % against its drift (18 cases on 17 days, t by day -2.29). Over 5 days it was -4.25 % (35 cases on 34 days, t by day -2.09). With the band at one third of the coins, the 10-day figure was -9.46 % (26 cases, t -3.07).
- **F2:** The lone-fall rebound repeats across coins and years. Over 10 days it was -13.9 % on BCH (5 cases, t -2.23), -13.1 % on LTC (7 cases, t -1.40) and -8.0 % on XMR (8 cases, t -4.47), with DOGE the only exception (+4.7 %, 4 cases). It was negative in 2017, 2019, 2020 and 2021; 2020 was the clearest year (-14.0 %, t -2.76).
- **F3:** The rebound grows with the size of the coin's own fall, measured against its 30-day swing. After the larger half of lone falls, the coin moved -11.5 % against its fall over 10 days (12 cases, t -2.59). After the smaller half it moved -5.7 % (12 cases, t -1.12).
- **F4:** The rebound needs the other coins to have held up. It does not appear for a coin that merely fell more than the market average. Across all of the coin's falls, the quartile falling furthest below the market's 3-day mean moved +3.1 % over 10 days (48 cases, t +0.92), with no graded rebound across the quartiles.
- **F5:** Broad falls (at least two thirds of the other coins down) are followed by continuation in calm markets but not in agitated ones. Over 10 days the continuation was +7.43 % in falling calm (38 cases on 19 days, t +2.32), +7.49 % in rising calm (13 cases, t +2.43) and +3.26 % in choppy calm. In agitated markets it was -4.37 %, -0.46 % and -4.13 %. The tested idea's own forecast-based cases still showed no effect (-0.33 %, t -0.31), so this split does not stand out above the many angles I looked at.
- **F6:** The book earned only when its coins fell and lost when they rose. Its best windows were w9 (+28.6 bps a day, coins -57.8 bps) and w8 (+12.6 bps, coins -54.1 bps). Its worst was w13 (-27.5 bps, coins +44.2 bps). That pattern is a short-side market exposure, not a breadth effect.

## Ideas
- `133-02.c1.c1.g1_lone-fall-rebounds` (from F1, F2, F3, F4): When a coin has fallen over the last 3 days while nearly all of the run's other coins rose over the same days, it rises over the next 10 days. The rise is larger the larger its own 3-day fall measured against its usual daily swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
