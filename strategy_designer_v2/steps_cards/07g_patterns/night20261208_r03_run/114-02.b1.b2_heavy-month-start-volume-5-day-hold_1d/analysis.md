---
line: 7.g patterns
backtest: 114-02.b1.b2_heavy-month-start-volume-5-day-hold_1d
idea tested: 114-02.b1.b2_heavy-month-start-volume-5-day-hold
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5076 USD
---
## Findings
- **F1:** The day after a down day whose volume is heavy against the same weekday of the past 12 weeks, the coin rises more than its normal drift, and the rise grows with the size of the fall times the volume excess. By quartile of that product the next-day excess is -29, -3, +58 and +198 bps (top quartile t 2.79, 244 cases on 142 days). This top-quartile rise is several times the 0.34 % (34 bps) cost of one trade.
- **F2:** Down days in the top volume quintile are followed by +131 bps next day (t 2.79, 731 cases, 424 days) and +219 bps over 2 days (t 2.90, 366 cases, 210 days). Up days in the same quintile are followed by -40 bps (t -1.28), so the rebound belongs to heavy falls only.
- **F3:** The heavy-volume down-day rebound points the same way in all six years: +55 bps in 2016, +477 bps (t 2.57) in 2017, +50 in 2018, +59 in 2019, +136 (t 1.94) in 2020 and +162 in 2021. It is positive in 8 of 10 coins, with XMR at +204 bps (t 4.00, 155 cases) and ETH at +114 bps (t 2.06, 189 cases).
- **F4:** By trend, the heavy-volume down-day rebound is +150 bps in rising markets (t 2.45, 229 days) and +192 bps in choppy ones (t 2.04, 118 days), but only +36 bps in falling ones (t 0.81, 139 days). A regime limit is not clearly shown.
- **F5:** On the brief's theme, the turn of the month is not reliably stronger than other days. Days 1 to 3 earn +63 bps against -9 bps on other days (t 1.68, 187 days), and the last day earns +70 bps (t 1.37, 68 days).
- **F6:** The brief's volume claim is contradicted: turn-of-month days trade lighter, not heavier, than the same weekday usually does. The mean log same-weekday volume ratio is -0.38 on day 1, -0.37 on day 2 and -0.39 on day 3, against -0.23 on mid-month days.
- **F7:** The tested idea's volume grading is not in the data. The day-1 5-day excess return has a slope on the log volume ratio with t 1.43 (204 cases), and heavy day-1 cases (+354 bps, t 1.30, 30 days) differ little from the others (+298 bps, t 1.46, 59 days).
- **F8:** The book's 81 trades earned a mean +4.59 % before fees with 80 % winners, but its tiny positions (daily standard deviation 0.13 %) and its 4 % of days in a position left a Sharpe of 0.25. That is 0.69 below holding's Sharpe.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-02.b1.b2.g1_heavy-volume-fall-rebounds` (from F1, F2, F3, F4): The larger a coin's one-day fall compared with its usual daily swing over the past 60 days, and the more that day's volume exceeds its usual volume for the same weekday over the past 12 weeks, the more the coin rises over the next day.
- `114-02.b1.b2.g2_heavy-fall-two-day-rebound` (from F2, F3): The larger a coin's one-day fall compared with its usual daily swing over the past 60 days, and the more that day's volume exceeds its usual volume for the same weekday over the past 12 weeks, the more the coin rises over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
