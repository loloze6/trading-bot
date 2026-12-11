---
line: 7.b inconclusive
backtest: 122-03_up-day-volume-share-continues_1d
idea tested: 122-03_up-day-volume-share-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4964 USD
---
## Findings
- **F1:** The test's own result is on the side the idea predicts but short of the bar: the slope is +0.00181 with t 1.47 on 2014 independent grid cases, the top third of forecasts beats the bottom third by +1.58 %, and the unusual move per case is +0.95 % (t 1.41 over 774 days, strength 0.052).
- **F2:** On the explore half the effect is weak but points the right way on most coins and holds up against the coin's own recent rise. On the 5-day grid, the forecast's slope has t 0.80 (933 cases) and the raw up-day share's slope has t 1.10 (848 cases). The slope is positive on 6 of 9 coins, with no coin reaching |t| 1. With the 10-day return added to the regression, the share's t rises to 1.30 (432 cases), while the 10-day return's own t is -0.90.
- **F3:** The effect is not confined to one agitation or one horizon. On the 5-day grid, the slope's t is 0.85 in agitated (362 cases) and 0.76 in calm (214 cases). Over 10 days it is 0.57 (464 cases), and over 20 days it is -1.11 (228 cases). So no amended regime or horizon shows it more clearly than the plan's.
- **F4:** The effect is uneven over time, which is what too few cases looks like. Only 2021 has a clearly positive slope (t 1.44, 359 cases). The years 2016 to 2019 have small negative slopes (t -0.37 to -0.81, 50 to 149 cases each). By share quintile, the mean excess return is not monotone: -0.08 %, +0.34 %, -2.72 %, +2.48 %, +3.11 %.
- **F5:** The brief's regime is the right place for the effect. Over all bars, the raw share's 5-day slope has t 1.10 in rising (848 cases), against 0.50 in falling (640) and -0.93 in choppy (494). This supports keeping the idea unchanged and adding cases rather than narrowing it.
- **F6:** The idea's move is large enough to trade. The total move of +1.80 % per case is 5.6 times the 0.32 % cost of a trade, and the unusual move is 3.0 times that cost. The step 6 book passed every measure: Sharpe 1.47, 0.35 above holding's, Calmar 1.16. What is unclear is how sure the effect is, not whether it can pay.

## Ideas
- `122-03.b1_up-volume-share-more-coins` (from F1, F2, F3, F4, F5, F6): In a rising market, the larger the share of the coin's volume over the last 10 days that was traded on its up days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
