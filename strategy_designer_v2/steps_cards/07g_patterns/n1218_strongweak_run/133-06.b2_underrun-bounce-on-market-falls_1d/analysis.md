---
line: 7.g patterns
backtest: 133-06.b2_underrun-bounce-on-market-falls_1d
idea tested: 133-06.b2_underrun-bounce-on-market-falls
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4427 USD
---
## Findings
- **F1:** The tested situation, a 1-day underrun on a day the other coins fell, shows no reliable rebound once each coin's normal drift is removed. In the two lowest 1-day-gap quintiles on down days, the 2-day excess was +1.63 % (t 1.57, 249 cases) and +1.94 % (t 1.22, 376 cases). Against the other coins' average the move was only +0.54 % (t 0.84) and +0.83 % (t 1.50). This matches step 5's unusual move of +0.20 % with t 0.87, which is 0.6 times the 0.34 % cost of a trade.
- **F2:** The largest 20-day laggards, the lowest quintile of the coin's 20-day return minus the other coins' average, had the strongest forward excess. It was +4.5 % over 5 days (t 1.91, 285 cases over 152 days) and +7.3 % over 10 days (t 1.80, 139 cases). The other quintiles were not ordered: over 5 days the middle quintile was −2.6 % (t −2.51) and the top quintile +0.8 % (t 0.74).
- **F3:** Most of the laggards' rebound is the whole market's own rise, not a closing of the gap. Against the other coins' average, the lowest 20-day-gap quintile gained only +2.1 % over 5 days (t 1.39) and +0.25 % over 10 days (t 0.10). The brief's test, with the market's move set aside, therefore shows nothing at these horizons.
- **F4:** In agitated markets the lowest 20-day-gap quintile had a 10-day excess of +18.5 % (t 2.63, 50 cases), and quintiles 1 to 4 lay between −2.1 % and −0.4 %. By year, the same quintile was +15.3 % in 2021 (t 2.25, 65 cases) and −9.8 % in 2018 (t −2.33). With about 150 cells examined, and the reading resting on one year, this does not stand out from chance.
- **F5:** In calm markets every 20-day-gap quintile from 0 to 3 had a negative 10-day excess, between −3.1 % and −7.0 %, with t as low as −3.27. This is a regime-wide drift: all coins drifted under their mean in calm periods, whatever their lead.
- **F6:** The other angles showed nothing graded. By the whole market's 1-day move, only the middle quintile stood out (−1.2 % over 2 days, t −2.36), while the extremes were +1.1 % (t 1.04) and +0.2 % (t 0.33). The weekday 1-day excesses all had |t| under 1.6. The book's mean bar return in a position was positive in every regime, from +0.03 % to +0.50 %, with nothing separating any regime.

## Ideas
- No ideas: The tested underrun bounce is too small and too uncertain to cover the cost of a trade (F1). The one pattern of size, the 20-day laggards' rebound in agitated markets (F2, F4), is the whole market's own rise rather than a move against the other coins (F3), and it rests on one year among about 150 cells examined. The other angles I looked at (other lead lengths, the market's 1-day move, weekday, regime, the book by regime) showed nothing graded beyond chance (F5, F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
