---
line: 7.b inconclusive
backtest: 061-01.d1.d1_rising-calm-big-day-follow-through_1d
idea tested: 061-01.d1.d1_rising-calm-big-day-follow-through
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3415 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: the in-regime slope of the 5-day excess return on the forecast is +0.00122 with t 1.88, on 301 grid cases with a positive forecast out of 583 in-regime cases, and the supporting mean excess of +0.75 % passes. On the explore half, my recomputation gives the same sign: forecast slope t +1.94 on 188 in-regime cases, and a slope on the raw day's move in 30-day swing units of t +3.58 on 149 cases.
- **F2:** The grading comes almost entirely from the largest up days. Splitting the explore-half up days into thirds by swing units, the low third (mean 0.17 swing units, 26 cases) shows a mean excess 5-day return of +0.06 % and the middle third (0.54 units, 25 cases) +0.02 %. The high third (1.88 units, 26 cases) shows +7.96 %, with a total move of +9.35 %.
- **F3:** Those large-day cases are few and lumpy, so this data cannot pin the effect down. Removing the 3 largest outcomes cuts the up-day slope from t 2.48 to t 0.93 (74 cases), and cuts the all-days slope from t 3.58 to t 2.04. Among up days, the Spearman rank correlation is only 0.18 (p 0.13).
- **F4:** The sign is mixed across coins and years, a sign of too few cases rather than of an effect confined to one place. On up days the slope is t -0.44 for BTC (31 cases), +1.82 for ETH (26) and +3.46 for XRP (10); XMR and ZEC have too few cases to fit. By year it runs from t -0.21 in 2016 (14 cases) to +2.76 in 2021 (17 cases).
- **F5:** The effect is specific to the rising calm regime, as the brief claims. The 5-day slope on swing units is t +3.58 in rising calm, against t +0.70 in rising agitated (209 cases), +0.04 in choppy calm and -1.35 in choppy agitated. The same slope at a 10-day horizon is also positive (t +2.79, Spearman 0.29 with p 0.01, 73 cases), so the 5-day horizon is not the wrong place to look.
- **F6:** The idea is small against the noise of a 5-day move, which is why its t falls short. Its unusual move is +0.41 % per case (t 0.72 over 366 days), 0.014 of the coin's usual 10.58 % move. Rising calm covers only 13 % of the coins' days, and the test used just the 6 default coins, while 13 more coins have data in folds A and D.

## Ideas
- `061-01.d1.d1.b1_rising-calm-big-day-all-coins` (from F1, F3, F4, F6): In a rising, calm market, the larger a coin's one-day rise against the standard deviation of its daily returns over the past 30 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
