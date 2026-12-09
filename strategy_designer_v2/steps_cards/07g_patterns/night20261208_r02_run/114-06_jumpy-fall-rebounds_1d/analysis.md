---
line: 7.g patterns
backtest: 114-06_jumpy-fall-rebounds_1d
idea tested: 114-06_jumpy-fall-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5974 USD
---
## Findings
- **F1:** The tested situation has no graded rebound: across falling 28-day windows split into quintiles of the top-3-loss share of the fall, the mean excess 14-day return runs -4.76 %, -2.30 %, +1.86 %, -2.59 %, +4.40 %, with no quintile reaching |t| 1.2 (about 60 cases each), consistent with the verdict's -0.39 % unusual move (t -0.46).
- **F2:** The brief's core contrast is absent: holding the size of the move fixed (terciles of the absolute 7-, 14-, 21- and 28-day return), smooth paths minus jumpy paths give a signed excess 7- or 14-day return between -2.57 % and +0.78 %, with t between -1.04 and +0.61 in all 8 combinations.
- **F3:** Path efficiency (net move over summed absolute daily moves) does order the next 7 days. For the 14-day efficiency, the top quintile minus the bottom is +5.00 % (Welch t 3.27), and the efficiency-weighted excess is +2.10 % (t 1.89, 1,526 grid cases). This does not hold over time: t is 2.44 in w1-w9 against 0.84 in w10-w18, and the 14-day horizon gives t 0.68.
- **F4:** Large down days in choppy markets (more than one 60-day standard deviation) are followed by a +2.28 % excess 3-day return (t 1.28, 79 cases), but the sign flips between halves (t -3.25 in w1-w9, +2.18 in w10-w18).
- **F5:** Raw next-day returns are high on Thursday and Friday closes (+0.55 % t 3.52, +0.62 % t 4.49). Once each coin's mean is removed this falls to t 0.60 and 1.07, so the weekday pattern is the coins' drift and not a day effect.
- **F6:** The book earns from drift, not timing. Its in-position days average +0.195 % against -0.010 % flat. The total move per case (+2.01 %) is almost all the normal drift (+2.40 %), which is why its Sharpe trails holding by 0.21.

## Ideas
- No ideas: Over about 40 cuts (the forecast, path efficiency at four lengths and two horizons, regimes, volatility, large daily moves, weekdays, the book's best and worst days), the only pattern near significance is the 14-day efficiency's 7-day continuation (F3). It fades in the later windows, is not graded robustly, and does not separate smooth from jumpy moves of the same size (F2), so nothing stands out from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
