---
line: 7.g patterns
backtest: 133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce_1d
idea tested: 133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4092 USD
---
## Findings
- **F1:** The book is carried by a few days. Its mean daily return is 2.1 bps against 41.7 bps for holding the coins, over 2172 days. Its 20 best days hold 164 % of its total gain, and its 20 worst days hold -151 %.
- **F2:** After any day, the coin's excess 3-day return does not follow the market's one-day move in an ordered way. It is +1.66 % (t 0.72, 20 days) after the 3 % deepest market falls, +0.80 % (t 0.44) after the 3-10 % band and +2.83 % (t 0.91, 20 days) after the 3 % strongest market rises. No bucket reaches |t| 1.6, so the crash bounce is no larger than the bounce after a market rally.
- **F3:** On days the market fell 3 % or more, the coin's 3-day return against the market falls steadily from the deepest laggard quartile to the leader quartile: +0.37 % (t 0.56), +0.02 %, +0.04 %, then -1.27 % (t -1.96, 101 days). The step is real only in the leader quartile, and it is under 2.
- **F4:** On days the market rose 3 % or more, the leader quartile beat the market by +1.91 % over 3 days (t 1.30, 90 days), against -0.83 % for the laggard quartile (t -0.83). On all days of a 5 % market rise, the leaders beat the market by +3.24 % (t 1.62, 55 days). Neither reaches t 2.
- **F5:** The coin's lead against the market over 1, 3 and 7 days says nothing graded about its next 3 days against the market. For the 7-day lead, the quintiles read -0.67 % (t -1.44), -0.17 %, +0.39 %, -0.26 % and +0.95 % (t 1.49). The 3-day lead's quintiles alternate in sign, with t from -2.62 to +1.64.
- **F6:** The coin's excess 3-day return by its 30-day swing against its 180-day median is not ordered. By quartile it reads +4.98 % (t 2.42, 58 days), -1.65 % (t -1.65), +0.19 % and +2.07 % (t 1.32). The one t above 2 sits next to a negative neighbour, among about 60 groupings.
- **F7:** Regime, weekday, own one-day move and volume surge give no group above |t| 2.3. The best are crash days in falling regime-unknown bars at +4.24 % (t 2.32, 19 days) and rising regime-unknown crash days at -3.39 % (t -1.88). Both are small and in no settled regime.

## Ideas
- No ideas: Across about 60 groupings (the market's move, the coin's lead over 1, 3 and 7 days, up and down market days, swing level, volume, regime, weekday, own move), no pattern is both graded and clearly beyond chance. The strongest readings (F3, F4, F6) have t under 2 or are not ordered, so none supports a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
