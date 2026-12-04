---
line: 7.b inconclusive
backtest: 103-02.b2_low-close-rebound-more-coins_1d
idea tested: 103-02.b2_low-close-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5200 USD
---
## Findings
- **F1:** Where the close sits in the day's range has no clear grade of its own. Next-day excess return by close-location quintile runs +0.27 %, +1.20 %, −0.35 %, +1.99 %, +1.68 % (about 61 cases each, 304 down days in choppy agitated over 215 days), which is not monotonic. The day-clustered slope on location alone is +0.015 (t 0.64, 264 cases, 189 days), which is why the test's slope t of 1.33 stays short of the bar.
- **F2:** The rebound is carried by the size of the fall measured against the coin's usual daily swing. The day-clustered slope of the next-day excess return on depth is +0.0183 per standard deviation of fall (t 2.71, 264 cases, 189 days). The deepest quintile (mean fall −1.70 sd) earns +3.46 % the next day (t 2.86, 53 cases), against −0.39 % to +1.14 % for the other four quintiles.
- **F3:** Location adds nothing once depth is known. With both in one regression, depth keeps t 2.55 while location falls to −0.31. Inside the deepest tercile, location's slope is −0.049 (t −0.61, 88 cases, 66 days). The brief's "a close near the low carries part of it" is not in the data; the fall's depth is.
- **F4:** The depth effect is spread across the data rather than sitting in one corner. The deepest tercile beats the shallowest in 2019 (+4.92 % vs +1.44 %), 2020 (+2.74 % vs +1.18 %) and 2021 (+2.85 % vs +1.67 %). It also beats the shallowest on 4 of the 5 coins (ETH +3.26 % vs +0.90 %, LTC +1.90 % vs −0.17 %, XRP +2.74 % vs −0.83 %, ZEC +3.42 % vs +1.59 %). The depth slope is positive in both halves of the windows (w ≤ 13: t 3.14, 102 cases; w > 13: t 1.38, 162 cases). It still shows over two days (slope +0.0162, t 1.96).
- **F5:** All down days in the regime together rebound +0.96 % the next day (t 2.33, 304 cases). Most of that comes from the deepest falls (F2), not from the close's location. The tested test already used every fold and coin available, so more data cannot rescue the location reading.

## Ideas
- `103-02.b2.b1_scaled-fall-next-day-rebound` (from F1, F2, F3, F4, F5): In a choppy, agitated market, on a day a coin falls, the larger that day's fall against the coin's own usual daily swing over the past 60 days, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
