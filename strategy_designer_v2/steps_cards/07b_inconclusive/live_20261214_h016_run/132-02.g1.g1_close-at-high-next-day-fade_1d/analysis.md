---
line: 7.b inconclusive
backtest: 132-02.g1.g1_close-at-high-next-day-fade_1d
idea tested: 132-02.g1.g1_close-at-high-next-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3603 USD
---
## Findings
- **F1:** In the explore half the close's place in its range ranks the next day as the idea says: the top third of closes averaged -0.47 % excess next-day return and the bottom third +0.65 %, a difference of -1.12 % with Welch t -2.08 (200 coin-days each, 600 in the regime). This matches step 5's -0.52 % difference at t -1.79 on the full data, which is on the predicted side but short of the bar.
- **F2:** The test is short of cases, not short of a consistent sign. The choppy agitated regime covers only 6 % of the coins' days, leaving 600 coin-days on just six coins. The top-minus-bottom difference is negative in 8 of the 9 windows with regime days, and negative on the three coins with most days: BTC -1.43 % (t -1.31, 109 days), LTC -1.31 % (t -1.32, 191) and ZEC -1.42 % (t -1.32, 181).
- **F3:** The effect lives at the idea's own one-day horizon. On non-overlapping samples the top-minus-bottom difference is -1.12 % (t -2.08) over 1 day, -0.77 % (t -0.76) over 2 days and -0.08 % (t -0.05) over 3 days, so a longer horizon would not sharpen it.
- **F4:** Volume does not grade the fade. Among top-third closes, the next day averaged -0.85 % on the heaviest volume third, +0.27 % on the middle third and -0.78 % on the lightest third, so a volume condition would not separate the effect and would cut the cases further.
- **F5:** Against cost, the move is small. Step 5's size per case is an unusual move of +0.09 % (t 0.39, 512 days) and a total move of -0.06 %, against a trade cost of 0.31 %. Even the explore half's top-third mean of -0.47 % barely covers the cost.

## Ideas
- `132-02.g1.g1.b1_close-at-high-fade-more-coins` (from F1, F2, F3): In a choppy, agitated market, the higher a day closes within its own high-to-low range, the more the price falls over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
