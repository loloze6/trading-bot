---
line: 7.d confirmed, not profitable
backtest: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d
idea tested: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4628 USD
---
## Findings
- **F1:** The book is long on almost every regime bar because the standardised forecast is positive whenever the close is below the high. Its share of regime bars in a position is 0.87, with a mean position of 0.45. On the 2-day grid it still holds 0.20 and 0.30 in the two lowest quintiles of the raw measure, and those quintiles are followed by −2.33 % (t −1.88, 36 cases) and −1.73 % (t −1.83, 36 cases). The top quintile is followed by +2.09 % (t 1.89, 36 cases). So the book carries the losing weak end of its own signal into its falls.
- **F2:** Per regime bar the book's gross gain is 3.70 bps, fees take 2.36 bps and 1.45 bps is left, while holding the coin loses 12.2 bps. The idea's average total move (+0.38 % per case against a 0.32 % trade) is too thin to trade on every bar. Its top quintile, at +2.09 % over 2 days, is about 6.5 times the cost.
- **F3:** The book's deepest fall in my reconstruction lies in w18. It lasted 46 regime days, with the book down 32.3 % while the coins fell 55.8 %. The book held a mean position of 0.52, and the coins' mean 10-day past return was −7.5 %. The worst 5 % of bars had the book more long (0.75 against 0.43) and on days that closed down (−3.7 % against +0.3 %).
- **F4:** Ranked against the coin's own past 60 values of the measure, the lower half of days is followed by −1.23 % over 2 days (t −1.60, 79 cases), the 50–80th percentile by +0.66 % (41 cases) and the top fifth by +0.85 % (23 cases). The information sits in the upper part of the measure, not in the ordinary day the standardised forecast also buys.
- **F5:** The two parts of the measure work together. On the width × nearness-to-low tercile grid, the widest days that close nearest the low are followed by +3.47 % over 2 days. Every cell with the close near the high is negative (−2.0 % to −2.9 %), and so is every cell with the narrowest days (−0.9 % to −2.6 %).
- **F6:** The effect lives after a 10-day fall, and the fall alone is not the effect. The top quintile of the measure is followed by +3.71 % over 2 days when the coin's 10-day return was in its lowest tercile (13 cases), +2.32 % in the middle tercile and −0.07 % in the highest. Above-median signal days after a negative 10-day return give +1.44 % (28 cases), while below-median days after the same fall give −1.98 % (35 cases). This fits the brief's theory that sellers leaning on a quiet coin push it lower and a wide disturbance then draws waiting buyers back.
- **F7:** In a simple fee-charged simulation on regime bars (2-day hold, 0.16 % per unit traded), restricting the book helps:
- **F8:** A longer hold does not help. On a 5-day grid the top quintile is followed by −0.39 % (t −0.27, 15 cases), and on a 4-day grid the top fifth gives +1.38 % (10 cases). The move is spent within about 2 days.

## Ideas
- `103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift` (from F1, F2, F4, F5, F7): In a choppy, calm market, the more a day's high-to-low range against the coin's average daily range of the past 20 days, times the nearness of its close to the day's low, stands above what that product usually was over the coin's past 60 days, the larger the coin's rise over the next 2 days.
- `103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide` (from F3, F5, F6, F7, F8): In a choppy, calm market, after the coin has fallen over the past 10 days, the wider a day's high-to-low range against the coin's average daily range of the past 20 days, and the nearer its close to the day's low, the larger the coin's rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
