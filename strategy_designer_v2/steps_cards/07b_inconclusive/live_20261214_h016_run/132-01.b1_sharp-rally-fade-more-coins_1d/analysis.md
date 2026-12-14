---
line: 7.b inconclusive
backtest: 132-01.b1_sharp-rally-fade-more-coins_1d
idea tested: 132-01.b1_sharp-rally-fade-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2470 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but is too weak to confirm. The 54 cases have a mean unusual 3-day short gain of +1.16 % (0.128 of a usual 3-day move of 8.81 %). Its t is only 1.04 over 48 case-days, with the cases of one day summed. So the problem is too few cases, not a wrong sign.
- **F2:** The record ran on only 7 coins (BTC, ETH, LTC, ZEC, ATOM, DOGE, ALGO), and many of those have few windows (ALGO 1, DOGE 2, ATOM 4). The idea named 19 coins. XMR and XRP have data in all four folds, and ADA, LINK, SOL, AVAX, INJ, NEAR, TRX, UNI and SUI add folds A and D, so much more data is available than the test used.
- **F3:** In the explore half, days scaled 2 or more in choppy agitated are rare: 20 cases on 19 days counted on every bar. Coin by coin they scatter: ETH -5.9 % (4 cases), LTC -1.8 % (7), ZEC +3.0 % (6). The mean 3-day short gain is -0.4 % (t -0.20), so any one slice is too thin to read.
- **F4:** The market's own moves in this regime drown part of the effect. Across all choppy agitated days the coin rises more than its normal drift. Short-direction unusual 3-day gain after days scaled 0 or less is -1.2 % (t -1.48, 197 days), and the 5-day gain is -2.9 % (t -2.78). After rallies scaled 1.5 to 2 it turns to +1.9 % over 3 days and +3.3 % over 5 days (t 2.61, 20 days). Against the regime's own baseline, sharp rallies fade by about 3 points.
- **F5:** The grading the idea claims is not visible, and neither is the brief's volume reason. In the full test the upper half of scaled rises fell less than the lower half (difference -1.58 %). In the explore half, among rallies scaled 1.5 or more, the lowest-volume third faded most over 5 days: +4.7 % (t 2.31) against +1.7 % (t 0.62) for the highest-volume third.

## Ideas
- `132-01.b1.b1_sharp-rally-fade-all-coins` (from F1, F2, F3): In a choppy, agitated market, when a coin closes a day sharply up, its one-day return large against its usual daily swing over the past 20 days, its price falls over the next 3 days, and the larger the day's rise against that swing, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
