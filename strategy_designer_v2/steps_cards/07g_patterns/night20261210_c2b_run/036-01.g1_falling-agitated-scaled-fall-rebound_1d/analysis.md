---
line: 7.g patterns
backtest: 036-01.g1_falling-agitated-scaled-fall-rebound_1d
idea tested: 036-01.g1_falling-agitated-scaled-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3823 USD
---
## Findings
- **F1:** In falling agitated bars, which are 6.2 % of the explore half's coin-bars, no measured feature predicted the coin's excess return at 3, 5 or 10 days with a t of 2 or more: the 1-day fall scaled by the 30-day swing had a slope t of -0.49 at 3 days (111 grid cases), +0.86 at 5 days (69) and -1.13 at 10 days (35); the closest to 2 was the scaled 30-day return at 10 days (t -1.94, 31 cases).
- **F2:** The 3-day excess return did not grow with the size of the scaled 1-day fall: by quintile, from largest fall to largest rise, it was +2.23 %, -1.25 %, +2.33 %, +2.32 % and +0.88 % (111 cases).
- **F3:** Close location, range against swing, distance from the 20-day high and low, volume against its 30-day mean, and the short-to-long swing ratio all gave slopes with |t| under 1.3 at every horizon, and none of their quintile patterns at 3 or 10 days was monotonic (for example, volume at 10 days ran -1.78 %, -3.30 %, +18.18 %, +12.54 %, +2.27 %, 35 cases).
- **F4:** On falling agitated coin-days the book earned 0.96 % a day when its position was above 0.5 of the book (61 coin-days) and 0.15 % a day at 0.5 or below (222 coin-days), so most of its gain came on its largest positions.
- **F5:** By weekday, the next day's excess return in falling agitated bars was +1.17 % after Friday's bar (t 3.45, 55 cases) and -1.50 % after Saturday's bar (t -2.68, 58 cases). This is a calendar effect with no grading, found among about 40 angles and on about 55 cases per day, so it is not a finding to build on.

## Ideas
- No ideas: Across the scaled fall, the multi-day returns, the close location, the range, the distance to the 20-day high and low, the volume, the swing ratio, the weekday and the size of the position, nothing in the falling agitated long box was both graded and clearly beyond chance (F1–F3). The weekday swing (F5) is ungraded and does not survive the number of angles looked at, so no idea is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
