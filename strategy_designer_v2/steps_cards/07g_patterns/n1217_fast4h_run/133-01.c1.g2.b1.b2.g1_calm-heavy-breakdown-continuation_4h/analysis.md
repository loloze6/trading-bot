---
line: 7.g patterns
backtest: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h
idea tested: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4485 USD
---
## Findings
- **F1:** Across all bars and regimes, a 4h close below the prior 24-hour low in the heaviest fifth of volume (bar volume over the mean of the prior 30 bars) is followed over the next 12 hours by a fall of 1.006 % beyond the coin's normal drift (t 3.56, 326 cases on 175 days; total move 0.87 %). The lighter four fifths show no continuation: their means run from -0.045 % to -0.427 %, all with |t| < 1.7.
- **F2:** The mirror holds. A 4h close above the prior 24-hour high in the heaviest fifth of volume is followed by a further rise of 1.248 % beyond drift over 12 hours (t 3.83, 385 cases on 273 days; total 1.39 %). The lightest fifth fades instead (-0.559 %, t -2.86).
- **F3:** The continuation after a close beyond the 24-hour extreme is graded. Volume against the signed excess move gives a Spearman rho of 0.122 (p < 0.0001, n 3551). Among the two heaviest volume fifths, depth beyond the extreme in units of the recent bar swing gives terciles of +0.225 % (t 1.11), +0.648 % (t 2.27) and +1.091 % (t 4.30).
- **F4:** The heavy-volume continuation is positive in every year of the explore half: 2016 +0.56 %, 2017 +2.51 %, 2018 +1.44 %, 2019 +0.99 %, 2020 +1.26 %, 2021 +0.76 %, with t 2.5 to 3.2 in four of them. It is positive on 7 of 8 coins (BTC +1.03 % t 4.56, LTC +1.95 % t 4.43, BCH +2.19 % t 3.19); ATOM is the exception (-1.52 %, t -2.67, 35 cases).
- **F5:** The effect is a 12-hour effect. Over 24 hours, the heaviest fifth gives +0.25 % (t 0.35) on the down side and +0.74 % (t 1.01) on the up side, and the volume grading disappears (rho 0.032, p 0.20).
- **F6:** The tested idea's calm-only form drowned the effect. Closes below the 24-hour low, over all volumes, show -0.10 % (t -0.40) in falling calm, -0.20 % (t -0.59) in choppy calm and -0.70 % (t -1.81) in rising calm. Without the volume filter there is no continuation; with it, rising calm gives +1.42 % (t 2.84, 42 cases) and falling calm +0.71 % (t 1.41, 76 cases).
- **F7:** The brief's own situation, a pierce of the 24-hour extreme followed by a close back inside, shows no lean either way over 12 hours: low sweeps -0.002 % (t -0.02, 1585 cases), high sweeps -0.022 % (t -0.17, 1898 cases). Its volume quartiles show no grading either: low sweeps +0.09 %, -0.12 %, -0.00 % and +0.01 %, all |t| < 0.6.
- **F8:** The heavy-volume continuation's move per case, 0.87 % to 1.39 % total, is about 3 to 4.5 times the 0.31 % a trade cost this backtest. The tested book's move was 0.06 % total per case, 0.2 times the cost.

## Ideas
- `133-01.c1.g2.b1.b2.g1.g1_heavy-range-break-continuation` (from F1, F2, F3, F4, F5, F8): When a 4-hour bar closes beyond the highest high or lowest low of the coin's previous 24 hours, the price keeps moving in the direction of the break over the next 12 hours. The move is larger the heavier the bar's volume against the coin's bars of the previous five days and the further the close sits beyond that extreme, measured against the coin's usual 4-hour swing.
- `133-01.c1.g2.b1.b2.g1.g2_heavy-breakdown-short-continuation` (from F1, F3, F4, F6, F8): When a 4-hour bar closes below the lowest low of the coin's previous 24 hours, the price keeps falling over the next 12 hours. The fall is larger the heavier the bar's volume against the coin's bars of the previous five days and the further the close sits below that low, measured against the coin's usual 4-hour swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
