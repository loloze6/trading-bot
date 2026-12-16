---
line: 7.e profitable but not proven
backtest: 133-03.e2.e1_up-volume-share-ten-day-rise_1d
idea tested: 133-03.e2.e1_up-volume-share-ten-day-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4330 USD
---
## Findings
- **F1:** On the 1264 rising-calm coin-days, the book's summed position × next-day return is 5.43. Of that, 2.62 (48 %) is the market's own rise (position × the coin's mean daily return; mean position 0.65, in a position on 81 % of the days), and 2.81 is timing, with a t of only 2.01. These are summed coin-day gains, not the book's daily returns as the workflow defines them, so they show how the gain splits, not the book's measured return.
- **F2:** The gain sits in two coins. ETH gives 2.46 and BTC gives 2.05 of the 5.43, and ETH alone gives 1.52 of the 2.81 timing. BCH (timing −0.22) and DOGE (−0.17) lose, and the 30 best coin-days carry 89 % of the summed gain.
- **F3:** The gain also sits in one period. Window w15 gives 1.53 of the gain and 1.14 of the timing, and 2020 gives 1.34 of the timing. In the latest window w18 the timing is −0.36 (−0.14 for 2021), so the book's edge did not hold at the end of the explore half.
- **F4:** At the plan's 10-day horizon the effect is not graded but lives in the extreme top.
- **F5:** The standardised forecast (the share against its own past 60 days) is stronger at shorter horizons than the plan's 10 days. Its day-clustered slope t falls with the horizon:
- **F6:** A volume-weighted reading of the same split predicts the 10-to-20-day move better than the share of volume. This reading is the 10-day volume-weighted mean daily return minus the plain mean, which is positive when the heavy days are the up days. Its day-clustered slope t is 2.46 at 10 days (108 cases, 68 days) and 2.05 at 20 days (47 cases, 30 days); the raw share gets 1.52 and 1.72 on the same grids.
- **F7:** The up-volume share is hard to separate from the price's own path. The 20-day share correlates 0.65 with the 20-day return. In a joint regression at 5 days, neither keeps a t above 2 (share 1.14, return 0.62, 201 cases). At 10 days the share keeps t 1.49 against the 10-day return's −0.30 (108 cases).

## Ideas
- `133-03.e2.e1.e1_unusual-up-volume-share-short-lift` (from F5, F4, F1): In a rising calm market, the further a coin's share of its last 10 days' volume traded on up days sits above its own usual level of the past two months, the more its price rises over the next 3 days.
- `133-03.e2.e1.e2_volume-weighted-up-day-lean` (from F6, F7, F2): In a rising calm market, the more a coin's heaviest-volume days of the last 10 days are its up days (its 10-day volume-weighted mean daily return above its plain mean daily return), the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
