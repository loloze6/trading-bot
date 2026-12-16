---
line: 7.e profitable but not proven
backtest: 126-02.e3.e1.e2_up-day-volume-graded-continuation_1d
idea tested: 126-02.e3.e1.e2_up-day-volume-graded-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3966 USD
---
## Findings
- **F1:** On the 1,243 coin-days of the regime, the book earns 43.7 bps a day (t 3.48). Of that, 17.2 bps comes from the market's own rise (the position times the coin's mean daily return) and 27.3 bps is timing, so the drift does not explain most of the gain.
- **F2:** The idea's effect is concentrated on the next day. On 555 in-regime up days, the next-day return in excess of drift rises 1.57 % per unit of log volume ratio (t 4.68), while on 438 in-regime down days the slope is -0.20 % (t -0.58).
- **F3:** Read by quartile on the 1-day grid, top-volume up days (median ratio 2.02) gain +1.81 % above drift the next day (t 3.10, 139 cases). Bottom-volume up days (median ratio 0.45) lose -1.03 % (t -4.03, 139 cases).
- **F4:** The volume effect is not the day's move in disguise: regressing the next-day excess on both, the log volume ratio keeps a beta of 1.25 % (t 3.35), while the up day's own return has t 1.88.
- **F5:** The plan's 5-day horizon dilutes and skews the effect. The top-versus-bottom tercile Welch t falls from 4.72 at 1 day (185 top cases) to 2.08 at 2 days, 2.56 at 3 days and 2.33 at 5 days (34 top cases). At 5 days the top tercile's mean is +9.19 % but its median only +1.59 %, which matches the supporting check's t of 1.81.
- **F6:** The book's gain rests partly on a few trades: the top 10 of 260 trades make 1,339 of the 2,742 summed net trade percent (49 %), with a median trade of +2.37 % and 63 % winners. Window w16 earns 256.9 bps a day on only 11 days.
- **F7:** The next-day volume slope holds on most coins and years but not all:

## Ideas
- `126-02.e3.e1.e2.e1_volume-burst-next-day-lift` (from F2, F3, F4, F5): In a rising, calm market, the heavier an up day's volume against the coin's own 30-day average, the larger the coin's rise over the next day.
- `126-02.e3.e1.e2.e2_volume-burst-three-day-lift` (from F4, F5, F7): In a rising, calm market, the heavier an up day's volume against the coin's own 30-day average, the larger the coin's rise over the next 3 days, more than the size of the up day itself.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
