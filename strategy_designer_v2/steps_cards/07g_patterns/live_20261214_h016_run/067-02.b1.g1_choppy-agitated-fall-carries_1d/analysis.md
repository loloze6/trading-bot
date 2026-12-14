---
line: 7.g patterns
backtest: 067-02.b1.g1_choppy-agitated-fall-carries_1d
idea tested: 067-02.b1.g1_choppy-agitated-fall-carries
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3710 USD
---
## Findings
- **F1:** In choppy agitated markets the book's short days lost money: 399 coin-days in a short position averaged -18.5 bps a day (t -1.39, hit rate 45.9 %). The 137 trades lost a mean -7.28 % net with only 27.7 % winners, over a median hold of 10 days.
- **F2:** The size of the fall did not grade the result. Trades in the three entry-forecast terciles lost about the same (-7.96 %, -5.93 %, -7.92 % net). The book's daily gain grew worse, not better, as the 20-day stretch rose across terciles (-4.3, -10.0, -22.3 bps).
- **F3:** The 20-day stretch on choppy agitated grid days pointed the wrong way for the brief's short side, and not reliably. Over 10 days the low tercile's excess return was -2.71 % and the high tercile's +2.03 % (Spearman 0.119, p 0.37, 58 cases). Over 3 days it was +0.02 % against +3.04 % (t 1.49, 184 cases). So falls were not followed by more fall beyond the coin's drift.
- **F4:** None of the other bar measures stood out from chance once the number of tests is counted. I read about 30 feature-and-horizon pairs: the 5-day stretch, the 1-day move, close location, day width, distance to the 20-day high and low, the volume ratio, the 50-day mean gap, the 20/90-day volatility ratio, down-volume, the 60-day return and the up-streak.
- **F5:** The regime is thin and its result swings by year and coin.
- **F6:** The book's 20 worst and 20 best short days had the same context. Their mean 20-day stretch was -0.92 against -0.90, and their volatility ratio -0.76 against -0.72. The volume ratio (+0.14 against -0.13) is one of several differences read on 20 cases, so it is not a finding.

## Ideas
- No ideas: In choppy agitated markets, no angle gave a short-side pattern that stands out from chance after about 30 tests on 58 to 184 independent cases. The angles were the forecast, positions, trades, years, coins, weekdays, volatility level, volume, bar shape and the book's best and worst days. The tested fall-continuation effect pointed the other way and was not graded.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
