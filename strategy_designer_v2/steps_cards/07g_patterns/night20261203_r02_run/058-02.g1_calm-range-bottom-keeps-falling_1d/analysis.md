---
line: 7.g patterns
backtest: 058-02.g1_calm-range-bottom-keeps-falling_1d
idea tested: 058-02.g1_calm-range-bottom-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3704 USD
---
## Findings
- **F1:** In choppy calm markets the coins fell more than their usual drift over the next 5 days on the non-overlapping grid: mean excess return -2.46 % over 97 cases on 69 days (t -2.32, cases of one day taken together), and -4.87 % over 10 days (48 cases, 34 days, t -2.53). Outside the regime, the 951-case grid has its excess spread from -1.5 % to +2.2 % across range-position quartiles. Choppy calm here is a falling-leaning market, not a reverting one.
- **F2:** Within choppy calm, the 5-day excess return rises with the close's position across the whole 20-day high-low range. The quartiles run from lowest to highest position at -4.09 %, -4.86 %, -1.60 % and +1.79 % (82 cases). The slope on the centred position is 0.077 with day-clustered t 2.09; the Spearman correlation is 0.21 (p 0.053). The lower-half cases fell more than the upper-half cases in 4 of the 5 windows that hold both halves.
- **F3:** The tested idea used only the lower half of the range, through a standardised forecast, and found no grading there (step 5: slope t 0.31 on 239 cases). The fall after a low close shows only when the whole range is compared: lower-half quartiles at -4 % to -5 % against the upper quartile at +1.8 % (F2).
- **F4:** Within choppy calm, coins whose 20-day return was negative fell more over the next 5 days: mean excess -4.49 % over 36 cases, against -0.13 % over 46 cases after a positive 20-day return. The 20-day return quartiles run -4.30 %, -5.24 %, +1.97 % and -0.56 %; the Spearman correlation is 0.17 (p 0.13), so the grading is suggestive only.
- **F5:** The book's short positions earned on the regime's days. Their mean gain per coin-day is +0.19 %, while the coin's next-day return averaged -0.19 % over all choppy calm coin-days, with 47 % of those coin-days in a position. The book's profit is mostly the regime's own downward drift (F1), not the grading by range bottom.
- **F6:** Several angles showed no stand-out pattern within choppy calm (Spearman p 0.25 to 0.93): the close's place in its day's range, the day's width, volume, 20-day volatility, the width of the 20-day range, the 1-day return, the 5-day return and the weekday. These were read with F2 and F4 among many angles, so F2 (t 2.09) and F4 are modest against the number of looks.

## Ideas
- `058-02.g1.g1_calm-chop-range-position-fall` (from F2, F3, F1): In a choppy, calm market, the lower a coin's close sits in its 20-day high-low range, from the top to the bottom, the larger its fall over the next 5 days.
- `058-02.g1.g2_calm-chop-decline-continues` (from F4, F1, F5): In a choppy, calm market, the more a coin has fallen over the past 20 days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
