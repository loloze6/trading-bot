---
line: 7.b inconclusive
backtest: 126-02.e3.e1.e2.e2_volume-burst-three-day-lift_1d
idea tested: 126-02.e3.e1.e2.e2_volume-burst-three-day-lift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2605 USD
---
## Findings
- **F1:** The tested effect points the way the idea predicts but falls just short of the bar: the forecast-weighted 3-day excess return is +1.81 % with t 1.97 (235 cases, 169 days), and on my own grid, rising-calm up days with heavy volume (forecast > 0) beat the coin's drift by +1.85 % (t 1.62, 108 cases, 86 days) while light-volume up days fall short of it by -0.89 % (t -1.02, 121 cases).
- **F2:** The gap between heavy and light up days shows at every horizon and grows with it: +1.08 % against -0.27 % over 1 day (t 2.56, 306 cases), +5.6 % against +0.7 % over 5 days (t 1.83, 51 cases), and +11.4 % against -1.0 % over 10 days (t 2.21, 26 cases). The 3-day test sits where the effect is real but not yet large against the coin's 8.9 % usual 3-day move.
- **F3:** Over 3 days the effect is graded by volume across rising-calm up days, from -2.35 % in the second-lowest volume quintile to +0.91 % and +1.55 % in the two highest. The supporting regression fails because volume excess and the day's own return move together (correlation 0.54 at 3 days): there the volume coefficient has t 0.39 on 193 cases, while over 1 day, on 587 cases, it is +0.0075 with t 2.72 with the day's return held fixed.
- **F4:** Too few cases per coin and per year let the noise decide. Only 7 coins ran in the explore half, and BTC and ETH hold 83 of the 108 heavy cases: ETH +3.85 % (t 1.80, 37 cases), BTC +0.02 % (46 cases), the other four coins between 3 and 10 cases each. By year the effect is positive in 2017 to 2019 (+5.6 %, +12.3 %, +6.5 %) and near zero in 2016, 2020 and 2021.
- **F5:** Cost does not stand in the way. The total move per case (+1.52 %) is 4.8 times the 0.32 % cost of a trade, and the book already pays (Sharpe 1.99, 0.17 above holding, Calmar 3.9). What is missing is more independent rising-calm cases, not a larger move.

## Ideas
- `126-02.e3.e1.e2.e2.b1_volume-burst-wider-coin-set` (from F1, F3, F4, F5): In a rising, calm market, the heavier an up day's volume against the coin's own 30-day average, the larger the coin's rise over the next 3 days, more than the size of the up day itself.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
