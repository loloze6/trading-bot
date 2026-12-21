---
line: 7.g patterns
backtest: 133-04.c1_lone-fall-rebounds-falling_1d
idea tested: 133-04.c1_lone-fall-rebounds-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4418 USD
---
## Findings
- **F1:** The tested idea's lone fall in a falling market showed no rebound on the record's own grid: the coin fell over 3 days while at most half of the others fell (forecast above 0), and the mean excess 5-day return was -0.11 % (t -0.11, 217 cases on 118 days); its unusual move was +0.36 % (t 0.60), only 1.1 times the 0.33 % cost of a trade.
- **F2:** In a falling market, a coin that fell while the other coins were split (34 % to 66 % of them down) gained +8.2 % in excess over 5 days (t 2.06, 26 cases on 17 days); this rests on one grid. Moving the grid by one to four days gave +8.7 % (t 1.69), -0.55 %, -0.21 % and -2.70 % (t -1.54), so it is chance-level.
- **F3:** A coin that fell over 3 days while more than 66 % of the other coins also fell lost a further 2.6 % in excess over 5 days (t -2.14, 387 cases on 119 days). That is the opposite of the brief's "broad moves revert". The other coins fell 2.1 % over the same 5 days (t -1.69), and the coin against the others moved only -0.18 % (t -0.86), so the coin's own share of the broad fall was not given back; the market as a whole kept going.
- **F4:** That broad-fall continuation does not hold across grids: the five grid offsets give -2.2 % (t -1.82), -1.4 % (t -1.01), -0.6 % (t -0.48), +0.65 % (t 0.49) and -0.84 % (t -0.76).
- **F5:** By coin, the broad-fall continuation is concentrated in DOGE (-9.4 %, t -6.0, on only 25 cases). On LTC, BCH and XMR it is between -1.6 % and -2.0 % with t from -0.8 to -1.7. By agitation, the strongest reading is calm (-3.5 %, t -2.69, 139 cases on 63 days).
- **F6:** Neither a coin's 3-day return against the others nor the others' mean 3-day return predicts the next 5 days. The correlation of the coin's 3-day move against the others with its next 5-day move against the others is 0.021, and the correlation of the others' mean 3-day return with the coin's excess 5-day return is 0.009. No 3-day quintile reaches t 2.1 and none is monotonic.
- **F7:** On 1-day horizons, no combination of breadth and the coin's own move shows a following move: all six cells have |t| below 0.5, with 329 to 2,079 cases each.
- **F8:** The book earned little and unevenly: on active days the mean was -4.8 bps a day in 2018, +1.1 in 2019, +15.0 in 2020 and +4.5 in 2021. The yearly return was +0.2 % with a Calmar of 0.009.

## Ideas
- No ideas: I looked at about 80 cuts (breadth, side, size, trend, agitation, year, coin, and the coin's move against the others, on 1- and 5-day horizons with five grid offsets), and no pattern stood clear of chance. The two cells near t 2 (the lone fall in a falling market, and the broad fall continuing) each fade or flip when the 5-day grid is shifted, and the broad fall's continuation is the whole market's move, not the coin's own.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
