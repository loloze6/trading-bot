---
line: 7.d confirmed, not profitable
backtest: 106-01.b2.g2.d2_day-and-slide-depth-rebound_1d
idea tested: 106-01.b2.g2.d2_day-and-slide-depth-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4486 USD
---
## Findings
- **F1:** The book is mostly a smaller copy of simply holding the coin. It holds a position on 89 % of the regime's bars, and on 44 % of them it is invested while the forecast is 0, kept in by the 5-bar minimum hold and the volatility sizing. On regime days the book earns +0.36 % a day against the coin's +0.77 %, with a correlation of 0.82 and a daily standard deviation of 3.0 % against 7.5 %. It therefore collects a fraction of the coin's drift with no timing edge, and its Sharpe trails holding's by 0.15.
- **F2:** The idea's information sits almost entirely in the largest one-day falls. Down days are split into terciles of the day's fall in usual 20-day moves, averaged over non-overlapping grid offsets:
- **F3:** The 10-day slide that the forecast multiplies in adds nothing and only blurs the signal. Down days in the terciles of the 10-day fall in usual moves earn −1.0 %, +0.4 % and −0.04 % above drift over 5 days (t −0.49, 0.20, −0.01). By the forecast's own terciles, down days earn −1.9 %, −0.6 % and +1.6 % (t ≤ 0.95).
- **F4:** The edge is spent right after the signal, and the holding afterwards dilutes it:
- **F5:** Being below the 200-day mean strengthens the large-fall case without being an effect of its own. Over 3 days, a large fall on a coin closing below its 200-day mean beats drift by +3.8 % (t 2.27, 17 cases per grid). The same below-mean bars without a large fall earn −0.86 % (t −0.63, 66 per grid). For down days on the 5-day grid, the terciles of distance to the 200-day mean go from +5.6 % (below) to −3.6 % (near) to −1.8 % (above). In a choppy market, being below the 200-day mean is the low side of the sideways range, which is the brief's range floor.
- **F6:** The tested signal is too small to pay its costs, but its strongest case is not. The tested cases carry an unusual move of +0.18 % per 5 days (t 0.26, 370 cases), which is 0.6 times the 0.30 % cost of a trade. The large-fall cases of F2 carry +4.4 % to +5.2 %, more than 10 times that cost.

## Ideas
- `106-01.b2.g2.d2.d1_outsized-fall-short-rebound` (from F2, F3, F4, F6, F1): In a choppy, agitated market, on a down day, the larger the day's fall relative to the coin's usual daily move over the past 20 days, the larger the rise over the next 3 days.
- `106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound` (from F5, F2, F6, F1): In a choppy, agitated market, on a down day that closes below the coin's 200-day mean, the larger the day's fall relative to the coin's usual daily move over the past 20 days, and the further the close sits below that mean, the larger the rise over the next 3 days.
- `106-01.b2.g2.d2.d3_outsized-fall-next-day-rebound` (from F4, F2, F1): In a choppy, agitated market, on a down day, the larger the day's fall relative to the coin's usual daily move over the past 20 days, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
