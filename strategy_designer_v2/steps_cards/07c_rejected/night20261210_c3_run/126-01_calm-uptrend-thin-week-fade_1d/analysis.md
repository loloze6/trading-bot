---
line: 7.c no effect
backtest: 126-01_calm-uptrend-thin-week-fade_1d
idea tested: 126-01_calm-uptrend-thin-week-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4175 USD
---
## Findings
- **F1:** The 7-day thin-volume signal the plan tested has no edge in rising calm markets. Ranked by the 7-day/30-day volume ratio, the thinnest quartile's 2-day excess return is -0.21 % (t -0.43, 93 days) and the Spearman correlation of the ratio with the 2-day excess return is +0.015. This matches step 5's position-weighted measure of -0.0019 (t -0.67, 528 case days).
- **F2:** A shorter thin stretch does carry the theme's fall. When the last 3 days' volume is in its thinnest quartile against the 30 days before (ratio about 0.52), the next 3 days return -1.68 % against the coin's normal drift (t -2.00, day-clustered, 62 days, 89 cases) and the next 2 days -0.94 % (t -1.44, 94 days).
- **F3:** The effect is graded across the whole range, at every horizon from 1 to 3 days. The Spearman correlation of the log 3-day volume ratio with the excess return is +0.068 at 1 day, +0.089 at 2 days and +0.078 at 3 days. The heaviest quartile rises +1.07 % over 2 days and +1.44 % over 3 days, against -0.94 % and -1.68 % for the thinnest.
- **F4:** The same gradient is sharpest on the last day's volume alone. The thinnest quartile of 1-day volume against its 30-day mean (ratio about 0.44) is followed by -1.22 % over 2 days (t -2.22, 99 days) and -1.43 % over 3 days (t -1.97, 69 days); the heaviest quartile is followed by +1.21 % and +1.88 %; the Spearman correlation is about +0.094 at every horizon.
- **F5:** The 7-day measure hides the 3-day effect. Among bars whose 7-day volume is not thin, those whose last 3 days are in the thinnest 3-day quartile fall -2.76 % over 2 days (17 cases). Among bars whose 7-day volume is thin, the thinnest 3-day quartile falls only -0.68 % (t -1.06, 120 cases). Within the 7-day-thin cases, the third of bars with the thinnest last 3 days falls -1.18 % (t -2.14, 88 cases), while the other two thirds rise +0.32 % and +0.12 %.
- **F6:** The 3-day thin fall is spread across most coins and years, not carried by one. Over 2 days it is negative on 6 of 8 coins (ADA -3.80 %, XRP -2.00 %, TRX -2.40 %, ETH -0.78 %, BCH -0.52 %, BTC -0.10 %; only XMR is positive, +0.54 %) and in 4 of the 5 years seen (2021 -2.16 %, 2019 -0.60 %, 2016 -0.32 %, 2017 -4.47 %; 2020 +0.03 %).
- **F7:** The move is small against the cost of a trade. Step 5's unweighted size is an unusual move of +0.62 % per case over 2 days (t 2.11, 399 days) and a total move of only +0.29 %, about 1.0 times a 0.29 % round trip. A 3-day horizon on the 3-day stretch roughly doubles the move per case (F2), which a short book needs to pay.

## Ideas
- `126-01.c1_calm-uptrend-thin-three-day-fade` (from F2, F3, F5, F6, F7): In a rising, calm market, when a coin's total volume over the last 3 days is light against its average daily volume of the 30 days before, the price falls over the next 3 days, and the fall is larger the lighter that 3-day volume is.
- `126-01.c2_calm-uptrend-thinnest-days-fade` (from F3, F4, F5, F7): In a rising, calm market, when a coin's volume over the last 2 days is light against its average daily volume of the 30 days before, the price falls over the next 3 days, and the fall is larger the lighter those 2 days' volume is.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
