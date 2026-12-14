---
line: 7.g patterns
backtest: 039-02.d3.b1.b1.b1_high-close-giveback-more-coins_1d
idea tested: 039-02.d3.b1.b1.b1_high-close-giveback-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4480 USD
---
## Findings
- **F1:** In choppy agitated bars, the next day's excess return falls only at the very top of the close's place in the day's range, and is flat to positive below it. By deciles of close location (n = 60 each), the top two deciles (mean location 0.88 and 0.97) were followed by −0.97 % (t −1.54) and −1.08 % (t −1.63), while deciles 3 to 7 ran from +0.20 % to +1.50 %. The top quintile was −1.02 % (t −2.25, 120 cases), and the Spearman correlation over all 600 cases is only −0.094.
- **F2:** The idea's own measure, distance above the mid-range in percent of price, has the same convex shape. Its top quintile (mean +4.37 %) was followed by −1.07 % (t −1.97, 120 cases), but its fourth quintile (mean +1.61 %) was followed by +1.15 % (t 1.50). So the linear forecast puts short positions where the coin goes on rising.
- **F3:** The book loses on its small shorts and earns only on its largest. On held short bars cut into quartiles of distance, the top quartile (mean position −0.52) had a next-day excess return of −1.70 % and a gain of +0.77 % per bar (75 bars). The lower three quartiles had excess returns of +0.77 %, +0.36 % and +0.35 % and gains of −0.54 %, +0.09 % and −0.48 %. The 270 short trades averaged −2.10 % gross and −2.20 % net, held about 41 hours.
- **F4:** The giveback after high closes belongs to the choppy regimes. The top quintile of close location was followed by −1.02 % (t −2.25) in choppy agitated and −0.83 % (t −1.80) in choppy calm. It was followed by +0.28 % in falling agitated, +0.39 % in rising calm and −0.16 % (t −0.54, 443 cases) in rising agitated.
- **F5:** The top-quintile giveback in choppy agitated points the same way in every year from 2017 to 2021 (−0.69 %, −0.71 %, −2.92 %, −0.73 %, −1.18 %). It also points the same way on 5 of 6 coins (ZEC −1.63 %, LTC −1.20 %, BTC −0.81 %; ETH +0.12 % the exception). Nearly all of these cases are up days: 118 of 120, −1.09 %, t −2.38.
- **F6:** Against the cost, the full-signal size of +0.40 % unusual move per case (t 1.51) is 1.3 times the 0.31 % cost of a trade. The extreme high closes of F1 and F2 move about −1.0 % per case, roughly three times the cost.
- **F7:** Other angles in choppy agitated gave nothing that stands out after this many looks: the day's range against its 20-day mean, relative volume, 5- and 20-day returns, distance from the 20-day high, runs of high closes, 3-day mean close location and 5-day horizons. The weekday split showed Thursday −1.23 % (t −2.28) and Tuesday +2.39 % (t 3.15, the long side), one pair among seven weekdays.

## Ideas
- `039-02.d3.b1.b1.b1.g1_pinned-high-close-giveback` (from F1, F2, F3, F5, F6): In a choppy, agitated market, the nearer a coin closes to the very top of its day's high-low range, the larger its fall over the next day. The fall grows sharply as the close approaches the day's high and is negligible for closes only somewhat above the middle.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
