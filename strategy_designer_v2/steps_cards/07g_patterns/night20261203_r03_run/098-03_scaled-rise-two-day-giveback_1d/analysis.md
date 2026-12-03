---
line: 7.g patterns
backtest: 098-03_scaled-rise-two-day-giveback_1d
idea tested: 098-03_scaled-rise-two-day-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4051 USD
---
## Findings
- **F1:** In rising calm bars, where the day closes within its range predicts the next two days. The slope of the 2-day excess return (over the coin's normal drift) on the close's position in the day's range is -0.038, with t -2.85 (days taken together) on 458 non-overlapping cases over 268 days. Of the 22 feature-horizon slopes looked at in round 1, it is the only one past |t| 2.
- **F2:** The gradient is monotone across quintiles of the close's position in the range. The 2-day excess return runs +1.32 %, +1.19 %, +0.41 %, -0.76 % and -1.09 % from the lowest close to the highest. The top quintile has t -2.00 on 92 cases. Its total 2-day move is -0.63 %, about 2 times the 0.30 % cost of a trade; the excess move is 3.6 times that cost.
- **F3:** The effect is not one-sided by the day's sign. The slope is -0.057 (t -2.69, 251 cases) on up days and -0.048 (t -2.11, 200 cases) on down days. On the short side alone (closes in the upper half of the range) the slope is -0.037, with t -1.86 on 289 cases.
- **F4:** The effect is consistent across samples. The correlation between the close's position and the 2-day excess return is negative in all 6 windows with at least 10 cases, from -0.10 to -0.27. The slope is negative on all 5 coins, from BTC (t -2.02, 182 cases) to ZEC (t -3.85, 28 cases).
- **F5:** The effect lives in the rising calm regime only. The same slope is +0.021 (t +1.40, 628 cases) in rising agitated and -0.019 (t -0.91) in choppy calm. In falling calm it is about 0 (t -0.01, 382 cases).
- **F6:** The effect lasts two to three days, then fades. Its t is -0.76 at 1 day (924 cases), -2.85 at 2 days and -2.24 at 3 days (304 cases). At 5 days it is +0.47 (181 cases).
- **F7:** The day's range sharpens the effect. A high close on a day that is wide against the coin's usual 30-day daily move predicts a lower 2-day return: the product of (close position − one half) and range over usual move has t -2.53 on 396 cases.
- **F8:** The tested idea's own feature, the day's return over its 30-day mean absolute move, is weaker and mostly carried by the falling end. Its 2-day slope has t -1.86. By quintile the excess return is +1.62 % in the lowest, -0.29 % in the highest and -0.95 % in the fourth, so it is not monotone. A rise's size, as against where the day closed, does not carry the give-back.

## Ideas
- `098-03.g1_calm-uptrend-high-close-giveback` (from F1, F2, F3, F4, F5, F6, F8): In a rising, calm market, the nearer a day's close sits to its high within the day's range, the lower the coin's return over the next two days.
- `098-03.g2_wide-day-high-close-fade` (from F1, F5, F6, F7): In a rising, calm market, a day that closes near its high gives back more over the next two days the wider that day's range is against the coin's usual daily move over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
