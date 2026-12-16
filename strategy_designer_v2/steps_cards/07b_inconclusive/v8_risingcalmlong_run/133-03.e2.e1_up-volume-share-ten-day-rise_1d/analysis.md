---
line: 7.b inconclusive
backtest: 133-03.e2.e1_up-volume-share-ten-day-rise_1d
idea tested: 133-03.e2.e1_up-volume-share-ten-day-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3725 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: the slope is +0.0031 with a day-clustered t of 1.39 on 301 in-regime cases over 132 days (164 with a forecast above 0). The supporting check passes with +1.20 %. On the explore half the same 10-day slope has a t of 1.75 on only 121 cases, so the cases are too few to separate an effect of this size from noise.
- **F2:** The effect is the same sign at every horizon, and its t is larger at shorter horizons, where the non-overlapping grid holds more cases. The forecast's slope t is 2.59 at 1 day (1264 cases), 2.45 at 3 days (414), 2.06 at 5 days (246), 1.75 at 10 days (121) and 1.27 at 20 days (60). The 10-day test read the idea where it has the fewest independent cases.
- **F3:** The gain sits in the largest forecasts. At 10 days the top third of positive forecasts has a mean excess return of +12.3 % (25 cases, median +7.5 %), against +0.2 % for the lowest third, −4.6 % for the middle third and +1.4 % at a forecast of 0. The same order holds at 3 days: +3.6 % top third, +1.1 % lowest, −0.3 % middle, −0.6 % at 0. The effect is real-looking but uneven, which widens the slope's error.
- **F4:** The evidence is spread thinly across coins and years. At 10 days XRP alone has a t of 2.99 (13 cases), while BTC (0.71, 44 cases) and ETH (0.96, 42 cases) are positive but weak. By year it is positive in every year with enough cases (2016 t 0.23, 2019 0.24, 2020 1.62, 2021 1.27). The effect is not reversed anywhere; it is small against too few cases per coin.
- **F5:** The up-day volume share adds to the price path. Its part not explained by the 10-day return and the count of up days has a 10-day slope t of 1.85 (108 cases), against 0.84 for the 10-day return alone and 1.08 for the up-day count alone. This holds even though the share is correlated 0.91 with the up-day count.
- **F6:** The idea is large enough to pay. Its total move per case is +3.40 % over 10 days, 10.7 times the 0.32 % cost of a trade, and its unusual move of +1.60 % (strength 0.104) is 5.1 times that cost. The book's Sharpe is 2.10, 0.28 above holding. The open question is only whether the effect is distinct from 0, which more cases answer.

## Ideas
- `133-03.e2.e1.b1_up-volume-share-more-coins` (from F1, F4, F5, F6): In a rising calm market, the larger the share of a coin's last 10 days of volume that traded on up days, the more its price rises over the next 10 days.
- `133-03.e2.e1.b2_up-volume-share-three-day-rise` (from F2, F3, F5): In a rising calm market, the larger the share of a coin's last 10 days of volume that traded on up days, the more its price rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
