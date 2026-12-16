---
line: 7.g patterns
backtest: 122-01.c1.b1.b1.b1_floor-break-all-coins_1d
idea tested: 122-01.c1.b1.b1.b1_floor-break-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4155 USD
---
## Findings
- **F1:** In rising calm bars, only the 20-day-low breaks the idea uses could be tested here, and they were too few to settle anything: a 5-day short unusual move of +1.7 % (t 0.49, 8 cases on 7 days) and a 20-day one of +15.2 % (t 1.28, 5 cases on 5 days); the looser 10-day-low break gave +0.3 % over 5 days (t 0.21, 24 cases) and +6.2 % over 20 days (t 0.85, 16 cases).
- **F2:** The book itself lost across its trades, at -0.10 % net per trade over 26 trades with 34.6 % winners; the loss came mostly from BTC (-9.15 % mean over 9 trades) and was offset by a few large ZEC and DOGE wins (+13.2 % over 3 and +10.3 % over 2), so its result rests on a handful of episodes.
- **F3:** The clearest grading in rising calm bars points the long way, which is off this research's short side: the strongest scaled one-day rises were followed by a 5-day unusual move of +6.0 %, against -1.4 % after the weakest (top minus bottom quintile t 2.10, Spearman 0.165, 171 grid cases); closes high in the 20-day range showed the same, +5.4 % against -1.8 % (t 2.35).
- **F4:** The short half of that grading did not hold year by year: after the most negative scaled one-day returns, the 5-day unusual move was -2.6 % in 2016, -8.3 % in 2019, +0.8 % in 2020 and -0.2 % in 2021, on 3 to 15 cases a year.
- **F5:** Sharp scaled one-day falls (more than 2 of the coin's daily swings) in rising calm were followed by a short unusual move of +11.7 % over 20 days (t 2.11), but on only 11 cases over 9 days, with +2.2 % over 5 days (t 0.91); among about 30 angles tested, this does not stand out from chance.
- **F6:** The other short candidates in rising calm pointed the wrong way: heavy-volume down days gave a short unusual move of -2.7 % over 5 days (t -1.20, 56 cases), and new 20-day highs that closed below the open gave -7.6 % (t -1.52, 23 cases); weekday groupings over 5 days ranged from -2.7 % to +4.3 % on about 30 cases each, which is noise.

## Ideas
- No ideas: Across the floor breaks, sharp falls, heavy-volume down days, failed new highs, volatility, range position and weekday in rising calm bars, no short-side pattern stands out from chance (the best is t 2.1 on 11 cases out of about 30 angles), and the one graded pattern that does stand out is a long-side continuation, outside this research's short side and already well held on the regime map's rising calm long cell.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
