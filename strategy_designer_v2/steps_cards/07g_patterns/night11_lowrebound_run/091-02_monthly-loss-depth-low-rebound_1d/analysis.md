---
line: 7.g patterns
backtest: 091-02_monthly-loss-depth-low-rebound_1d
idea tested: 091-02_monthly-loss-depth-low-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5781 USD
---
## Findings
- **F1:** Near the 30-day closing low (within 5 %), a shallow month is followed by a fall, not a rise. When the 30-day return was between -6.7 % and +7.8 %, the mean 5-day excess return is -4.79 % (t -3.77, 40 non-overlapping cases). The same holds in both halves of the explored windows: with the 30-day return above -7 %, it is -3.98 % (t -3.02, 36 cases) in w5-w15 and -9.31 % (t -3.55, 6 cases) in w16-w18. The deepest 30-day falls near the low show +3.82 % (t 0.73, 40 cases), which cannot be told from 0.
- **F2:** Near the 30-day closing low, low volume is followed by a fall and higher volume is not. By quartile of the day's volume against its 30-day mean, the mean 5-day excess return goes from -3.90 % (t -2.36) and -5.50 % (t -3.38) in the two lowest to +2.42 % (t 0.62) and +1.66 % (t 0.68) in the two highest (about 50 cases each). With volume below 0.76 of its mean, the fall holds in both halves: -4.52 % (t -3.28, 73 cases) in w5-w15 and -5.21 % (t -2.41, 27 cases) in w16-w18.
- **F3:** The volume reading is graded and points the same way on every coin. Near the low, the slope of the 5-day excess return on the log of relative volume is +2.79 (t 1.67, 199 cases on 98 days), positive in both halves (+1.91 and +5.68). On all grid bars, its t is positive on all 11 coins (from 0.03 to 2.11). By itself this slope cannot be told from 0.
- **F4:** The brief's gradient is not in the bars. A new 30-day closing low is followed by +0.01 % (73 cases), against -2.23 % (42 cases) when the close is 0 to 2 % above the low and -2.09 % (t -1.85, 84 cases) when it is 2 to 5 % above. Within 10 % of the low, the slope of the excess return on the distance has a t of -0.13 (344 cases).
- **F5:** On all grid bars, the falls in the middle of the 30-day return distribution keep falling: -2.42 % (t -2.80) for 30-day returns of -27 % to -14 %, and -1.73 % (t -2.09) for -14 % to -1 % (about 184 cases each). The deepest sextile shows -0.58 % (t -0.41).
- **F6:** The book's profit sits in its short trades and its losses in the long ones. Trades held up to 5 days average +6.38 % net (439 trades), while trades held 10 to 20 days average -8.23 % (109) and those over 20 days -13.72 % (26): positions that stay in the situation are coins that keep falling. Per case, the total move (+0.28 %) is 0.8 times a trade's cost (0.37 %), so the tested idea's book cannot pay.
- **F7:** I looked at many angles: the day's return, the day's range, where it closes in its range, the agitation level, the 60-day trend, the weekday, the year and the window. None stands out beyond chance. The largest daily falls (beyond -6.3 %) show +2.61 % (t 2.18, 177 cases), but the graded slope has a t of 1.43, and that rebound is already held in the profile map. The weekday pattern reverses between the halves: Fridays -1.10 % in w5-w15 and +7.41 % in w16-w18.

## Ideas
- `091-02.g1_heavy-volume-monthly-low-rebound` (from F2, F3, F4): When a coin closes at or near its lowest close of the past 30 days, the higher that day's volume against its average volume of the past 30 days, the larger its rise over the next 5 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `091-02.g2_flat-month-low-breakdown` (from F1, F2, F5): When a coin closes at or near its lowest close of the past 30 days, the closer its 30-day return is to zero, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
