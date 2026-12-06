---
line: 7.e profitable but not proven
backtest: 103-01.g2.d1.b1_wide-cluster-more-coins_1d
idea tested: 103-01.g2.d1.b1_wide-cluster-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4051 USD
---
## Findings
- **F1:** Most of what the book earns on the regime days in the explore half is the market's own rise, not timing: its held positions gained 0.299 in summed daily contributions, of which the position times the coin's mean daily return accounts for 0.252, leaving 0.046 of timing.
- **F2:** The timing is one coin's: on held days BTC carries +0.106 of timing (24 trades, mean net +3.05 %), LTC -0.099 (45 trades, mean net -1.05 %) and ZEC +0.040 (14 trades, mean +0.60 %); the ten best held coin-days make 174 % of the book's total gain.
- **F3:** The gain sits in two windows: w18 (2021) carries 0.164 and w14 0.116, while w4 lost 0.079 and w8 lost 0.060.
- **F4:** The idea's own ratio does no work where the book trades in the explore half: on the 3-day grid in choppy calm, the 3-day excess return regressed on the range ratio has a t of 0.61 (120 cases), and 0.38 when the 20-day return is positive (71 cases); on held days the mean gain per ratio tercile is flat (+0.40 %, +0.27 %, +0.44 %). With a positive 20-day return, the narrowest third of ratios even rose most over 3 days (+3.19 % against +0.33 % and +0.37 %).
- **F5:** What sorts the held days is where the coin sits after its recent gain. Held days in the lowest third of the 20-day high-low range (mean location 0.59) gained +0.92 % a day (timing +0.70 %), against +0.07 % and +0.11 % in the middle and top thirds. Held days in the lowest third of 5-day return gained +0.48 %, against +0.04 % in the top third. Held days in the top third of 20-day return lost 0.26 %, against +0.63 % and +0.74 % in the lower two.
- **F6:** On the 3-day grid with a positive 20-day return (71 cases), the 3-day excess return falls with the 20-day range location (slope -0.084, t -1.49) and with the 20-day return itself (slope -0.119, t -1.67). By 20-day return quartile, the 3-day rise is +1.47 % and +2.58 % in the mildly negative and mildly positive quartiles, against -0.14 % in the strongest quartile (mean +34 %).

## Ideas
- `103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain` (from F5, F6, F4, F2): In a choppy, calm market, for a coin that has gained over the past 20 days, the lower its close sits inside its 20-day high-to-low range, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
