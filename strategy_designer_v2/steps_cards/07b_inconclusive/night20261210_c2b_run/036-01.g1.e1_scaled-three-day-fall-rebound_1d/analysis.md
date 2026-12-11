---
line: 7.b inconclusive
backtest: 036-01.g1.e1_scaled-three-day-fall-rebound_1d
idea tested: 036-01.g1.e1_scaled-three-day-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3636 USD
---
## Findings
- **F1:** In the explore half, the regime holds few independent cases: on the 5-day grid only 61 falling-agitated cases (22 with a positive forecast), from 4 coins (LTC 173 regime bars, ETH 90, XMR 80, ATOM 52; ALGO, DOGE and TRX none). So step 5's slope t of +1.09 on 251 cases sits on the predicted side but rests on a thin, few-coin sample.
- **F2:** On the 5-day grid, the forecast-positive cases give a slope of excess return on the forecast of -0.0004 (t -0.07, 22 cases), and on the scaled 3-day fall a slope with t -0.26. The graded part of the idea does not show in the explore half on its own horizon.
- **F3:** Ranked by the scaled 3-day fall, the 5-day excess return is smallest after the largest falls: +0.2 % in the top quintile (13 cases, mean 1.73 swings) against +5.3 %, +4.8 % and +3.3 % in the three lowest quintiles, which are near-flat or rising stretches. The regime's rebound is not ordered by the size of the fall.
- **F4:** Across the falling agitated regime, every case earns a positive 5-day excess return whatever the forecast: +2.8 % on all 61 cases (t 2.07), +2.3 % on the 39 forecast-zero cases and +3.8 % on the 22 forecast-positive ones. Most of what the book earns (Sharpe 0.89, total move +1.13 % per case) is the regime's general rebound, not the graded signal.
- **F5:** The grading shows only at other horizons, and only on very small samples. Over 10 days the slope on the scaled 3-day fall has t 2.89 on 12 fall cases. Over 3 days, and on the 1-day fall the brief names, every slope t is between 0.15 and 1.26.
- **F6:** The idea's measured size, an unusual move of +0.72 % per case (t 1.08, 255 days, strength 0.067), is about 2.1 times the 0.34 % cost of a trade. If real, it would pay, but at this sample size it cannot be told from zero. More coins are available in the same folds and were not tested: BTC, XRP, ZEC, ADA, LINK, SOL, UNI, AAVE, INJ, NEAR, SUI, TAO and ONDO.

## Ideas
- `036-01.g1.e1.b1_scaled-fall-rebound-more-coins` (from F1, F6): In a falling, agitated market, the larger a coin's fall over the last three days against its 30-day daily swing, the larger its rise over the next five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
