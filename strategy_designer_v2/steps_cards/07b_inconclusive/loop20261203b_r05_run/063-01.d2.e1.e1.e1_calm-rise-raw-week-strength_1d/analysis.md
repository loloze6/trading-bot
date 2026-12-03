---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength_1d
idea tested: 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2175 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar. Step 5's day-clustered slope t is +1.85 on 333 grid cells over 187 days, and the top third's excess return is +1.63 %. My re-measure keeps the same sign at every horizon: 3 days t +1.51 (189 cases), 5 days t +1.64 (114 cases), 10 days t +1.14 (54 cases).
- **F2:** The effect points the same way everywhere I can split it, but every slice is too thin to show it alone. The 5-day slope is positive on each coin with enough cases: BTC t +0.86 (45), ETH +0.27 (37), XMR +1.42 (13), XRP +1.60 (12). It is also positive in each year with enough cases: 2016 t +1.44 (15), 2019 +1.56 (18), 2020 +1.11 (57), 2021 +0.60 (22).
- **F3:** The gain sits in the strongest weeks, which matches the idea's "the strongest weeks carry most of it". Over 5 days, the top third of positive forecasts (mean forecast 18.9) earned +5.24 % beyond drift (total +6.66 %), the middle third +0.05 % and the bottom third -1.13 %. By forecast bin, 10 to 21 earned +3.90 % (t 1.62, 48 cases), while 2 to 5 earned -1.59 % (22 cases).
- **F4:** The test is short of cases, not of effect. In the explore half only 5 coins ran (BTC, ETH, XMR, XRP, ZEC) and gave 114 positive-forecast 5-day cases. The rising-calm regime covers only 13 % of the coins' days. Coins in the data available that were not in this test (LTC, ADA, LINK, UNI, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO) would add independent cases.

## Ideas
- `063-01.d2.e1.e1.e1.b1_calm-rise-week-strength-more-coins` (from F1, F2, F3, F4): In a rising, calm market, the larger a coin's rise over the last 5 days measured in usual 5-day swings (its 30-day daily swing scaled to 5 days, read as it is rather than against its own recent values), the larger its rise over the next 5 days beyond the coin's normal drift, and the strongest weeks carry most of it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
