---
line: 7.c no effect
backtest: 064-01.g2.c1.c2_volume-surge-fades-rising-market_1d
idea tested: 064-01.g2.c1.c2_volume-surge-fades-rising-market
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5980 USD
---
## Findings
- **F1:** The test measured the volume jump in the wrong form. In rising agitated markets the raw log ratio of the two 30-day volumes predicts lower returns at every horizon: day-clustered slope -0.070 (t -1.75, 121 cases) over 5 days, -0.172 (t -1.96, 58 cases) over 10 days and -0.312 (t -2.01, 26 cases) over 20 days. The plan's forecast, standardised over its past 60 values, keeps only 0.60 of that ratio's correlation and shows nothing: slope t -0.20 over 5 days and -0.73 over 10 days.
- **F2:** The negative slope belongs to the rising agitated regime alone. Over 5 days the raw-ratio slope is +0.013 (t 0.43) in rising calm markets and between -0.021 and +0.058 (|t| ≤ 1.02) in the other regimes. Among grown-volume cases outside rising agitated markets the slope is -0.016 (t -0.62, 247 cases), against -0.108 inside.
- **F3:** On the short side alone (volume grown, ratio > 0, rising agitated), larger growth is followed by lower returns. The upper half of grown cases returns -1.76 % over 5 days against +7.21 % for the lower half (Welch t -2.41, 43 cases on 40 days), and -3.96 % against +9.00 % over 10 days (21 cases). The day-clustered slope is -0.108 (t -1.38) over 5 days, -0.208 (t -1.73) over 10 days and -0.498 (t -4.64, only 8 cases) over 20 days.
- **F4:** The grown-side slope has the same sign in each year with cases: -0.082 in 2017, -0.089 in 2020 and -0.122 in 2021 over 5 days. It is also negative on BTC, -0.099 over 25 cases.
- **F5:** What the market did instead is rise strongly whatever the volume. In rising agitated markets the mean 5-day excess return is +2.48 % (t 1.93) and the 10-day one is +5.07 %. Only the top volume quintile has a mean 5-day return below zero (-0.35 %, 50 % of cases down), while the deepest-shrinkage quintile returns +9.60 % (excess t 2.00). A short book that is on in every case therefore pays the regime's drift, which explains the -0.46 Sharpe.
- **F6:** The effect sits in the tails of the distribution. After dropping the top and bottom 5 % of excess returns, the 5-day slope falls to -0.004 (t -0.24), while the 10-day slope keeps -0.056 (t -1.64). The longer horizon carries the effect more steadily than the plan's 5 days.
- **F7:** The test's size reading is a total move of +0.29 % per case over 5 days, equal to one trade's 0.29 % cost, with an unusual move of +0.11 % (t 0.16). The upper half of grown-volume cases moves -1.76 % over 5 days and -3.96 % over 10 days. That is 6 to 14 times the cost, so the idea can only pay where the surge is large and the horizon longer.

## Ideas
- `064-01.g2.c1.c2.c1_volume-swell-fades-ten-days` (from F1, F2, F3, F4, F6, F7): In a rising, agitated market, the larger a coin's 30-day total volume has grown against the 30 days before, taken as the plain ratio of the two months' volume, the lower its return over the next 10 days.
- `064-01.g2.c1.c2.c2_volume-surge-fades-weeks` (from F1, F2, F3, F5, F7): In a rising, agitated market, the larger a coin's 30-day total volume has grown against the 30 days before, the lower its return over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
