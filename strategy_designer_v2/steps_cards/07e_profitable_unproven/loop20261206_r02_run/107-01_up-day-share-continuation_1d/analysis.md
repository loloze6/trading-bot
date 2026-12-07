---
line: 7.e profitable but not proven
backtest: 107-01_up-day-share-continuation_1d
idea tested: 107-01_up-day-share-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5976 USD
---
## Findings
- **F1:** On the 842 days of the regime, the book earned 49.91 bps a day. 24.66 bps of that came from the market's own rise (position × the coin's mean daily return) and 25.24 bps from timing, with a timing t of 2.18. About half the gain is simply being long a rising coin.
- **F2:** The gain sits in two coins and a few days. BTC and ETH carry 2.556 + 2.291 = 4.85 of the 5.14 summed coin-day gain (94 %). LTC, BCH, DOGE and ALGO each lost (-0.389, -0.243, -0.179, -0.068). The top 20 coin-days carry 66 % of the total gain.
- **F3:** The tested idea's own variable adds nothing once the size of the past rise is known. On the in-regime 10-day grid (114 cases), the up-close share's t is 1.68 alone but 0.35 with the 20-day return beside it, which keeps a t of 1.70. At 5 days (231 cases) the same partial t is 0.18. This is the brief's own third reason for rejection.
- **F4:** What the book earns from is the 20-day rise measured in the coin's own 60-day daily swing, not in percent. The 10-day excess return rises across its terciles: -5.96 %, then +3.87 %, then +8.52 % (74 cases). Its t is 3.33 at 10 days (74 cases) and 3.22 at 5 days (149 cases). Without BTC and ETH it is still 2.82 (26 cases) and 2.73 (50 cases), against 1.44 and 0.84 for the up-close share.
- **F5:** The book's timing gain is held almost entirely in the top tercile of that swing-scaled 20-day rise. Timing there sums to 2.611, against -0.197 and -0.137 in the two lower terciles. The next-day coin return there is 138 bps, against -11 and 16 bps. The book's position correlates 0.470 with that scaled rise and 0.424 with the up-close share.
- **F6:** The scaled-rise effect holds across years. Cases above the median of the swing-scaled rise beat those below it in 2016 (+2.30 % vs -3.92 %), 2017 (+26.8 % vs +18.3 %), 2019 (-5.5 % vs -10.6 %) and 2021 (-4.7 % vs -8.8 %), and tie in 2020 (+7.85 % vs +7.87 %).
- **F7:** The up-close share helps only when read against the coin's own recent past. Its z-score over the last 60 days has a 10-day t of 2.46 (98 cases), or 1.87 without BTC and ETH (37 cases), against 1.68 for the raw share.

## Ideas
- `107-01.e1_calm-swing-scaled-rise-continues` (from F3, F4, F5, F6): In a rising, calm market, the larger a coin's 20-day rise measured in units of its own daily swing over the last 60 days, the more the coin rises over the next 10 days.
- `107-01.e2_unusual-up-close-share` (from F3, F7): In a rising, calm market, the higher a coin's share of up closes over the last 20 days compared with its usual share over the last 60 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
