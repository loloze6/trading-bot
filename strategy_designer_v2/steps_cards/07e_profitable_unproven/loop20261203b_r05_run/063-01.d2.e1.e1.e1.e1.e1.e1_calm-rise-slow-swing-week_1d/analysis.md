---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week_1d
idea tested: 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4190 USD
---
## Findings
- **F1:** The book earns mostly the coin's own rise in rising calm. On the 956 in-regime coin-days its mean gain is 39.5 bps a day (t 2.81). Of that, 24.6 bps is the position times the coin's mean daily return over all windows, so only about 15 bps is timing. The coins themselves rose 37.4 bps a day on those days.
- **F2:** The gain sits in a few days and one year. The best 20 of 956 coin-days carry 3.33 of the 3.78 summed gain (88 %), and the best 10 carry 2.13. The year 2020 alone carries 2.84 of the 3.78 (496 coin-days, 57 bps a day), while 2021 lost 0.27 and 2017 lost 0.41.
- **F3:** The idea's own forecast barely sorts the next 10 days in rising calm. On the non-overlapping 10-day grid (94 cases), the forecast terciles' excess over drift is -9, +107 and +355 bps, with a slope t of 1.30. Cases with a positive forecast beat cases with a zero forecast by only t 0.88. This matches step 5's slope t of 0.45.
- **F4:** The raw 5-day return sorts the next 10 days clearly on the same grid (85 cases). Its terciles' excess over drift is -374, +199 and +731 bps, high minus low t 2.44, slope t 3.66. Cases after a falling week rose 2.56 % over 10 days against 6.58 % after a rising week. The effect is graded and is lost once the rise is re-standardised against its own past 65 values and clipped.
- **F5:** Within rising calm, the coin's recent quietness sorts the next 10 days the other way round (78 cases). By its 20-day daily swing, the terciles' excess over drift is +565 bps for the quietest, +478 for the middle and -372 for the most swinging (high minus low t -2.99, slope t -1.96).
- **F6:** The book's timing comes from the size of its position more than from its forecast. Its in-position days, split by position size into quartiles, rose -19.6, +30.2, +44.7 and +72.2 bps the next day. The vol-targeted size leans to quiet coins (inverse realised vol against the next-day return: correlation 0.052). The 143 flat in-regime coin-days rose 69.3 bps a day, against 31.8 bps on days in a position, so the forecast's flat periods missed rises.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation` (from F4, F3): In a rising, calm market, the larger a coin's rise over the last 5 days, the more the coin rises over the next 10 days beyond its normal drift. After a falling week it rises least, and after the strongest weeks it rises most.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `063-01.d2.e1.e1.e1.e1.e1.e1.e2_quiet-coin-calm-uptrend-gain` (from F5, F6, F1): In a rising, calm market, the quieter a coin's daily moves have been over the last 20 days, the more the coin rises over the next 10 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
