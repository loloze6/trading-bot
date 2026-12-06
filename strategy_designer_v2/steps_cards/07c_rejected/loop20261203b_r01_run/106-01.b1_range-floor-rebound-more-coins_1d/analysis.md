---
line: 7.c no effect
backtest: 106-01.b1_range-floor-rebound-more-coins_1d
idea tested: 106-01.b1_range-floor-rebound-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4200 USD
---
## Findings
- **F1:** Where the close sits in the 20-day range does not grade the rebound after down days in choppy agitated markets: the day-clustered slope of excess return on range position is near zero at every horizon (t −0.59 at 1 day, 0.00 at 2, −0.41 at 3 with 94 cases on 72 days, −0.04 at 5), and at 3 days the lowest third of the range earns −0.08 % excess (47 cases, t −0.04) against +2.95 % for the middle third.
- **F2:** The size of the down day, scaled by the coin's 20-day daily swing, does grade the rebound, though no single horizon is sure. The clustered slope of excess return on the fall's size is positive at every horizon: t 1.49 at 1 day (314 cases, 222 days), 1.96 at 2 days (152, 111), 1.12 at 3 days (94, 72), 1.88 at 5 days (69, 47) and 1.73 at 10 days (26, 18).
- **F3:** The biggest third of scaled falls carries most of the rebound. At 1 day it earns +2.11 % excess (+2.44 % total, 105 cases, t 2.33). At 5 days it earns +5.13 % excess (+6.70 % total, 23 cases, t 1.39) against −1.49 % and −2.90 % for the small and medium thirds. Both moves are well above the 0.27 % cost of a trade, while the tested idea's unusual move was +0.21 %.
- **F4:** Ranking the 1-day falls directly gives the same order. Over 3 days, the biggest third of 1-day falls earns +1.50 % excess against −1.08 % for the smallest. Over 5 days it is +1.61 % against −2.08 %, and over 10 days +12.7 % against −3.9 %. Down days that come after a 5-day rise do worst (−0.58 % at 3 days, −2.50 % at 5 days).
- **F5:** The larger-fall edge is spread over coins and years but not everywhere. At 3 days the bigger half of falls beats the smaller half on ETH (+4.6 % vs −0.4 %), XMR (+8.4 % vs +1.8 %), ZEC (+4.3 % vs +0.4 %) and XRP. It is flat on BTC (−0.8 % vs −0.8 %) and LTC (−1.0 % vs −0.5 %). By year it holds in 2017, 2020 (+5.9 % vs −1.5 %) and 2021, but not in 2018 or 2019 (13 cases together).
- **F6:** Down days in this regime are followed by a rise on average, without any grading by range position. At 1 day both the low third of the range (+1.35 % excess, 138 cases, t 1.36) and the middle third (+1.35 %, t 2.31) rise. Across all regime days the mean excess return is +0.37 % at 1 day, +0.95 % at 3 days and +1.17 % at 5 days.

## Ideas
- `106-01.b1.c1_sharp-fall-swing-scaled-rebound` (from F1, F2, F3, F4): In a choppy, agitated market, the larger a down day's fall measured against the coin's usual daily swing over the past 20 days, the larger the rise over the next 2 days.
- `106-01.b1.c2_sharp-fall-five-day-rebound` (from F2, F3, F4, F5): In a choppy, agitated market, the larger a down day's fall measured against the coin's usual daily swing over the past 20 days, the larger the rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
