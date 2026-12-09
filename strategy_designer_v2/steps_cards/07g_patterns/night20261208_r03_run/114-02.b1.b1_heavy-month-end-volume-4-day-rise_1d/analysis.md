---
line: 7.g patterns
backtest: 114-02.b1.b1_heavy-month-end-volume-4-day-rise_1d
idea tested: 114-02.b1.b1_heavy-month-end-volume-4-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3990 USD
---
## Findings
- **F1:** The turn of the month earns no more than other days. Next-day excess return on closes from the month's last day through day 3 was +22.2 bps (1,020 cases, 255 days, day-clustered t 0.67), against -3.2 bps on other days (7,198 cases, t -0.19). The tested idea's own size was +0.01 % per 4-day case (t 0.01, 93 days), which is 0.0 times the 0.34 % cost of a trade.
- **F2:** Volume around the month's turn is lighter than the usual volume for that weekday, not heavier. The mean log same-weekday volume ratio was lower on turn-of-month days in 5 of 6 years (for example 2019: -0.467 against -0.261; 2021: -0.522 against -0.391). The median ratio was 0.669 against 0.763 on other days. So the brief's volume half fails as well as its return half.
- **F3:** A down day on the heaviest volume for its weekday is followed by a rebound. In the top volume-ratio quintile, down days were followed by a next-day excess return of +131 bps (731 cases, 424 days, day-clustered t 2.79). Up days in the same quintile were followed by -40 bps (t -1.28).
- **F4:** The rebound after a heavy-volume down day holds over 2 days and fades by 4. On the non-overlapping 2-day grid the excess was +221 bps (366 cases, 210 days, t 2.93), about 6.5 times the 0.34 % trade cost. On the 4-day grid it was +180 bps but no longer sure (169 cases, t 1.16).
- **F5:** The rebound is graded by the fall's size times its volume. Down days sorted into quintiles of (fall in units of the 20-day swing) × (volume ratio) were followed by next-day excess returns of -44, -29, +11, +114 and +110 bps. The top quintile has t 2.41 over 314 days.
- **F6:** The heavy-volume down-day rebound is broad, not tied to one regime, coin or year. It is positive in 8 of 10 coins (XMR +204 bps t 4.00, ETH +114 bps t 2.06, BCH +120 bps t 1.86). It is positive in all 6 years and in 8 of 9 trend/agitation cells, with no cell standing out from the others.
- **F7:** The day-of-month pattern is too noisy to read. Single-day extremes such as day 9 (-225 bps, day-clustered t -3.53) and day 5 (+125 bps, t 2.39) appear among 31 days tested, alternate in sign, and are not read as findings.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-02.b1.b1.g1_heavy-volume-fall-rebound` (from F3, F4, F5, F6): When a coin closes down on a day whose volume is heavier than its usual volume for that weekday over the past 12 weeks, it rises over the next 2 days. The larger that day's fall relative to its 20-day swing, multiplied by how far the volume exceeds its weekday norm, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
