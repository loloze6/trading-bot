---
line: 7.g patterns
backtest: 137-01_choppy-fall-convex-rebound_1d
idea tested: 137-01_choppy-fall-convex-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4250 USD
---
## Findings
- **F1:** In the choppy market, the next-day excess return after a down day rises steadily with the depth of the fall in 20-day swings: -0.30 % (t -0.89, 462 cases) for falls under half a usual move, +0.30 % (t 0.54, 315) for half to one move, +1.07 % (t 1.79, 203) for one to two moves, and +2.67 % (t 1.28, 58) beyond two moves.
- **F2:** Fitted as a straight line on choppy down days, the next-day return (in units of the coin's usual daily move) rises 0.244 per unit of scaled fall (t 2.27, 1034 cases, clustered by day); the tested squared term adds nothing beyond this line (t 0.43). The rebound is graded and roughly proportional, not convex.
- **F3:** The same proportional slope is weaker outside chop, at 0.124 in rising markets (t 1.55, 1909 cases) and 0.037 in falling markets (t 0.65, 1372 cases), so the graded rebound belongs to the choppy regime.
- **F4:** Inside chop the slope holds in both agitation states, 0.271 when agitated (t 1.91, 317) and 0.107 when calm (t 1.22, 394), so the effect is not tied to one agitation state.
- **F5:** On choppy down days of more than half a usual move, those closing in the lower half of the day's range rebound next day by +1.04 % (t 1.86, 332 cases, bottom quarter) and +0.96 % (t 1.72, 193, second quarter), while upper-half closes do not. This low-close rebound is already held on the map ("calm chop wide low close", "choppy agitated wide low close rebound"), so it is not proposed again.
- **F6:** Choppy calm small up days (0 to 1 usual move) are followed by a next-day excess return of -1.13 % (t -2.63, 178 cases), negative in every year (2016 t -2.34) and on 6 of 8 coins. Given about 100 cells examined and no grading (the up-day slope in choppy calm is +0.08, t 1.37), it does not stand out from chance.
- **F7:** The book's case is thin against costs: the unusual move is +0.27 % per case, equal to the 0.28 % cost of a trade, while the deepest choppy falls carry +1 % to +2.7 % next day. A forecast proportional to the scaled fall, rather than to its square, keeps the deep cases but also weights moderate falls that move enough to pay.

## Ideas
- `137-01.g1_choppy-fall-proportional-rebound` (from F1, F2, F3, F4, F7): In a choppy market, the next-day rise after a down day grows in proportion to the size of the fall, measured in units of the coin's 20-day daily swing. A fall of two usual moves is followed by about twice the rise that follows a fall of one usual move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
