---
line: 7.b inconclusive
backtest: 062-01.b1.b1_choppy-calm-falls-ten-days_1d
idea tested: 062-01.b1.b1_choppy-calm-falls-ten-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3665 USD
---
## Findings
- **F1:** Step 5's result is on the side the idea predicts but too weak to read: the short-side 10-day excess return is +1.12 % with a day-clustered t of 1.01 over 120 grid cases on 78 days. The size is +0.68 % (t 0.69, 178 days, strength 0.056), and the total move of +0.18 % per case is only 0.5 times the 0.34 % cost of a trade.
- **F2:** The test already used every coin and fold available (19 coins, folds A to D), so more data cannot sharpen this result. The answer has to come from where the effect shows.
- **F3:** In the explore half (choppy calm grid bars, 10-day horizon), the effect sits in the largest falls. The most-fallen quartile of the swing-scaled 5-day return gives +11.4 % excess (t 4.6, 9 cases on 7 days), against +0.7 % to +3.5 % in the other three quartiles. The Spearman correlation between the scaled 5-day return and the short excess is -0.35.
- **F4:** A longer fall marks the effect more sharply than the 5-day one. Cases with a negative swing-scaled 20-day return give +10.0 % excess (t 4.66, 15 cases on 11 days), and the most-fallen quartile of that 20-day measure gives +12.4 % (t 4.0).
- **F5:** The 20-day result is on the predicted side on every coin in the explore half: BTC +11.7 % (t 2.8), LTC +6.0 % (t 1.9), XMR +10.8 % (t 3.2), ADA +15.4 % (2 cases). Its total move of +8.2 % per case is far above the 0.34 % cost of a trade.
- **F6:** The plan's forecast blurs the grading because it is standardised against its own last 60 values. Among the strategy's own short cases at 10 days, the strongest forecast quartile earns +8.0 % against +4.9 % for the weakest (t 1.4 vs 2.2). At 5 days the strong half earns +1.3 %, below the weak half's +4.4 %.
- **F7:** A 20-day horizon is not the answer, because its gain does not grow with the fall. Every 5-day-fall quartile is positive at 20 days, including the most-risen one (+14.2 %, t 2.3), and the weak forecast half (t 3.5) beats the strong half (t 1.2). That points to the explore period's own drift rather than the fall's size.

## Ideas
- `062-01.b1.b1.b1_choppy-calm-long-falls-continue` (from F1, F2, F3, F4, F5, F6): In a choppy, calm market, a coin whose 20-day return is more negative, measured against its 30-day daily swing, falls further over the next 10 days. The larger the swing-scaled 20-day fall, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
