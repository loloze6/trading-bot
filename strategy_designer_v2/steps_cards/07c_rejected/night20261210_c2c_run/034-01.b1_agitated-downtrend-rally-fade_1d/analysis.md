---
line: 7.c no effect
backtest: 034-01.b1_agitated-downtrend-rally-fade_1d
idea tested: 034-01.b1_agitated-downtrend-rally-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3703 USD
---
## Findings
- **F1:** In falling agitated markets the coins rose rather than fell, whatever the day before. On the non-overlapping grids, the mean move against each coin's normal drift was +0.62 % over 1 day (t 2.59, 312 cases), +1.63 % over 3 days (t 2.63, 104 cases) and +2.79 % over 5 days (t 2.24, 63 cases). The total moves were +0.89 %, +2.36 % and +3.99 %. A short book here faced a tailwind against it of about 7 times the 0.31 % cost of a trade over 3 days.
- **F2:** Up days were followed by excess rises, not declines, at every size. Over 3 days the excess was +2.67 % for rises of 0.3 to 1 usual daily move (t 2.08, 28 cases), +2.13 % for 1 to 2 (t 1.16, 10 cases) and +0.73 % for more than 2 (3 cases). The step-5 size agrees: the unusual move in the short's direction was -0.71 % per case (t -1.47, 327 days).
- **F3:** The decline does not grow with the size of the up day, at any horizon. The slope of the excess move on the day's rise in units of the 30-day swing, on up days only, was +0.0028 over 1 day (t 0.59, 181 cases), -0.0092 over 3 days (t -0.78, 60), -0.0038 over 5 days (t -0.12, 32) and -0.076 over 10 days (t -0.89, 17). The supporting slope of the test was also below 0 (-7.2e-05).
- **F4:** The excess rise after up days held everywhere the regime occurred. Over 3 days it was positive on every coin with cases (ATOM +3.0 %, BTC +1.9 %, XMR +3.4 %, ZEC +2.6 %) and in every year (2018 +6.2 %, 2019 +1.1 %, 2020 +5.2 %, 2021 +1.7 %). The idea's failure is therefore not one coin or one period.
- **F5:** Other measures of how stretched the rally was did not turn the move into a decline over 3 days. The slopes of the excess on the 3-day rise in swing units, the distance above the 20-day mean and relative volume had t of -0.29, +0.01 and -0.99 (104 cases). Every quartile of the 3-day rise and of the distance above the 20-day mean had a positive mean excess, from +0.8 % to +2.7 %.
- **F6:** The one sign on the short side is the upper wick, and only over the next day. Over 1 day, the larger the share of the day's range left above the close, the lower the next day's excess move: slope -0.024 per unit of wick share, t -2.10, 312 cases. Over 3 days that slope vanished (+0.005, t 0.16), and up days in the top third of wick share still rose +3.4 % in excess (t 3.04, 20 cases).

## Ideas
- `034-01.b1.c1_rejected-rally-next-day-fade` (from F6, F3, F1): In a falling, agitated market, a coin's up day that closes well below its high is followed by a decline over the next day, and the decline is larger the larger the share of that day's high-to-low range that lies above the close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
