---
line: 7.b inconclusive
backtest: 114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d
idea tested: 114-02.g1.b1.b2_sharp-fall-rebound-rising-market
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2389 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: the forecast-weighted mean next-day excess return is +0.41 % with a day-clustered t of 1.75, on 4476 bars over 1719 days. The size is +0.32 % unusual move per case (strength 0.049, t 1.36 on 1321 days), so too few independent days are the limit, not a wrong sign.
- **F2:** The effect is graded but sits almost entirely in the sharpest falls. In my explore-half grid, the top fifth of scaled falls (mean 1.62 usual moves) earned +2.72 % excess the next day (t 1.92, 301 cases on 163 days). The other four fifths earned between -0.22 % and +0.43 % (t between -0.51 and 0.84). This agrees with step 5's top-third-minus-bottom-third Welch t of 2.28.
- **F3:** Falls on heavy volume (volume above 1.5 times its 20-day median) earned +2.06 % the next day (t 3.79, 312 cases on 205 days). Falls on normal volume earned only +0.24 % (t 0.59, 1522 cases on 736 days).
- **F4:** The effect is spread across coins rather than carried by one. Eight of 9 coins have a positive mean, from ADA +0.40 % (t 0.97) to BCH +1.24 % (t 1.92) and XMR +0.80 % (t 2.27). ETH, with the most cases, is flat (+0.00 %, t 0.01, 573 cases). Each coin's t is small because each coin has few cases.
- **F5:** The result changes a lot from period to period. By window it ranges from w14 +1.36 % (t 3.16) and w16 +2.18 % (t 1.69) to w13 -1.96 % (t -1.65). By year, only 2017 (+0.73 %, t 1.28) and 2021 (+1.05 %, t 1.48) stand out, and 2016 to 2020 are near zero. That noise needs more independent days to average out.
- **F6:** The plan's one-day horizon is where the effect is clearest. On non-overlapping grids, 1 day gives +0.55 % (t 1.53, 815 days). Over 2, 3 and 5 days the t falls to 0.90, 0.30 and 0.62. A longer horizon would not sharpen the answer.
- **F7:** The brief's own situation adds nothing in this data. Rising-regime days at the turn of the month earned +0.10 % (t 0.19, 160 days) against +0.16 % on other days (t 0.63, 1151 days). Sharp falls at the turn earned +0.05 % (t 0.07) against +0.61 % elsewhere (t 1.55).
- **F8:** The move per case is barely larger than a trade. The total move of +0.47 % is 1.4 times the 0.34 % cost, and the unusual move alone is 0.9 times it. The book made a Sharpe of 0.29 against holding's, a gap of -0.85, with a Calmar of 0.05.

## Ideas
- `114-02.g1.b1.b2.b1_sharp-fall-rebound-more-coins` (from F1, F4, F5, F6): In a rising market, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
