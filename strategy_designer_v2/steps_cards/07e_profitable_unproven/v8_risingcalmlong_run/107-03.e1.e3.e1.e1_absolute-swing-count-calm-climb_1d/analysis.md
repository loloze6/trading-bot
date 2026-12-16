---
line: 7.e profitable but not proven
backtest: 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb_1d
idea tested: 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4364 USD
---
## Findings
- **F1:** The book's gain does not come mainly from the market's own rise. On 1264 rising-calm coin-days it earned 46.9 bps a day: 18.6 bps of that is the position times the coin's mean daily return, and 28.3 bps is timing (t 2.67). Coin-days in a position were followed by +60.5 bps against +19.5 bps for coin-days out of one.
- **F2:** What the book trades is the standardised value, and that value predicts better than the raw ratio the plan tested. On the regime grid, the post-pipeline value (the 20-day swing-scaled rise against its own last 60 days) gives slope t 2.89 at 1 day (n 1264), 3.12 at 3 days (n 414) and 2.50 at 5 days (n 246). The raw value gives 2.19, 2.04 and 2.13. These t-statistics are not clustered by day.
- **F3:** Over 5 days, the standardised value's quintiles rise in order. Excess returns run from -0.9 % and -0.8 % in the two lowest quintiles to +1.0 %, +2.5 % and +5.5 % (49 to 50 cases each). The raw value's quintiles do not rise in order: -2.0 %, +1.2 %, +3.5 %, +0.5 %, +4.2 %.
- **F4:** The raw value's apparent effect is largely the size of the 20-day rise. The 20-day return alone gives t 1.81 at 5 days (n 201). Once step 5 held the raw return fixed, the raw value's slope fell to t 0.70 on 508 cases.
- **F5:** The brief's own footprint, the share of up days over 20 days, barely predicts. Its slope t is 0.58 at 1 day, 1.21 at 3 days, 1.14 at 5 days and 1.32 at 10 days.
- **F6:** The gain is concentrated. The top 20 coin-days carry 62 % of the summed gain. BTC and ETH carry 4.74 of the 5.93 summed gain. The year 2020 carries 2.71 of the gain and 1.93 of the 3.58 of timing. Windows w14 and w15 carry 2.83, while w18 earned 0.00 on 232 coin-days.

## Ideas
- `107-03.e1.e3.e1.e1.e1_steadiness-high-against-own-history` (from F2, F3, F4, F1): In a rising, calm market, the higher a coin's 20-day return measured in its current 20-day swings stands against its own readings of the same measure over the past 60 days, the more the coin rises over the next 3 days.
- `107-03.e1.e3.e1.e1.e2_relative-steadiness-next-day-lift` (from F2, F1): In a rising, calm market, the higher a coin's 20-day return in current 20-day swings stands against its own readings over the past 60 days, the more the coin rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
