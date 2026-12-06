---
line: 7.c no effect
backtest: 103-01.e1_aged-agitated-decline-ten-day-rebound_1d
idea tested: 103-01.e1_aged-agitated-decline-ten-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5293 USD
---
## Findings
- **F1:** In the explore half (BTC and LTC only, 308 falling-agitated coin-days), the rise after a falling agitated stretch does follow its age. On the 10-day grid, stretches of 15 days or less moved -3.7 % (BTC) and -4.8 % (LTC) against the coin's mean, and older ones moved +6.3 % and +10.5 %. Older minus younger is +12.8 % (Welch t 2.76, 17 against 13 cases), and the older side wins in every year: 2019 +11.3 % against -4.8 %, 2020 +9.9 % against -2.7 %, 2021 +6.1 % against -6.7 %.
- **F2:** The plan's median split (about 26 days) hid the effect, because the turn comes near day 20 and the rise does not keep growing after that. By age band on the 10-day grid the excess return is:
- **F3:** The 5-day horizon shows the same split on twice the cases. On the 5-day grid, stretches of 15 days or less moved -2.8 % (BTC) and -1.0 % (LTC), and older ones +3.0 % and +4.0 %. Older minus younger is +5.3 % (Welch t 2.39, 39 against 21 cases), with the older side ahead in each of 2019, 2020 and 2021. The 3-day terciles rise the same way: -0.58 %, +1.32 %, +1.33 %.
- **F4:** The age of the stretch grades the move, and depth and the time since the low do not:
- **F5:** The book's own day-by-day gain grows with age:
- **F6:** Size against cost: the verdict's total move per case is +0.31 %, below the 0.34 % trade. On the explore half, though, a 10-day case in a stretch older than 15 days moves +6 to +10 % against the coin's mean. That is about 20 times the cost, so an idea that excludes the young part of the stretch clears costs.
- **F7:** Caveat: the explore half holds only 2 coins (BTC, LTC), and the age bands at 10 days have 7 cases each. The step is consistent across both coins and all three years, but it rests on few independent cases.

## Ideas
- `103-01.e1.c1_aged-agitated-decline-five-day-rebound` (from F1, F3, F4, F5): In a falling, agitated market, a coin's rise over the next 5 days grows with how many days it has spent in its current falling, agitated stretch: in the stretch's first weeks it keeps falling, and past them the older the stretch, the larger the rise.
- `103-01.e1.c2_month-old-agitated-decline-rebounds` (from F2, F4, F6): In a falling, agitated market, a coin's rise over the next 10 days grows with how many days it has spent in its current falling, agitated stretch through the stretch's first month, and stays high after it, whatever its depth below its recent high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
