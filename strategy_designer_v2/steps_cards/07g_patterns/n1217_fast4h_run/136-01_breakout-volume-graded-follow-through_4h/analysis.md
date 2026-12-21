---
line: 7.g patterns
backtest: 136-01_breakout-volume-graded-follow-through_4h
idea tested: 136-01_breakout-volume-graded-follow-through
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6432 USD
---
## Findings
- **F1:** The volume grading of upward breakouts lives in trending markets and is absent in choppy ones. Over 3 bars, the slope of the excess return on log volume against usual is t 6.27 in rising (1,895 thinned cases) and t 3.78 in falling (1,337), against t 1.23 in choppy (1,260). Over 6 bars it is t 6.35, t 2.83 and t 0.45.
- **F2:** In a rising market the volume step shows clearly.
- **F3:** In choppy markets breakouts show no volume step: the thirds give −0.06 %, −0.44 % and −0.08 % over 3 bars (t −0.25, −1.94, −0.26; 420 cases each).
- **F4:** Depth of the close above the day's high (in units of the coin's usual bar range) and heavy volume together concentrate the move.
- **F5:** That top quintile is earned in trending markets only: rising +1.62 % (t 3.12, 339 cases) and falling +1.10 % (t 3.43, 315 cases), against choppy +0.05 % (t 0.12, 250 cases).
- **F6:** In a falling market, breakouts above the day's high are graded by volume too: slope t 3.78 over 3 bars, and the heavy third adds +0.63 % (t 2.28; 506 cases on 270 days). This is a long bet in a regime where the map holds only one long strategy in falling calm.
- **F7:** The book loses on choppy days and earns on trending ones.
- **F8:** Downward breaks (a close under the day's low) show no volume grading. Their volume thirds give +0.15 %, +0.02 % and +0.10 % over 6 bars (all t under 0.7), and no regime's slope reaches |t| 1.6.
- **F9:** The tested idea's total move per case, +0.27 %, is 0.9 times the 0.31 % cost of a trade. The heavy rising breakouts (+0.99 %, F2) and the heavy-and-deep breakouts (+0.98 % over 12 hours, +1.52 % over 24, F4) move about 3 to 5 times that cost.

## Ideas
- `136-01.g1_rising-market-heavy-breakout-continuation` (from F1, F2, F3, F9): In a rising market, after a 4-hour bar closes above the highest high of the prior 24 hours, the price over the next 12 hours rises more the heavier that bar's volume is against the coin's average 4-hour volume of the past 5 days.
- `136-01.g2_deep-heavy-breakout-continues` (from F4, F5, F9): After a 4-hour bar closes above the highest high of the prior 24 hours, the price over the next 24 hours rises more the further the close sits above that high (against the coin's usual 4-hour range) and the heavier the bar's volume against its 5-day average, the two together.
- `136-01.g3_downtrend-heavy-breakout-rally` (from F1, F5, F6): In a falling market, after a 4-hour bar closes above the highest high of the prior 24 hours, the price over the next 12 hours rises more the heavier that bar's volume is against the coin's average 4-hour volume of the past 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
