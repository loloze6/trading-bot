---
line: 7.b inconclusive
backtest: 076-01.b1_high-close-fade-all-coins_1d
idea tested: 076-01.b1_high-close-fade-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5436 USD
---
## Findings
- **F1:** In the explore half, the plan's own cases (choppy agitated bars with a short forecast) earn nothing: 328 cases on 244 days, mean short-direction excess +0.0003 %, t 0.00. The full test's +0.44 % (t 1.72, 427 days) therefore comes mostly from the check-half windows, so the effect is not steady across periods.
- **F2:** The fall after a high close appears only at the very top of the range. Choppy agitated closes in the top fifth (location above 0.6) give +0.74 % next-day short excess (147 cases, 116 days, t 1.40). Closes from 0 to 0.6 give −0.74 % (t −0.72) and −0.42 % (t −0.74). Within the top, the 0.8–0.9 bin gives +2.53 % (t 1.66) and the 0.9–1.0 bin only +0.42 % (t 0.52), so the move does not grow steadily with closeness to the high.
- **F3:** Sorted by forecast size, the plan's cases go from −0.79 % (small, t −0.82) to −0.16 % (mid, t −0.33) to +0.95 % (large, 110 cases, 88 days, t 1.50). The grading points the predicted way, but no part of it reaches t 2.
- **F4:** The effect is not specific to the brief's regime. For closes above 0.6, choppy agitated gives +0.74 % (t 1.40), choppy calm +0.70 % (t 1.36) and falling calm +0.59 % (t 1.73). That meets one of the brief's own failure conditions: the effect should be clearer in this regime than in the others.
- **F5:** No coin, year or window carries the effect clearly. High closes by coin range from −0.39 % (LTC, 106 cases, t −0.45) to +0.40 % (ZEC, 105 cases, t 0.59). By year they range from −1.57 % (2017, t −0.80) to +1.14 % (2019, t 1.37). No window has t above 1.62.
- **F6:** Other horizons do not show it either. For high closes, the 2-day grid gives +0.20 % (t 0.20, 60 days), the 3-day grid −0.92 % (t −0.80) and the 5-day grid +0.44 % (t 0.21).
- **F7:** Other conditions do not isolate it. Closes above 0.6 on the largest-rising days give +1.28 % (t 1.83, 41 days). Splits by range relative to the 20-day mean, volume and 5-day run all stay under t 1.8 with mixed signs.
- **F8:** The opposite end of the range is where the next-day reaction is clear: closes in the bottom fifth are followed by a rise, −1.52 % in the short direction (90 cases, 71 days, t −2.40). That is the long half of the brief's effect, outside this research's short box.
- **F9:** Per case, the total move (+0.29 %) is 0.9 times the 0.31 % cost of a trade, and the book lost money (Sharpe −0.81, yearly −31.3 %). Even confirmed at this size, the short side would not pay.

## Ideas
- No ideas: The test already used every coin and fold of daily data available, and no part of the short side shows the high-close fade clearly. It never reaches t 2 by close location, forecast size, coin, period, horizon or condition (F1–F7), and it is no stronger in choppy agitated markets than in calm ones (F4). Its move per case is also below the cost of a trade (F9).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
