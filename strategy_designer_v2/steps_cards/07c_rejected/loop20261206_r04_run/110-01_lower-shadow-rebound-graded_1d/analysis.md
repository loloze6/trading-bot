---
line: 7.c no effect
backtest: 110-01_lower-shadow-rebound-graded_1d
idea tested: 110-01_lower-shadow-rebound-graded
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3941 USD
---
## Findings
- **F1:** Inside falling agitated, the lower shadow does not predict the rebound at any horizon: the date-averaged slope t of excess return on shadow is -0.87 at 1 day (233 dates), 0.07 at 3 days (78 dates), -1.44 at 5 days (46 dates) and -0.21 at 10 days (23 dates). The longest-shadow quintile has a 3-day excess of +0.55 % (t 0.38), below the shortest-shadow quintile at +1.83 % (t 1.99).
- **F2:** In the same regime, what the market rewards is the size of the day's close-to-close fall, measured in 20-day mean ranges. Its 1-day slope t is +2.29 (233 dates, corr 0.149). The biggest-fall quintile (median fall 0.62 mean ranges) gains a 1-day excess of +1.37 % (t 3.43) and a 2-day excess of +2.80 % (t 2.98). The other four quintiles sit between -0.17 % and +0.50 % at 1 day.
- **F3:** Where the day closes runs against the brief. A close nearer the day's low is followed by a larger next-day rise: the slope t on close location is -2.44 at 1 day and -1.38 at 2 days (in regime). The distance of the close below the high, in mean ranges, has a 2-day slope t of +1.79.
- **F4:** The fall-size effect has the same sign on every coin. Its 1-day slope t is 1.30 on BTC, 1.06 on LTC, 1.14 on XRP and 1.58 on ZEC. It is positive in 2018 (1.74), 2020 (2.57) and 2021 (0.59), flat in 2019 (-0.11), and positive in both window halves (1.74 for w1-w9, 1.71 for w10-w18).
- **F5:** The effect is about three times as strong per case inside the regime as outside. Outside, the 1-day slope t is 2.47 but the correlation is only 0.055 (2003 dates), against 0.149 inside the regime.
- **F6:** The fall effect fades with time. Its slope t drops from 2.29 at 1 day to 0.68 at 2 days, 1.41 at 3 days and -0.62 at 5 days. The plan's 3-day grid therefore caught little of it, and the book's +0.85 % total move per case was mostly drift: unusual move +0.52 %, t 1.20.

## Ideas
- `110-01.c1_sharp-fall-next-day-rebound` (from F2, F4, F5, F6): In a falling, agitated market, the larger a day's fall from the previous close, measured against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next day.
- `110-01.c2_close-at-low-short-rebound` (from F3, F1, F6): In a falling, agitated market, the closer a day closes to its low, measured as the distance from its high to its close against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
