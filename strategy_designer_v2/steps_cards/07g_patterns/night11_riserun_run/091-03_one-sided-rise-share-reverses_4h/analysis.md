---
line: 7.g patterns
backtest: 091-03_one-sided-rise-share-reverses_4h
idea tested: 091-03_one-sided-rise-share-reverses
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4887 USD
---
## Findings
- **F1:** The tested idea has no effect in its own situation. In the falling profile, the 18-bar excess return of the grid cases by the run of rising 4h bars ending at the case bar does not grow with the run: run 0 is -0.56 % (t -1.52, 539 cases), run 1 is +0.44 % (t 0.83, 295), run 2 is -1.93 % (t -2.52, 131), run 3 is -0.80 % (t -0.49, 47), run 4 is -2.23 % (t -0.90, 16) and run 5+ is +3.00 % (t 1.13, 15).
- **F2:** Inside the falling profile, the past day's return does not grade the next 3 days either. By quintile of the 6-bar return, the excess returns are +0.48 %, -1.34 %, -0.94 %, -1.05 % and -0.09 % (204 cases each, the largest t -2.32), so the day's strongest rises are followed by about the coin's drift (-0.09 %, t -0.13).
- **F3:** The book lost money, and its trades lost more the longer they lasted. By quartile of duration, the mean trade return after fees was -3.50 % (36 h), -4.83 % (100 h), -6.36 % (190 h) and -6.66 % (524 h), over 1,325 trades. The book's daily returns ran against the coin's (correlation -0.37) and were negative in 2016, 2017, 2020 and 2021, the years the coins rose most (coins' mean daily returns +0.55 %, +1.11 %, +0.46 % and +0.65 %).
- **F4:** Grid bars in a falling 60-day trend are followed by a below-drift move that cannot be told from chance: -0.67 % per 18 bars, day-clustered t -1.04 (637 cases, 228 days). It flips sign across years: -1.20 % (t -2.02) in 2018, -1.33 % (t -3.15) in 2019, +1.34 % (t 2.28) in 2020 and +4.26 % (t 2.62) in 2017.
- **F5:** In a rising 60-day trend, the bars after the weakest day are followed by a larger rise than usual: the lowest quintile of the volatility-scaled 6-bar return is +2.17 % (day-clustered t 2.12, 149 cases, 77 days). The effect is not graded: the other quintiles are between -0.11 % and +0.33 %, and the correlation with the excess return is -0.02. It is not stable either, with t 0.84 in w1–w9 and 1.27 in w10–w18, and per year from -2.12 % to +2.60 %. Rising long strategies already fill that cell of the map (9 and 10).
- **F6:** Outside falling markets, a wide 4h bar relative to the coin's 30-day swing is followed by a rise (top quintile: down bars +2.80 %, t 2.16, 174 cases; up bars +1.91 %, t 1.10). It rests on the first windows: w1–w9 is +4.32 % (t 3.45), w10–w18 is +1.48 % (t 1.01), 2017 alone is +7.05 % (t 4.21), and 2018–2020 are between -0.14 % and +0.54 %. Agitated wide-range rebounds already fill the agitated long cells of the map.

## Ideas
- No ideas: Across about fifteen angles (the run and share of up bars, past 4h/1-day/3-day/60-day returns, range, close position, volatility ratio, trend, wide-bar direction, year, coin, half of the windows, and trade duration), no pattern stood out beyond the t of 2–3.5 expected by chance from so many cuts. The only candidates, the rising-market dip (F5) and the wide-bar rebound (F6), are ungraded or carried by one period, and they repeat long strategies the map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
