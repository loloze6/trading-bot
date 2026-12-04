---
line: 7.g patterns
backtest: 103-01.g2.d1.b1_wide-cluster-more-coins_1d
idea tested: 103-01.g2.d1.b1_wide-cluster-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3689 USD
---
## Findings
- **F1:** On the explore half (4 coins, 120 non-overlapping 3-day cases in choppy calm), the tested ratio of 3-day to 20-day range barely predicts the 3-day excess return: slope t is 0.62 on all cases, 0.49 on the 71 cases with a positive 20-day return, and 0.27 on the 49 with a negative one. Across the three grid offsets it reads 0.62, -0.35 and 0.48, so here it cannot be told apart from 0.
- **F2:** The 20-day return looks like it separates the cases, but the sample is thin. Mean excess 3-day return is +0.14 % when the 20-day return is positive (71 cases) and -1.75 % when it is at or below 0 (49 cases). The lowest quartile of the 20-day return averages -3.8 % (30 cases), against +0.7 %, +1.6 % and -1.1 % for the other three. This matches the veto the tested idea already uses; it is not a new pattern.
- **F3:** The past 3-day return carries no stable sign. Its slope t is -2.21 only among the 49 cases with a negative 20-day return, one of about 24 slopes read in round 1. Across grid offsets it reads -1.01, -0.48 and -0.51, and its volatility-scaled form reads -0.21, -0.20 and 0.11. The terciles of the scaled 3-day return give +1.0 %, -3.0 % and +0.1 %, which is not graded.
- **F4:** Neither the day's direction nor where it closed in its range orders what follows. Terciles of the close's place in its range give -0.36 %, -0.04 % and -1.49 % (40 cases each). Wide down days give +0.9 % and wide up days -1.3 % (18 to 22 cases per cell), within noise.
- **F5:** The weekday shows no pattern among choppy calm days. Next-day mean returns run from -1.0 % (Thursday) to +0.6 % (Friday), with 61 to 65 days each.
- **F6:** The book's result is concentrated and uneven across coins. Its 10 best days sum to +51.9 % and its 10 worst to -45.1 %, out of a total of +30.5 % over 163 active days. BTC trades average +3.05 % net (24 trades) and LTC trades -1.05 % (45 trades). Trades sorted by entry forecast give +1.22 %, -1.30 % and +1.26 % by tercile, which is not graded.

## Ideas
- No ideas: Across the forecast, the 20-day and 3-day returns, the day's direction and close location, the weekday, the grid offsets, the held positions and the trades on 120 choppy-calm cases from 4 coins, no pattern stood out from chance beyond what the tested idea already uses. The only t above 2 (F3) does not hold across grid offsets.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
