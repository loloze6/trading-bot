---
line: 7.e profitable but not proven
backtest: 092-01.e1_calm-uptrend-run-pause-continues_4h
idea tested: 092-01.e1_calm-uptrend-run-pause-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4390 USD
---
## Findings
- **F1:** The book does not hold the plan's 18 bars: its 263 trades last 345 hours on average (about 14 days, about 86 bars), with a mean net gain of +8.50 % but a median of only +0.23 % and a win rate of 52.9 %, and the 10 best trades make 905 of the 2,236 summed percent (40 %).
- **F2:** Much of the book's gain is the market's own rise. On days held, the coin's daily return is +0.49 % (1,542 coin-days) against +0.23 % on days not held (4,497). The market part is +0.00104 of BTC's +0.00144 mean daily book return, +0.00055 of ZEC's +0.00128 and +0.00059 of ETH's +0.00195. On XMR (+0.00064 of +0.00050) and ADA (+0.00099 of +0.00037) it is larger than the whole book.
- **F3:** At the plan's horizon the run-breaking down bars are no better than any rising-calm bar. Over 18 bars their unusual move is +0.16 % (t 0.55, 2,110 cases, 722 days), against +0.37 % (t 0.68, 453 cases) on the in-profile grid. Over 60 bars (10 days), the horizon the book actually holds, it grows to +1.18 % with t 1.93 (1,992 cases, 688 days), against +0.80 % (t 0.46) on the in-profile grid.
- **F4:** Runs of 3 or more rising bars do better than all runs at every horizon from 12 to 60 bars. Over 12 bars they give +0.68 % (t 1.90, 524 cases), over 18 bars +0.72 % (t 1.70, 523) and over 60 bars +1.37 % (t 1.50, 491). The grading by length is not monotone, though: over 18 bars, 1-bar runs give −0.63 % (169), 3-bar runs −0.51 % (95), 4-bar runs +2.10 % (55), 5–6-bar runs +0.18 % (39) and 7+-bar runs +2.21 % (20).
- **F5:** The depth of the breaking down bar sorts the 18-bar outcome. The quarter with the deepest down bars gives −0.83 % (130 cases), against +0.45 %, +0.46 % and +0.29 % for the three shallower quarters. The run's gain sorts nothing monotone: by quartile +0.05 %, +0.19 %, −0.63 %, +0.76 %.
- **F6:** The gain is concentrated in two years. Of the summed daily book return of 7.94, 2019 makes 2.84 and 2020 makes 2.90. In 2021 the coins rose +0.48 % a day, yet the 18-bar signal move was −1.31 % (151 cases). In 2018 it was −3.57 % (23 cases) and the book's summed daily return was −0.33.

## Ideas
- `092-01.e1.e1_calm-run-pause-ten-days` (from F1, F3, F4): In a rising, calm market, when an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next ten days, and the more rising bars the run lasted, the larger that rise.
- `092-01.e1.e2_shallow-pause-after-climb` (from F5, F4): In a rising, calm market, when an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next three days, and the shallower that down bar's fall, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
