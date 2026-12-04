---
line: 7.d confirmed, not profitable
backtest: 106-01.b2_deep-down-day-rebound_1d
idea tested: 106-01.b2_deep-down-day-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7626 USD
---
## Findings
- **F1:** The book fails only against holding (Sharpe minus holding's −0.20) because holding the coin in choppy agitated markets is very strong in this sample. On the explore half the coin's mean regime-day return is 77 bps, against a book mean allocation of only 0.25. On days with no position and no signal the coin earns −5.8 bps. On days the book holds a position without a fresh signal it earns 64 bps, and on signal days 129 bps. So the book is right to be in, but it is too small and stays in too briefly to keep up with holding's 2.28 Sharpe.
- **F2:** The tested grading holds only in the largest falls. By quartile of the day's fall (against the coin's usual 60-day daily move), the 3-day excess return is −1.23 %, −0.39 %, +0.94 % and +3.58 % (t 2.41, n 20 per quartile, 3-day grid). The 1-day excess is +2.71 % (t 2.70, n 67) after the largest quartile only, so most down days carry a forecast with no edge, and its cost is close to the 0.30 % round trip (unusual move per case +0.25 % = 0.9× cost).
- **F3:** The move after a large fall is spread over several days rather than paid on the next day alone. The 1-day excess is +2.71 % (t 2.70) on day 1, +1.00 % (t 1.32) on day 2 and +2.91 % (t 2.30) on day 3 after a top-quartile fall. Over longer horizons the larger half of falls earns +2.19 % over 5 days (t 1.14, n 28) and +22.7 % over 10 days (t 2.12, n 10), while the smaller half earns −2.28 % and −3.60 %. The information lies in the large fall and lasts beyond 3 days.
- **F4:** A book graded on the largest fall of the past 10 days (square-root size) comes closest to holding on regime days at the same cost:
- **F5:** A large fall after a falling 5 days carries most of the effect, and the prior fall alone does not. On the 3-day grid the 3-day excess is +6.98 % after a large fall that followed a 5-day fall (n 13), against +0.70 % after a large fall that followed a 5-day rise (n 20). The same prior fall earns −0.23 % with a small down day (n 15) and −0.71 % with an up day (n 37). The condition is not an effect of its own, and it fits the theory: forced selling and deleveraging accumulate into the day that pushes the coin to its range floor.

## Ideas
- `106-01.b2.d1_unusual-fall-ten-day-rebound` (from F2, F3, F4, F1): In a choppy, agitated market, on a down day, the larger the day's fall measured against the coin's usual daily move over the past 60 days, the larger the rise over the next 10 days.
- `106-01.b2.d2_capitulation-down-day-rebound` (from F5, F2, F1): In a choppy, agitated market, on a down day that ends a fall over the previous 5 days, the larger the day's fall, the larger the rise over the next 3 days.
- `106-01.b2.d3_recent-deep-fall-holding` (from F3, F4, F1): In a choppy, agitated market, the larger the coin's largest one-day fall of the past 10 days, the larger the rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
