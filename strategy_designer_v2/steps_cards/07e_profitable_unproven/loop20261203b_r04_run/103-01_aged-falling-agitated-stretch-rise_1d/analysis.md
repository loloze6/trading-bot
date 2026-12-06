---
line: 7.e profitable but not proven
backtest: 103-01_aged-falling-agitated-stretch-rise_1d
idea tested: 103-01_aged-falling-agitated-stretch-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5583 USD
---
## Findings
- **F1:** The book's gain in this sample comes from a single coin, LTC, the only coin in the explore half, over 172 regime days in four windows. Its mean is 36.2 bps a day, of which 17.6 bps is the market's own rise, and it stays under holding LTC on the same days (49.8 bps a day). Its day t is only 1.69, and the 10 best days carry 121 % of the summed gain.
- **F2:** The book loses in the first 20 days of a falling, agitated stretch and earns after them, and the gain grows with age. By stretch age the book earns -17.4 and -8.6 bps a day at 0–10 and 10–20 days, then 34.3, 92.6 and 152.1 bps a day at 20–30, 30–40 and 40–70 days. Holding LTC follows the same pattern: -16.3, -19.2, +36.3, +153.7 and +183.4 bps a day.
- **F3:** The young/old split points the same way in all four windows. Holding LTC earns more after day 20 of the stretch than before it: w10 +229 vs -108 bps a day, w13 +68 vs +65, w14 +50 vs -43, w17 +87 vs +15.
- **F4:** The effect is clearer over 10 days than over the plan's 5 days. On the non-overlapping grid, stretches up to 20 days old end 7.04 % under LTC's normal drift over 10 days (t -2.31, 8 cases), and stretches 20–40 days old end 16.40 % above it (t 2.56, 7 cases). At 5 days the same bins read -1.69 % (t -1.14) and +5.67 % (t 1.60).
- **F5:** The slope of the excess return on the stretch's own age is positive on every grid offset. All 5 offsets at 5 days are positive (0.17 to 0.23 % per day of age, t 1.50 to 2.23, about 33 cases each), and all 10 offsets at 10 days (0.12 to 0.52 % per day, t 0.51 to 2.57, 15 to 18 cases each). The plan's standardised, clipped forecast measured a size of -0.01 % (t -0.01), so the plain age carries a grading the standardised forecast did not show.
- **F6:** Depth does not grade the rebound the way age does. At 5 days the quartiles of the 60-day drawdown read -2.1, +4.6, +4.3 and +6.8 % with no t above 1.4, and the days since the 20-day low read +2.8, -0.7, +6.3 and -0.1 %.

## Ideas
- `103-01.e1_aged-agitated-decline-ten-day-rebound` (from F2, F3, F4, F5, F6): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days. Young stretches keep falling, and stretches past their first weeks rebound more the older they are.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
