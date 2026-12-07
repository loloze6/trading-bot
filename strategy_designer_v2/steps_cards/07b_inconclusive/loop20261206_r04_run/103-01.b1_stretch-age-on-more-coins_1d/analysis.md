---
line: 7.b inconclusive
backtest: 103-01.b1_stretch-age-on-more-coins_1d
idea tested: 103-01.b1_stretch-age-on-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3800 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. On all windows, the older half beat the younger half by 1.60 % over 5 days, with a Welch t of 1.55 on 365 grid cases (182 older, 183 younger). Data is not what is missing: the test already used every coin and every fold available.
- **F2:** On the explore half (81 grid cases, 4 coins), the effect is a step rather than a smooth slope. The two younger age quartiles (mean ages 6 and 18 days) are followed by 5-day excess returns of -1.24 % and -0.10 %. The two older quartiles (ages 31 and 49 days) are followed by +5.33 % and +4.57 %. Older minus younger has a Welch t of 2.44 at 5 days, 1.68 at 10 days and 0.92 at 20 days.
- **F3:** The older half's own 5-day excess return over holding is +4.85 % (t 2.93, 39 cases), and +6.35 % over 10 days (t 3.03).
- **F4:** Stretch age and depth move together. Age has a Spearman correlation of 0.746 with the fall from the 60-day high. Inside the deeper half of falls, age still separates the outcomes: older +6.45 % against younger -1.07 % over 5 days (t 2.00, 36 cases). Inside the shallower half it separates them less: +5.72 % against +2.33 % (t 1.15).
- **F5:** Across all cases the idea's size is small. The unusual move is -0.54 % per case (t -0.49, 77 days) and the total move is +0.12 %, which is 0.4 times the 0.29 % cost of a trade. The young stretches, whose 5-day excess is negative (F2), cancel the gain of the old ones.
- **F6:** The age effect is not uniform across coins or years. LTC (t 1.90) and ZEC (t 2.05) carry most of it and BTC is weaker (t 0.97). It holds in 2019 and 2021 (older +7.4 % and +5.8 % against younger -1.0 % and -2.6 %) and is reversed in 2018, but 2018 has only 6 cases.

## Ideas
- `103-01.b1.b1_aged-deep-agitated-decline-rebounds` (from F1, F2, F4, F5): In a falling, agitated market, when the coin stands deep below its 60-day high, the more days it has spent in its current falling, agitated stretch, the larger its rise over the next 5 days.
- `103-01.b1.b2_stretch-age-rebound-ten-days` (from F2, F3, F5): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
