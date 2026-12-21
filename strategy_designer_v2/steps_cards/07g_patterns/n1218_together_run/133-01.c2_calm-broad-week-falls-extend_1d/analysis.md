---
line: 7.g patterns
backtest: 133-01.c2_calm-broad-week-falls-extend_1d
idea tested: 133-01.c2_calm-broad-week-falls-extend
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4582 USD
---
## Findings
- **F1:** In an agitated market, the coins that lagged the other coins most over 5 days rose more than their normal drift over the next 10 days. These are the lowest fifth of the coin's 5-day return minus the other coins' median 5-day return, scaled by the coin's 30-day daily swing. Their excess 10-day return was +12.4 % (t 2.58, 19 non-overlapping cases on 13 days), a strength of 0.80 of a usual move. The other four fifths ranged from -3.8 % to +0.7 %, none with |t| above 1.5.
- **F2:** The same rebound appears in the calm market only in reverse. The lowest-lag fifth there had an excess 10-day return of -3.4 % (t -0.72, 16 cases, 11 days), so the effect lives in the agitated regime and not in the calm one the tested idea used.
- **F3:** The agitated rebound does not depend on the sampling grid. On all ten 10-day grid offsets, coins below the 20th percentile of the scaled lag had a positive mean excess 10-day return at nine offsets. Those means ran from +2.0 % to +11.4 %, five of them with t ≥ 2. The one negative offset was -1.0 %.
- **F4:** The agitated rebound is spread across the data rather than carried by one coin or year. It was positive on every coin (BCH +9.3 %, DOGE +4.5 %, LTC +22.3 %, XMR +10.0 %) and in both years (2020 +7.3 %, 2021 +14.3 %). It is strongest in rising agitated markets (+13.5 %, t 2.35, 15 cases on 10 days). Over 5 days it is weaker (+3.8 %, t 1.43, 34 cases).
- **F5:** The grading is weak beyond the extreme. Across all agitated grid cases, the correlation between the scaled lag and the excess 10-day return is only -0.13 (n 92, t about -1.2). The effect is concentrated in the most extreme lags, so it should be read with caution: it comes from about 20 cases out of many angles looked at.
- **F6:** The tested idea itself shows no continuation. In calm markets, a coin's 5-day fall shared by most coins (broad) was followed by a 10-day move in the fall's direction of only +0.8 % beyond drift (t 0.17, 35 cases on 10 days), matching step 5's +0.33 % (t 0.35).
- **F7:** Broad 5-day rises continued over the next 10 days by +5.1 % beyond drift (t 2.12, 63 cases on 19 days), mostly in agitated markets (+8.0 %, t 2.12, 35 cases). This repeats the held idea 133-02.g2.g1 (rising crowd burst rise continues) in rising agitated long, so it is not a discovery.

## Ideas
- `133-01.c2.g1_agitated-laggard-catches-up` (from F1, F2, F3, F4, F5): In an agitated market, a coin that has fallen behind the run's other coins over the last 5 days rises over the next 10 days. The further its 5-day return lags the other coins' median 5-day return, relative to the coin's own usual daily swing, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
