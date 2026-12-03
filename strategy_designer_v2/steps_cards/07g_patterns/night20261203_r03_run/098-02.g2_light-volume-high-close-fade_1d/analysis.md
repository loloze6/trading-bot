---
line: 7.g patterns
backtest: 098-02.g2_light-volume-high-close-fade_1d
idea tested: 098-02.g2_light-volume-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4438 USD
---
## Findings
- **F1:** In rising calm bars, the close's place in the day's range predicts the next days' move in the short direction, with t (cases of one day summed) of 2.86 over 2 days (458 cases on 268 days, slope +0.038, Spearman 0.166, p 0.0003) and 2.25 over 3 days (304 cases on 178 days, Spearman 0.195, p 0.0006); it is weak at 1 day (t 0.76).
- **F2:** Most of that gradient comes from the low end, as the brief warned: across the five quintiles of close location, the 2-day short excess runs from −1.32 % (t −0.61) and −1.19 % (t −1.05) in the two lowest, through −0.41 %, to +0.76 % (t 0.77) and +1.09 % (t 1.00) in the two highest, about 92 cases each, so no single quintile stands out from zero.
- **F3:** Ranking the closes by year, a close in the upper half of its range beat one in the lower half in every year shown on the 2-day short excess: 2016 +0.8 points (23 v 23 cases), 2019 +0.95 (30 v 30), 2020 +1.8 (103 v 97), 2021 +2.05 (57 v 62); the upper half alone was positive in 3 of the 4 years (+0.76 %, +0.27 %, +1.09 %; 2016 −0.06 %).
- **F4:** A long upper shadow is followed by a rise, not a fall: the upper shadow's share of the range has a 2-day slope of −0.056 with t −3.09 (458 cases, 268 days); its top quintile averages −2.15 % short excess (t −1.76), and the top fifth of shadows was below the rest in 2016, 2020 and 2021 (−1.6 %, −2.9 %, −1.8 % v about 0) but not in 2019.
- **F5:** A large up body (close minus open over range) adds to the fall over 3 days, with t 2.04 (304 cases, Spearman 0.150, p 0.009), and t 1.68 over 2 days.
- **F6:** Light volume and a narrow range lean toward a fall, while heavy volume and wide days are followed by rises:
- **F7:** The tested book's trades lost in every forecast tercile, averaging −1.55 %, −1.72 % and −0.90 % net (69 trades each), and on every coin (ZEC −4.41 % on 14 trades, ETH −1.65 % on 80, BTC −0.89 % on 78). This fits a total move per case of +0.23 % against a 0.30 % cost: the 2-day move is too small to pay, so a short needs a longer hold and a cleaner, stronger close.
- **F8:** About 24 feature-by-horizon slopes were read, so only the close-location (t 2.86) and upper-shadow (t −3.09) readings clearly stand above chance; the volume, range and body readings (t 2.0 to 2.4) are suggestive only. No weekday, window or coin grouping stood out: the 2-day means by weekday run −1.4 % to +1.7 % on about 65 cases each.

## Ideas
- `098-02.g2.g1_clean-full-body-close-fade` (from F1, F3, F4, F5, F7, F8): In a rising, calm market, a day that closes at its high with no upper shadow, after an up body that fills its range, is followed by a fall over the next three days. The fuller the up body and the nearer the close to the high with no rejection above it, the larger the fall.
- `098-02.g2.g2_narrow-range-high-close-fade` (from F1, F6, F7, F8): In a rising, calm market, a day that closes near its high on a range narrow against its recent days is followed by a fall over the next three days. The narrower the range and the nearer the close to the high, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
