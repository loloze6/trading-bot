---
line: 7.b inconclusive
backtest: 114-02_month-start-volume-lifts-price_1d
idea tested: 114-02_month-start-volume-lifts-price
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3845 USD
---
## Findings
- **F1:** Step 5's result points the way the idea predicts but falls short of the bar: slope t +1.27 on 924 first-of-month cases over 124 dates, a top-third minus bottom-third excess of +1.68 %, and a size of +1.07 % per case (t 1.64 over 117 days, strength 0.154). The total move of +1.32 % is 3.9 times the 0.34 % cost of a trade.
- **F2:** On the explore half (272 cases, 68 dates), the date-clustered slope t rises then falls with the horizon: 0.20 at 1 day, 1.81 at 2 days, 2.54 at 3 days, 2.26 at 4 days, 1.96 at 5 days and 0.81 at 7 days.
- **F3:** The top-minus-bottom-third gap grows the same way, from +0.07 % at 1 day to +2.21 % at 2 days, +4.60 % at 3 days and +6.21 % at 4 days, so the plan's 2-day horizon catches only the start of the move.
- **F4:** The grading is monotonic across forecast thirds, low / mid / high: the 2-day excess is +0.07 % / +1.86 % / +2.55 % and the 5-day excess is -0.67 % / +3.61 % / +6.35 % (Spearman 0.110, p 0.069).
- **F5:** The move does not start on the signal day: the slope of the first day's own return on the forecast has t 0.48, and the 1-day slope has t 0.20, so the price follows heavy first-day volume over the next 2 to 4 days rather than with it.
- **F6:** The effect is not stable across subsets, and each subset is small. By time, the 2-day and 5-day slope t is 0.91 and -0.30 in 2016–2019 (100 cases) against 1.68 and 2.54 in 2020–2021 (172 cases). By trend it is 1.58 and 1.91 in rising markets (130 cases) against 0.41 and 0.17 in falling ones (77). By coin, the correlation is positive on ADA 0.43, DOGE 0.71, FIL 0.57 and TRX 0.42 but negative on ATOM -0.16 and XMR -0.14.
- **F7:** The test is short of cases more than of effect. The explore half holds only 272 cases on 68 dates, the record ran 10 coins (AVAX and LDO did not run), and 13 coins with daily data in the available folds were not used (BTC, LTC, XRP, ZEC, LINK, UNI, AAVE, SOL, INJ, NEAR, SUI, TAO, ONDO).

## Ideas
- `114-02.b1_month-start-volume-more-coins` (from F1, F4, F7): At the close of the first day of a calendar month, the more that day's volume exceeds the coin's usual volume for the same weekday over the past 12 weeks, the more the coin's price rises over the next 2 days.
- `114-02.b2_month-start-volume-three-day-lift` (from F2, F3, F5): At the close of the first day of a calendar month, the more that day's volume exceeds the coin's usual volume for the same weekday over the past 12 weeks, the more the coin's price rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
