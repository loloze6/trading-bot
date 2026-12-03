---
line: 7.c no effect
backtest: 058-02.g1.g1_calm-chop-range-position-fall_1d
idea tested: 058-02.g1.g1_calm-chop-range-position-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3737 USD
---
## Findings
- **F1:** In the explore half's choppy calm bars, a close in the lower half of its 20-day range was followed by a fall, not by the brief's drift back up. Over 5 days the coin did 4.47 % worse than its normal drift (t -2.54, 35 cases). Over 10 days it did 8.67 % worse (t -3.51, 19 cases). The verdict-like weighted short gain was +4.61 % (t 2.36) at 5 days and +8.56 % (t 2.46) at 10 days. The full verdict over all windows and all 12 coins had t 0.46, so the windows and coins I was not shown (the check half, mostly TRX, INJ, FIL, DOGE, GRT, ALGO, DOT, ATOM) carry the null result.
- **F2:** Inside the lower half the effect is not graded. The Spearman correlation between the place in the range and the move beyond drift is -0.08 at 5 days (35 cases) and -0.04 at 10 days (19 cases). The bottom fifth (-4.37 %, 14 cases) fell no more than the lower-middle fifth (-5.14 %, 15 cases). The book's depth weighting therefore adds nothing.
- **F3:** Across the whole range, choppy calm acts as continuation, not reversion. At 5 days the top fifth beat drift by +2.07 % (t 1.93, 17 cases) and the bottom two fifths lagged it by 4.4 to 5.1 %; the overall Spearman correlation is +0.21 (82 cases). In all regimes together the lower-middle fifth lagged by 2.00 % (t -2.98, 167 cases) and the top fifth beat drift by 1.96 % (t 2.37, 171 cases). This contradicts the brief's "drift back toward the middle".
- **F4:** The low closes in choppy calm are mostly coins that have just fallen: 27 of the 35 lower-half cases fall in the bottom tercile of the 20-day return. The fall that follows is concentrated there: the "fell" tercile lagged drift by 4.85 % over 5 days (t -2.36, 27 cases). The "flat" tercile lagged by 1.29 % (t -0.75) and the "rose" tercile by 0.06 %.
- **F5:** The longer horizon carries more of the move. In the bottom fifth of the range, the lag behind drift grew from -1.14 % at 1 day to -4.37 % at 5 days and -7.30 % at 10 days. In the lower-middle fifth it grew from -0.69 % to -5.14 % and -10.66 % (t -3.28). XMR's lower half over 10 days lagged by 12.8 % (t -2.78, 5 cases). This matters because the plan's 5-day total move per case (+0.24 %) is below one trade's cost (0.34 %).
- **F6:** The brief's contrast between calm and agitated chop does not hold in the explore half. In choppy agitated bars, the bottom fifth beat drift over 5 days by +1.78 % (9 cases) and the top fifth lagged it by 3.37 % (t -1.90, 14 cases). That is the reverse of the calm pattern and closer to the brief's reversion, but the cases are few.

## Ideas
- `058-02.g1.g1.c1_range-low-fall-ten-days` (from F1, F3, F5): In a choppy, calm market, the lower a coin's close sits in its 20-day high-low range, from the top to the bottom, the larger its fall over the next 10 days.
- `058-02.g1.g1.c2_low-close-after-slide` (from F2, F4): In a choppy, calm market, a coin whose close sits low in its 20-day high-low range after falling over the past 20 days keeps falling over the next 5 days, more the larger its 20-day fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
