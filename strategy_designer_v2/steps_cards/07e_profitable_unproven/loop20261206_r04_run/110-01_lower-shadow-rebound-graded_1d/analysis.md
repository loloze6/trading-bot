---
line: 7.e profitable but not proven
backtest: 110-01_lower-shadow-rebound-graded_1d
idea tested: 110-01_lower-shadow-rebound-graded
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.6142 USD
---
## Findings
- **F1:** The book earns mostly from being long while the coin rose, not from timing. It was long on 98 % of its 522 regime coin-days, at a mean position of 0.41. Of its mean day gain of 26.0 bps (t 2.21, 249 days), 11.9 bps is the market's own rise and 14.1 bps is timing, with a timing t of only 1.20.
- **F2:** The shadow, the idea's own situation, does not grade the next move inside the regime. Its Spearman correlation with the 3-day return is -0.178 (150 grid cases). The 3-day return by shadow quintile goes from +2.8 % in the shortest fifth to +1.7 % in the longest, through -0.2 % in the fourth. This agrees with step 5's slope t of -0.45.
- **F3:** The gain rests on a few coin-days. The top 10 of 522 coin-days carry 0.727 of the summed gain of 1.466. Without them, the book's mean day gain falls to 12.6 bps with t 1.29. Those 10 days are spread over BTC, LTC, XRP and ZEC, in windows w7, w10, w13 and w17.
- **F4:** The book earned where it was well into a falling agitated period, not at its start. On coin-days 0–9 of a regime period the coin returned -10.6 bps a day and the book -3.8 bps (149 days). On days 10–29 it was +47.0 / +18.9 bps (231 days), and on days 30–59 +124.4 / +75.5 bps (141 days).
- **F5:** Grading by days into the regime period, the excess return rises across terciles at every horizon:
- **F6:** The age effect points the same way on every coin and in most windows. The 5-day excess return before and after day 20 of the period was:
- **F7:** The age effect is the age of the falling agitated state itself, not time spent under the long mean. The number of days in a row the close has stayed under its 200-day mean shows no grading of the excess return: tercile spreads have t 0.43, 0.00, -0.09 and 0.11 at 1, 3, 5 and 10 days.

## Ideas
- `110-01.e1_aged-falling-agitated-rebound` (from F4, F5, F6, F7, F1): In a falling, agitated market, the more days in a row the coin has stayed falling and agitated, the larger its rise over the next 5 days. Late in a long stretch of falling, swinging trade, the selling is spent and the coin rebounds more than early in the stretch.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
