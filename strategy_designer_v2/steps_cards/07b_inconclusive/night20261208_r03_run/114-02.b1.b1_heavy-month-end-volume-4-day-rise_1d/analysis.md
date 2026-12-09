---
line: 7.b inconclusive
backtest: 114-02.b1.b1_heavy-month-end-volume-4-day-rise_1d
idea tested: 114-02.b1.b1_heavy-month-end-volume-4-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4439 USD
---
## Findings
- **F1:** The volume grading the idea rests on is not present in the explore half: across 204 month-end cases on 51 days, the Spearman correlation of the forecast with the 4-day excess return is -0.05. The forecast quintiles give -0.56 %, +2.43 %, +1.74 %, -1.81 % and +0.61 %, so the heaviest-volume fifth (ratio 1.95) earns about the same as the lightest (ratio 0.34). Step 5's full-data slope t is +1.20 on the idea's side, but its size is an unusual move of +0.01 % per case (t 0.01, 93 days, 0.008 of a usual move of 10.56 %).
- **F2:** Volume at the turn of the month is lighter than usual, not heavier: on the last day and days 1–3 the median same-weekday volume ratio is 0.669 against 0.742 on other days, and the mean log ratio is -0.371 against -0.269 (1,088 against 7,198 coin-days). The brief's own volume prediction fails.
- **F3:** The price lean the brief describes shows only weakly. Clustered by day, turn days average +0.58 % excess a day against +0.005 % on other days (Welch t 1.67, 255 against 1,798 days). The turn days are ahead in 10 of 17 windows. The lean sits mainly on the 3rd day (+1.00 %, t 1.64), while the 1st day is +0.06 % (t 0.09) and the last day +0.47 % (t 0.91).
- **F4:** The month-end 4-day excess is dominated by the market's own moves rather than by the signal:
- **F5:** No horizon rescues the effect: the month-end excess return from 1 to 7 days has a day-clustered t between 0.04 and 0.94 (204 cases, 51 days). The 4-day horizon of the plan is among the weakest (+0.47 %, t 0.04).
- **F6:** A different grading does not appear either: the coin's prior 20-day move does not grade the 3-day excess after month-end (Spearman 0.012). Its quintiles are U-shaped, at +1.69 %, +1.07 %, +0.29 %, +0.81 % and +4.23 %.

## Ideas
- `114-02.b1.b1.b1_month-end-volume-more-coins` (from F1, F3): At the close of the last day of a calendar month, the more that day's volume exceeds the coin's usual volume for the same weekday over the past 12 weeks, the more the coin's price rises over the next 4 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
