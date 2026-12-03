---
line: 7.g patterns
backtest: 064-01_falling-calm-stretch-keeps-falling_1d
idea tested: 064-01_falling-calm-stretch-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3532 USD
---
## Findings
- **F1:** In the explore half, the tested stretch did not grade the next 5 days' fall in falling calm markets: on 156 grid cases, the slope of the short-side excess return on the stretch had t -1.05 (Spearman -0.07). The quintile means ran from 2.11 % for the deepest stretch to 1.30 % for the nearest, with no order between them. This matches step 5's whole-sample slope t of 0.80 on 722 cases.
- **F2:** The strongest pattern was a deeper fall over the last 5 days, in units of the coin's own daily swings, followed by a larger 5-day fall. On 156 cases the slope t was -2.25, but only -1.86 with the cases of one day taken together (86 days). Its sign held in 4 of 6 windows. It vanished over 10 days: t -0.09 on 77 cases.
- **F3:** A large last-day fall in swing units pointed the same way but was no stronger. Its slope t was -2.04, or -1.89 with cases of one day together (86 days). The top-tercile mean was 0.66 % against 2.32 % for the bottom tercile.
- **F4:** Cases later in a falling calm period fell more over 5 days. The slope t was 2.13 on 181 cases, but only 1.08 with cases of one day together (96 days), and the sign held in 2 of 7 windows. Over 10 days the day-clustered t was 1.15 on 47 days.
- **F5:** The book's daily gain also changed with the period's age, with no test of significance. It was -0.21 % a day on the first 20 days of a period (400 coin-days), against +0.54 % a day on days 40 to 80 (233 coin-days).
- **F6:** The short side earned 1.07 % excess per 5-day case over all 181 explore cases, but this was not steady. By window the mean ran from -5.65 % in w13 to +3.90 % in w9. By coin it ran from -3.17 % on XRP to +2.08 % on LTC. Two coins, BTC and LTC, held 143 of the 181 cases.
- **F7:** Other angles showed no pattern with |t| above 1. These were the 20-day return, the close's place in the day's range, the day's range, volume, the distance to the 20-day low or high, the change in swing size, the count of down days, and the weekday.

## Ideas
- No ideas: I looked at 12 features of the bars, 2 horizons, weekdays, coins, windows and the period's age. None stood out once the cases of one day were taken together: the best was a 5-day fall continuing, at t -1.86, which disappears over 10 days. So no pattern here is strong enough to support an idea in falling calm markets on the short side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
