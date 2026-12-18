---
line: 7.c no effect
backtest: 133-03_sustained-long-carry-precedes-decline_1d
idea tested: 133-03_sustained-long-carry-precedes-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4089 USD
---
## Findings
- **F1:** The market did the opposite of the idea, though only weakly. The 5-day excess return rose with the funding ratio (the 7-day funding against its usual level) instead of falling: slope +0.015, t 1.08, 808 non-overlapping cases on 119 days. It was positive at every horizon tested: 1 day t 0.68, 3 days t 1.31, 10 days t 0.64, 20 days t 0.95.
- **F2:** By quintile of the ratio at 5 days, the two lowest quintiles had excess returns of -2.2 % and -2.5 % (day-clustered t -1.25 and -1.26, about 55 days each). The three highest had +1.5 %, +2.0 % and +1.1 % (t 0.56, 0.63, 0.49). That is a spread of about 4 points in the persistence direction, against a trade cost of 0.32 %, but it cannot be told from zero.
- **F3:** The 10-day quintiles split the same way: -3.2 % and -3.4 % in the two lowest (t -1.58, -1.62) against +7.0 % in the fourth (t 1.43). Crowded long carry was followed by relative strength, not by the expected unwind.
- **F4:** Keeping only bars where funding was positive, the persistence slope grew to +0.030 (t 1.61, 750 cases, 117 days).
- **F5:** The persistence slope was strongest in calm markets (+0.035, t 1.91, 169 cases, 50 days) and next in agitated markets (+0.041, t 1.53, 355 cases). Where agitation was unknown it was flat (-0.008, t -0.54). By trend it was positive in all three states but weak (t 0.69 to 0.93).
- **F6:** The effect is not stable over time.
- **F7:** When the 7-day funding was zero or negative, the next 5 days beat the coin's drift by +3.1 % (t 2.12, 58 cases), against -0.2 % after positive funding (t -0.27, 750 cases). This fits the brief's mirror: crowded shorts unwind. The evidence is thin, however: 3 to 15 cases per window, and the effect sits in ADA (+7.8 %, t 3.24, 8 cases) and FIL (+11.3 %, t 2.60, 4 cases).
- **F8:** The persistence is not plain price momentum.
- **F9:** The tested idea's own size per case was an unusual move of -0.10 % (t -0.21, 881 days), against a trade cost of 0.32 %. The book's Sharpe was 0.06, 0.70 below holding, with a Calmar of -0.009.

## Ideas
- `133-03.c1_calm-long-carry-persists` (from F1, F2, F4, F5, F8): In a calm market, the more funding a coin's perpetual longs have paid over the last 7 days compared with the coin's usual 7-day total over the past 90 days, the more the coin's price rises over the next 5 days.
- `133-03.c2_long-carry-persists-ten-days` (from F1, F2, F3, F8): The more funding a coin's perpetual longs have paid over the last 7 days compared with the coin's usual 7-day total over the past 90 days, the more the coin's price rises over the next 10 days.
- `133-03.c3_paid-shorts-cover-upward` (from F7): The more negative a coin's perpetual funding has been in total over the last 7 days, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
