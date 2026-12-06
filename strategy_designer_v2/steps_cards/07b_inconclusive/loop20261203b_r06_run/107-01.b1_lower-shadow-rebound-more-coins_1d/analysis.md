---
line: 7.b inconclusive
backtest: 107-01.b1_lower-shadow-rebound-more-coins_1d
idea tested: 107-01.b1_lower-shadow-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3542 USD
---
## Findings
- **F1:** Step 5's main measure sits just short of the bar on the predicted side: the slope's t is 1.99 over 1095 cases on 480 days, and the top-third excess is +0.51 %. The idea's size per signal is nil: the unusual move is -0.32 % (t -0.60, 579 days), and the total move of +0.14 % is half of one trade's 0.31 % cost.
- **F2:** The effect is mixed by the colour of the day. On regime days that close below their open, the 3-day excess return rises with the shadow (day-clustered slope t 2.24, 136 cases), with terciles at +0.09 %, -0.38 % and +5.19 % excess (total +6.13 % in the top tercile). On days that close above their open, the slope is flat (t 0.54, 145 cases) and the top tercile earns only +0.63 %.
- **F3:** The down-day effect is not carried by one year. Without 2017 its slope t is 2.42 (110 cases). Every coin's down-day slope is positive (LTC t 1.59, XMR 2.38, XRP 0.38, ZEC 1.87). Pooling both day colours, the slope without 2017 falls to t 1.09 (234 cases).
- **F4:** The effect shows at the plan's 3-day horizon only. Across all regime cases, the shadow's slope t is 2.13 at 3 days, against -1.42 at 1 day, 0.08 at 5 days and -1.26 at 10 days, so a change of horizon does not sharpen it.
- **F5:** The effect lives in the brief's regime. Over 3 days, the top shadow tercile earns +2.43 % excess in rising agitated bars, against -0.28 % on the other bars (305 cases). The gain sits in the longest shadows: the top quintile earns +3.14 % excess and the four other quintiles +0.51 % to +1.13 % (Welch t 1.26 against the rest).
- **F6:** The plan already used every coin and every fold the data holds (19 coins, folds A to D), so no more data is available to run the idea unchanged.

## Ideas
- `107-01.b1.b1_red-day-lower-shadow-rebound` (from F1, F2, F3, F4, F5, F6): In a rising, agitated market, on a day that closes below its open, the longer the day's lower shadow (the distance from its close down to its low) is against the coin's average daily range over the past 20 days, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
