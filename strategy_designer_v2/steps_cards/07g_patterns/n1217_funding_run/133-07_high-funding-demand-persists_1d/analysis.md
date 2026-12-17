---
line: 7.g patterns
backtest: 133-07_high-funding-demand-persists_1d
idea tested: 133-07_high-funding-demand-persists
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3840 USD
---
## Findings
- **F1:** The tested forecast carries no reliable grade on the explore half: its pooled 7-day slope, with the cases of one day taken together, is +0.13 % per forecast point (t 0.63, 544 grid cases on 68 days). Its quintiles do not rise in order (excess 7-day returns −2.2 %, −3.2 %, −0.4 %, +4.2 %, +1.7 %). By window the slope's t is −1.23, −0.10, +3.13 and −0.36 (w15 to w18), so its sign flips between windows.
- **F2:** The funding gap's apparent strength sits in one regime and one window only. In falling agitated the forecast slope is +1.50 % per point (t 3.09 unclustered, 41 cases), but those 41 cases all fall in w17 and on only 8 distinct days, where the day-clustered t is 1.93. It cannot be told from one episode.
- **F3:** The day's move z-scored by 30-day volatility shows a day-clustered t of 6.1 in falling agitated (slope +5.35 % per unit, 41 cases). Those are the same 8 days of w17, so this is the same single episode as F2, not independent evidence. Pooled over all regimes the slope is +1.50 % (t 0.82, 56 days), and by coin the sign splits 5 positive against 4 negative.
- **F4:** Low volatility looks like it is followed by better 7-day moves: the lowest 30-day volatility quintile shows +4.5 % excess (t 2.56, 96 cases, unclustered). The day-clustered pooled slope on volatility is only −70.6 % per unit (t −1.43, 56 days), and only w15 reaches |t| > 2 (t −2.07, 14 days).
- **F5:** The bottom quintile of the prior day's return is followed by −5.3 % excess over 7 days (t −3.16, 106 cases, unclustered). The day-clustered slope on the prior day's return is +31 % per unit (t 1.06, 64 days), and the bottom z-scored quintile by window does not keep a sign (+0.3 %, +4.1 %, −1.6 %, +0.3 % in w15 to w18).
- **F6:** Across about 25 angles, none stays near |t| 2 once the cases of one day are taken together, outside the single w17 episode. The angles were the forecast, the raw funding level, the funding z-score, the 7-day and 1-day past returns, the close position in the day's range, volatility, the regimes, weekdays, windows and coins. With so many angles looked at, a stray t of about 2 is what chance alone would produce.

## Ideas
- No ideas: No pattern stands out from chance once the cases of one day are taken together and the many angles looked at are counted. The only strong readings (F2, F3) come from 8 days of one window in falling agitated. The other leads (F4, F5) lose their strength when clustered by day and do not hold window by window.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
