---
line: 7.b inconclusive
backtest: 136-01_saturday-rise-repeats_1d
idea tested: 136-01_saturday-rise-repeats
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4136 USD
---
## Findings
- **F1:** On the explore half (1,165 coin-Fridays, 310 days), the forecast-signed Saturday return against each coin's own drift averages +0.35 % (t 1.42). Against the other coins' mean return that same Saturday, the same signed return is -0.01 % (t -0.10). The main measure's positive lean is therefore the Saturday rise that all coins share, not a Saturday strength that belongs to the coin.
- **F2:** The forecast does not grade the next Saturday. Its correlation is 0.002 with the Saturday return minus drift and -0.04 with the return minus the coins' same-day mean. By forecast quintile from lowest to highest (mean forecast -3.5 to +6.3), the Saturday return minus drift is +0.12 %, +0.16 %, +1.24 %, +0.48 % and +0.12 %, which does not rise with the forecast.
- **F3:** Saturdays rise for every case whatever the forecast: +0.43 % above the coins' drift (t 1.54, 310 days). Positive-forecast cases gain +0.60 % (t 1.72, 759 cases), but negative-forecast cases still rise +0.11 % (406 cases), so the short side loses. The book was long on 65 % of the cases, and that long tilt alone harvested the shared Saturday premium.
- **F4:** The signed return does not persist after Saturday. Saturday to Sunday it is -0.23 % (t -1.06), and from Friday's close to Sunday's close it is +0.09 % (t 0.26). The Saturday gain is spent by Sunday rather than building into a lasting move.
- **F5:** No part of the data holds a graded effect. By window, the signed Saturday return ranges from -1.78 % to +1.62 %, and 7 of 18 windows are negative. By quartile of forecast strength, it is +0.65 %, +0.14 %, +0.68 % and -0.06 %, so the strongest forecasts do worst. The only regime with t above 2 is the rising trend (+0.96 %, t 2.26), and inside it the rising calm cases are negative (-0.45 %).
- **F6:** The idea is far smaller than a trade's cost. Per case the total move is +0.19 % against a 0.31 % round-trip cost, and the unusual move is +0.13 % with t 0.89 over 503 days.

## Ideas
- No ideas: The theme's effect is not in the data: a coin's own recent Saturdays do not predict its next Saturday beyond the Saturday rise every coin shares (F1, F2). The forecast's top cases are no better than its bottom ones, and no window, coin or regime shows a graded link (F5). More data or a narrower condition would only re-measure the shared weekday premium, which is a different situation from the brief's.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
