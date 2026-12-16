---
line: 7.b inconclusive
backtest: 133-03.e1_up-volume-shift-ten-day-rise_1d
idea tested: 133-03.e1_up-volume-shift-ten-day-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5508 USD
---
## Findings
- **F1:** The test's result points the idea's way but falls short of the bar: the slope t is +1.278 (day-clustered, 132 days) on only 301 in-regime grid bars, 126 of them with a forecast above 0; the forecast-weighted mean excess is +4.3 %, and the size is +3.20 % per case (t 2.01, 179 days), 10 times the 0.32 % cost of a trade.
- **F2:** The sample is too thin to settle it: in the explore half, rising calm leaves 121 grid cases at 10 days, 86 of them on BTC and ETH; every other coin has 13 cases or fewer (ATOM 1, DOGE 2, BCH 9, ZEC 10, XRP 13).
- **F3:** The sign holds wherever the cases are enough, but no slice is clear on its own: the forecast's slope t is +1.62 at 5 days, +1.35 at 10 days and +1.34 at 20 days; by coin it is +1.02 on BTC and +0.27 on ETH.
- **F4:** The effect is in the idea's direction, not drowned in noise: at 10 days, bars with a forecast above 0 average +5.19 % excess against -0.28 % for flat bars (55 against 66 cases); the top fifth of the raw shift averages +5.2 % excess (63 % up) against +1.3 % for the bottom fifth.
- **F5:** The shift adds to the coin's own recent path rather than restating it: with the 10-day past return in the same regression, the raw shift's coefficient is unchanged (0.084), even though the two correlate at 0.51; outside rising calm the shift's slope t is only +0.87 (505 cases).
- **F6:** The reading moves with the period, which a few dozen cases a year cannot average out: the raw shift's slope t by year is +1.66 in 2020 (32 cases) and between -0.86 and -0.05 in 2016, 2019 and 2021 (15 to 19 cases each).

## Ideas
- `133-03.e1.b1_up-volume-shift-more-coins` (from F1, F2, F3, F4, F6): In a rising calm market, the more a coin's share of volume on up days over the last 10 days exceeds its share over the 20 days before, the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
