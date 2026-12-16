---
line: 7.e profitable but not proven
backtest: 133-01_up-day-volume-share-rise_1d
idea tested: 133-01_up-day-volume-share-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5545 USD
---
## Findings
- **F1:** Inside rising calm, the book's mean gain per coin-day is 0.39 %, and 0.17 % of it is the market's own rise (position × coin drift), leaving 0.22 % as timing; days in a position returned +0.61 % against +0.23 % on flat days, a Welch t of only 1.23 (884 against 380 coin-days), so the edge over holding is real in sign but not sure.
- **F2:** The profit is concentrated. BTC and ETH carry 4.24 of the 4.95 summed coin-day gain (86 %), while BCH (−0.22) and DOGE (−0.19) lose. The top 30 coin-days carry 94 % of the summed gain and the top 10 carry 48 %.
- **F3:** The years are uneven: 2020 gives 2.16 and 2016 gives 1.36 of the 4.95 total, while 2019 (0.14 on 272 days) and 2021 (0.21 on 258 days) are nearly flat. Windows w13 (−0.29) and w18 (−0.09, 232 days) lose.
- **F4:** In rising calm the up-day volume share is strongly tied to price's own path: its correlation with the 20-day return is 0.68. Its top quintile also has the highest 20-day return (+38 %, against −7 % in the bottom quintile).
- **F5:** Once the 20-day return is known, the share adds little:
- **F6:** What the share holds beyond plain counting of up days is volume tilt. With the share of up days in the same regression, the up-volume share keeps a positive t (2.53 at 3 days, 2.04 at 5 days, 2.38 at 10 days), while the count of up days turns negative (t −1.63, −1.07, −1.30). More volume per up day than per down day, at a given number of up days, points to a larger rise.
- **F7:** The share's part not explained by the 20-day return grades the next 5 days' excess return monotonically: −1.92 %, +0.19 % and +1.72 % across terciles (67 cases each).
- **F8:** The raw 20-day up-volume share predicts the move more clearly at longer horizons than the plan's standardised, clipped forecast:

## Ideas
- `133-01.e1_up-day-volume-intensity-tilt` (from F6, F7, F8): In a rising calm market, the heavier a coin's average volume on its up days over the last 20 days relative to its average volume on its down days, the more its price rises over the next 10 days.
- `133-01.e2_up-volume-share-ten-days` (from F8, F6, F2): In a rising calm market, the larger the share of a coin's last 20 days of volume that traded on its up days, the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
