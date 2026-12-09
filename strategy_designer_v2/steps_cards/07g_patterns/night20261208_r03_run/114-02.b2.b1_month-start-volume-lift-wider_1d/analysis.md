---
line: 7.g patterns
backtest: 114-02.b2.b1_month-start-volume-lift-wider_1d
idea tested: 114-02.b2.b1_month-start-volume-lift-wider
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4047 USD
---
## Findings
- **F1:** The tested situation shows no edge in this half. The 81 bars with a forecast all fall on a month's first day, but only 80 % of them are long. Over the next 3 days, first days with a positive forecast fell short of the coin's drift by -81 bps (t -0.20, 16 cases on 8 days). Sorted by same-weekday volume ratio, the four quartiles of first days give -367, -320, +210 and -107 bps, which is not graded (17 cases each, every |t| ≤ 1.13).
- **F2:** The turn-of-month drift the brief expects points the right way but is weak. The 4 days from the close before a month's last day beat the coin's drift by +226 bps (t 1.48, 204 cases on 51 days). The next-day excess after d1, d2, d3 and d4 is +66, +81, -91 and +101 bps (|t| ≤ 1.41), against -21 bps on mid-month days (t -1.13).
- **F3:** Volume around the turn of the month is not heavier than usual for the weekday; it is lighter. The mean log same-weekday volume ratio is -0.32 on last days (t -3.73, 136 cases), and -0.31, -0.42 and -0.37 on days 1 to 3, against -0.20 on other days. By the brief's own test, this argues against scheduled buying as the cause.
- **F4:** The book only just pays. It was in the market on 92 days, earned a mean of 6.9 bps on those days and gained on only 44.6 % of them. Its 72 long trades averaged +4.37 % before fees and +4.27 % after. Its day-of-month means are -1.0 bps on day 1 (17 days), +14.3 on days 2 and 3, and -2.8 on day 4 (25 days each), all on very few days.
- **F5:** Most other angles show nothing beyond chance:
- **F6:** The one strong pattern is one the portfolio already holds. A close in the lowest fifth of the day's range in a choppy agitated market was followed by a 3-day excess of +734 bps (t 3.78, 21 cases on 13 days). The regime map already lists four long strategies on this low-close rebound in choppy agitated markets (076-02.b1, 077-01, 077-01.b1, 077-03.d1).

## Ideas
- No ideas: I looked at the turn-of-month days, volume against the same weekday, weekday, regime, past 1-day and 5-day moves, range, close position, the book's day-of-month returns and its trades. Nothing stands out from chance across that many angles: the turn-of-month drift has t 1.48, volume at the month's turn is lower rather than heavier, and the only strong pattern (a low close rebounding in a choppy agitated market) is already in the regime map.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
