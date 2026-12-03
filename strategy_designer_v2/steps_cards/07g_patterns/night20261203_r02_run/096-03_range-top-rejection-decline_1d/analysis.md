---
line: 7.g patterns
backtest: 096-03_range-top-rejection-decline_1d
idea tested: 096-03_range-top-rejection-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4288 USD
---
## Findings
- **F1:** The tested situation points the wrong way on these coins. In the backtest record the tested idea's cases rose more than the drift: the unusual move in the short direction was -1.53 % per case (t -1.58, 96 days). On the explore half, choppy calm days whose high reached the prior 30-day high but closed below it were followed by an unusual 3-day move of +0.84 % (t 0.51, 13 cases, 11 days).
- **F2:** Shadow length did not grade a fall. Across choppy calm grid days, the upper shadow measured in prior 30-day mean ranges gave a Spearman correlation with the unusual 3-day move of +0.108 (p 0.24, 119 cases). Its top quintile (mean 0.81 ranges) gave -1.39 % (t -0.94), and its bottom quintile gave -1.63 % (t -1.43).
- **F3:** Choppy calm as a whole drifts down. Every choppy calm grid day had an unusual 3-day move of -1.14 % (t -1.74, 164 cases, 116 days), against +1.14 % in choppy agitated (145 cases).
- **F4:** No situation inside choppy calm graded the fall beyond that drift.
- **F5:** The one cell that does stand out is not graded. Wednesday closes in choppy calm were followed by -3.88 % over 3 days (t -4.79, 25 cases). The 1-day weekday returns on all choppy calm bars do not repeat it: Wednesday -0.68 % (t -0.94) and Thursday -0.99 % (t -2.12). A weekday is an on/off condition with no grading, so it cannot become an idea under the rules.

## Ideas
- No ideas: In choppy calm, the range-top rejection was followed by a rise rather than a fall (F1). Shadow length did not grade the move (F2). Beyond the regime's own downward drift (F3), none of the roughly 30 situations, weekdays and shapes examined gave a graded short effect that stands out from chance (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
