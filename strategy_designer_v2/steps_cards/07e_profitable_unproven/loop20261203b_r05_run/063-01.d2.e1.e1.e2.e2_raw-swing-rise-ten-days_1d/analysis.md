---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days_1d
idea tested: 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.6263 USD
---
## Findings
- **F1:** The book earns mostly from the market's own rise in rising calm. On its 547 days of the regime it makes 50.0 bps a day, of which 33.6 bps is the position times the coin's mean daily return, while holding the same coins makes 40.0 bps a day. Its position is long on 97.7 % of the regime's coin-days, and timing adds only 5.8 bps per coin-day.
- **F2:** The book is mostly a volatility-targeted long held through rising calm. Its position correlates 0.74 with a plain volatility-target always-long position (the config's 0.38 target over realised vol, capped at 2). That always-long position has a Sharpe of 2.55 on the same days, against 2.10 for the book and 1.90 for holding.
- **F3:** The idea's own signal does not earn the book's day. On rising calm coin-days with a positive forecast the coin's next-day return is 29.8 bps (535 days), against 47.1 bps on days with no forecast (421 days). On the 10-bar grid, up-forecast cases return 4.69 % against 3.95 % for flat ones (Welch t 0.20, 46 against 48 cases).
- **F4:** The gain is concentrated in time. Windows w14 and w15 sum to +2.03 and +1.72 of daily book return, against -0.52 in w13, -0.49 in w4 and -0.11 in w18. Among the coins, ZEC's 57 regime days earn 141 bps each against 32 to 53 bps for the others.
- **F5:** Measured signed, with a fall counted as a negative move, the day's swing-scaled return is graded with what follows in rising calm. The slope of the next 5 days' unusual move on the day's return over its 30-day swing has t 3.59 (149 non-overlapping cases); over the next 10 days, t 2.80 (73 cases). In rising agitated it is t 0.70 and t 0.10. Day-of-return quintiles at 5 days go from -1.47 % (largest falls) to +6.56 % (largest rises). These are plain OLS t's, not day-clustered.
- **F6:** Inside rising calm, the coin's quieter states rise more. By 30-day swing tercile, next-day returns are 75.4 bps (t 4.80), 44.8 bps (t 1.51) and 14.7 bps (t 0.49), lowest swing first. The slope of the 10-day unusual move on the 30-day swing is negative (t -2.16, 73 cases).
- **F7:** The 10-day return in swings is also graded with the next 10 days in rising calm (t 3.35, 73 cases; t 3.23 at 5 days). This repeats the held idea 058-03.e1, "calm rise stretch ten days", already on the regime map.

## Ideas
- `063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days` (from F5, F3): In a rising, calm market, the larger a coin's one-day return in units of its 30-day daily swing, the larger its rise over the next 5 days beyond its normal drift, with a deep fall day followed by the smallest rise.
- `063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most` (from F6, F1, F2): In a rising, calm market, the lower a coin's 30-day daily swing, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
