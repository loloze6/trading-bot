---
line: 7.c no effect
backtest: 081-01_falling-calm-high-close-fade_1d
idea tested: 081-01_falling-calm-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6465 USD
---
## Findings
- **F1:** In falling calm markets the fade of a high close does not show: the main excess is -0.04 % per case (day-clustered t -0.33, 2895 cases on 1147 days), and the measured size is -0.09 % (t -0.65). On the next day, closes in the upper half earn a short only +0.03 % (0.5–0.75 of range, t 0.10, n 242) and +0.01 % (0.75–0.9, t 0.02, n 160), against a trade cost of 0.32 %.
- **F2:** The tested idea missed a missing condition, the coin's fall over the past week. Upper-half closes after the deepest 5-day decline quartile (mean 5-day return -8.0 %) are followed by a next-day fall of 1.09 % (short-direction, day-clustered t 2.38, n 114). The other three quartiles give -0.38 % (t -1.32), -0.52 % (t -1.49) and +0.12 % (t 0.34).
- **F3:** The fall after a deep 5-day decline needs the high close. Lower-half closes after the same deepest 5-day decline quartile (mean -13.0 %) are followed by only +0.02 % in the short direction (t 0.03, n 111).
- **F4:** The fade is graded by the product of the close's height above mid-range and the 5-day decline. Among upper-half closes after a 5-day fall, the top score tercile falls 1.63 % the next day (t 2.25, 46 days), against +0.24 % and -0.36 % for the lower terciles. The Spearman correlation of the score with the next-day short return is 0.16 (n 180).
- **F5:** The same grading is weaker over longer declines. Upper-half closes in the deepest 10-day decline quartile (mean -14.3 %) fall 0.82 % next day (t 1.54, n 110). In the deepest 20-day quartile (mean -23.0 %) they fall 0.88 % (t 1.46, n 99).
- **F6:** The deep-5-day high-close fade is concentrated in 2018 and is not uniform across windows. It holds on BTC (+1.74 % short, n 26), LTC (+1.41 %, n 36) and XMR (+1.73 %, n 8). By window: w8 (+2.30 %, n 23), w9 (+1.83 %, n 28) and w18 (+1.12 %, n 8), but not w12 (-0.33 %, n 11) or w13 (-0.67 %, n 3). By year: 2018 carries 51 of 74 cases at +2.04 %.
- **F7:** Without a sharp recent fall, the market did not fade high closes in falling calm markets; it drifted up. All falling calm days give a next-day short of -0.11 % (t -0.59, 928 days of cases). Upper-half closes after a flat or mildly rising week rise a further 0.38–0.52 % the next day (t -1.32 and -1.49 in the short direction).
- **F8:** Where it shows, the move clears the cost of a trade, unlike the tested idea. The 1.09 % next-day fall after a deep week (F2) is about 3.4 times the 0.32 % cost, and the top score tercile's 1.63 % (F4) is about 5 times it.

## Ideas
- `081-01.c1_calm-downtrend-week-drop-high-close-fade` (from F2, F3, F4, F7, F8): In a falling, calm market, a day that closes in the upper half of its own range after the coin has fallen over the past 5 days is followed by a fall over the next day. The fall is larger the nearer the close sits to the day's high and the deeper the coin's 5-day fall before it.
- `081-01.c2_calm-downtrend-two-week-drop-fade` (from F5, F2, F6): In a falling, calm market, a day that closes in the upper half of its own range is followed by a fall over the next day, and the fall is larger the deeper the coin's 10-day fall before it and the nearer the close sits to the day's high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
