---
line: 7.g patterns
backtest: 050-01.b1.b1_large-calm-downtrend-falls-continue_1d
idea tested: 050-01.b1.b1_large-calm-downtrend-falls-continue
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3774 USD
---
## Findings
- **F1:** In falling calm markets on the 5-day grid (181 cases, 17 % of bars), the 3-day return in units of the 30-day daily swing (× √3) predicts the next 5 days more strongly than the tested 7-day measure: the most-fallen fifth (scaled 3-day return under −0.84) went on to fall 7.49 % more than the coin's normal drift (t 3.39 with cases of one day together, 29 cases). The other four fifths were between −0.55 % and +1.26 %. The rank correlation over all cases is −0.226, against −0.104 for the 7-day measure.
- **F2:** The tested 7-day measure works only in its own most-fallen fifth (scaled 7-day return under −1.02): an excess short return of +4.96 % (t 2.21, 29 cases). Every other fifth is between −0.47 % and +2.82 %, none with t above 1.3, so the carry sits in the recent and large part of the fall.
- **F3:** The scaled one-day return points the same way but is weaker: the excess short return falls steadily from +3.17 % (t 1.93) in the most-fallen fifth to −0.46 % in the most-risen fifth (rank correlation −0.165). The rise side does not carry upward: after the largest scaled rises, over 3, 7 or 1 days, the next 5 days are flat (−0.46 % to −0.55 %).
- **F4:** The book's own gain grows with the size of the 7-day fall. On falling calm days in a position, the mean daily gain is 1.33 % in the most-fallen quarter (scaled 7-day return under −1.76), 0.56 % in the next, then 0.21 % and 0.14 %. Each quarter has 45 to 46 coin-days.
- **F5:** The effect is not even over time or across coins. The excess short return per case was +3.56 % in 2018 (81 cases) and +2.38 % in 2019 (42), but −4.86 % in 2020 (33) and −2.73 % in 2021 (14). LTC (+2.08 %, 86 cases) and BTC (+1.45 %, 57) carry it, while XMR, XRP and ADA are negative on few cases.
- **F6:** The other angles showed no pattern that stands out among the 50 or so fifths examined. These were the close within the day's range, the day's width against the swing, the position in the 20-day range, the 20-day drawdown, the 10-day against 30-day swing ratio, the 14-day and 28-day scaled returns, and the weekday. Their rank correlations were all within ±0.11 and their extreme cells were not monotonic.

## Ideas
- `050-01.b1.b1.g1_calm-downtrend-sharp-fall-continuation` (from F1, F2, F3, F4): In a falling, calm market, a coin whose fall over the last 3 days is large against its 30-day daily-return swing keeps falling over the next 5 days. The further fall grows with how many units of its usual 3-day swing the fall spans.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
