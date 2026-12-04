---
line: 7.a not observable
backtest: 107-01_light-retest-heavy-low-shrink_1d
idea tested: 107-01_light-retest-heavy-low-shrink
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2396 USD
---
## Findings
- **F1:** The idea's situation is very rare. On the 5 coins of the explore half (5,724 daily bars), a close within ±2 % of a heavy-volume 30-day low on lighter volume than the low day occurs on only 20 bars (0.35 %). Inside choppy agitated, which covers 664 bars, it occurs on 1 bar (0.15 %).
- **F2:** Most of the situation's occurrences fall outside the idea's regime, so the regime filter removes nearly all of them. Of the 20 situation bars, 11 are in falling calm, 2 in falling agitated, 3 in choppy unknown, 2 in falling unknown, 2 in rising unknown, 1 in choppy calm and 1 in choppy agitated.
- **F3:** The data held too few coins. Of the 12 instruments planned, only 5 coins ran in the explore half: ETH (11 windows), LTC (16), XMR (7), XRP (6) and ZEC (7). Each had only 86 to 191 choppy-agitated bars, and ALGO, GRT and ATOM are not in the available data at all.
- **F4:** On every window, the plan's count was not reached. It got 15 cases on 15 distinct days, against the 30 cases and 20 days its criterion requires. The situation bars also cluster in years: 7 in 2018, 10 in 2019, 2 in 2020, 3 in 2021, and 0 in 2016 and 2017.
- **F5:** The outcome is noisy compared with the effect being sought, so many cases are needed:
- **F6:** The size would cover the cost if the idea is real. The total move of +1.64 % per case is 5.5 times the 0.30 % cost of a trade, and the unusual move is 3.2 times. The obstacle is the number of cases, not the cost.

## Ideas
- `107-01.a1_light-retest-hourly-all-coins` (from F1, F2, F3, F4, F5): In a choppy, agitated market, when a coin's close comes back near the lowest low of its past 30 days, and that low was made on heavy volume, while the coin trades there on lighter volume and does not close well below the low, the price rises over the next 5 days. The smaller the retest day's volume compared with the volume of the day that made the low, the larger the rise.
- `107-01.a2_light-retest-daily-all-coins` (from F1, F3, F4): In a choppy, agitated market, when a coin's close comes back near the lowest low of its past 30 days, and that low was made on heavy volume, while the coin trades there on lighter volume and does not close well below the low, the price rises over the next 5 days. The smaller the retest day's volume compared with the volume of the day that made the low, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
