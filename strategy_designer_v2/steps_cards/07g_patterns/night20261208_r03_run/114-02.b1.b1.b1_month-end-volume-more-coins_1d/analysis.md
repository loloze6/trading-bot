---
line: 7.g patterns
backtest: 114-02.b1.b1.b1_month-end-volume-more-coins_1d
idea tested: 114-02.b1.b1.b1_month-end-volume-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4096 USD
---
## Findings
- **F1:** In an agitated market, a day whose return is in the bottom fifth of all days, scaled by the coin's 60-day daily swing, is followed by a next-day return 147 bps above the coins' normal one-day drift (t 3.29 by day, 150 days, 280 cases); no other cell of the 18 cells of one-day move fifth by agitation reaches |t| 2.
- **F2:** The rebound is graded with the size of the fall: on agitated down days split into fifths by their scaled return, the next day's excess return falls from +170 bps (t 2.97, 105 days) to +138 (t 2.80) to +34 (t 0.74), then to -18 and -19 for the mildest falls; the slope is 112 bps per standard deviation of fall (naive t 2.67, 796 cases).
- **F3:** The agitated down-day rebound is positive in every trend (rising +105 bps, t 1.99, 113 days; choppy +176, t 2.20, 37 days; falling +275, t 2.54, 24 days) and in every year 2017 to 2021 (+70 to +290 bps); it is positive in 5 of 7 coins, with ATOM -5 bps over 52 days and TRX -4 bps over 7 days the exceptions.
- **F4:** The rebound is a one-day effect: from the same agitated down days on each horizon's own grid, the excess is +147 bps over 1 day (t 3.29), then +133 over 2 days (t 1.35), +165 over 3 days (t 0.96) and +133 over 4 days (t 0.71), so nothing is added after the first day.
- **F5:** In a calm market the same pattern is weak and not graded: only the largest fifth of falls is followed by a positive next day (+94 bps, t 1.87, 99 days), and the other four fifths are at -6 to -76 bps.
- **F6:** The brief's turn-of-month effect is not in these bars: the next-day excess return is +34 bps (t 0.88, 204 days) on the month's first three days and +4 bps (t 0.06, 51 days) on its last day; after the last day, the 4-day excess by volume tercile is +134, -112 and +54 bps, all with |t| under 1 and with no grading by volume; the tested book's unusual move was +0.32 % per case, t 0.30.
- **F7:** The agitated rebound's next-day excess (147 bps on its strongest fifth, about 150 to 170 bps on the two largest fifths of falls) is about 4 to 5 times the 0.34 % cost of a trade. The regime map's agitated long rebound ideas are confined to falling agitated (5 ideas) and choppy agitated (4 ideas). The rising agitated trend, which holds 113 of the 150 rebound days (F3), has only continuation ideas.

## Ideas
- `114-02.b1.b1.b1.g1_agitated-sharp-fall-next-day-rebound` (from F1, F2, F3, F4, F5, F7): In an agitated market, the larger a coin's one-day fall measured against its own daily swing over the past 60 days, the more the coin rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
