---
line: 7.b inconclusive
backtest: 103-01.g1_range-multiple-graded-lift_1d
idea tested: 103-01.g1_range-multiple-graded-lift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2234 USD
---
## Findings
- **F1:** The test's own result points the way the idea predicts but falls short of the bar: the top third of the forecast minus the bottom third gives +1.42 % over 5 days, with a Welch t of 1.36 on 179 against 179 grid cases, and a Spearman of +0.063. Only 537 grid cases fell in choppy calm, because the regime covers 13 % of the coins' days.
- **F2:** On the explore half, with the range multiple recomputed, the widest third beats the narrowest third over 5 days by +4.1 % (t 2.01, 88 cases). The quintiles step up from -3.7 % and -4.6 % on the two narrowest fifths to -0.0 %, +2.2 % and +0.9 % on the wider fifths, so the effect is graded as the idea says.
- **F3:** The gap does not come from one coin. The widest-minus-narrowest difference is positive on all 5 coins of the explore half (BCH +3.7 %, ETH +8.0 %, XMR +0.2 %, XRP +4.1 %, ZEC +2.7 %), with a positive Spearman on 4 of them. It is positive in 2019 (+9.1 %) and 2020 (+5.5 %) and flat in 2021 (0.0 %), so it is real but small against the noise of so few cases.
- **F4:** The day's direction does not decide it, as the brief says. Wide days that closed down are followed by +2.0 % over 5 days, against -4.6 % after narrow days that closed down, so a wide down day is still followed by a rise.
- **F5:** The effect is noisy on 5-day returns. The standard deviation of the excess return is 7.6 % to 9.8 % per tercile, against a tercile gap of a few percent. The narrow third's drift lower (t -1.72) is clearer than the wide third's lift (t +1.09), so a test of this size cannot separate the two ends sharply.
- **F6:** The effect is clearest over shorter horizons. The widest-minus-narrowest gap is +3.4 % at 1 day (t 3.02), +6.5 % at 3 days (t 3.28), +4.1 % at 5 days (t 2.01) and +2.6 % at 10 days (t 0.67), so a 5-day horizon measures it past its peak.

## Ideas
- `103-01.g1.b1_range-multiple-lift-more-coins` (from F1, F2, F3, F5): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, across the whole scale from the narrowest days to the widest, the larger the coin's rise over the next 5 days.
- `103-01.g1.b2_range-multiple-three-day-lift` (from F6, F2, F4): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, across the whole scale from the narrowest days to the widest, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
