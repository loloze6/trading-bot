---
line: 7.b inconclusive
backtest: 133-01_fitted-autocorrelation-next-day-forecast_1d
idea tested: 133-01_fitted-autocorrelation-next-day-forecast
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4050 USD
---
## Findings
- **F1:** The test's flat result comes from two halves that cancel. Where the fitted 60-day lag-one coefficient is positive (2,884 bars, 28 % of the bars with a value), the slope of the next-day unusual return on the forecast is −9.19 bps per forecast unit (t −4.45), the opposite of the idea. Where it is negative (7,259 bars), the slope is +0.57 bps (t 0.93), indistinguishable from zero. The pooled main measure therefore lands on the wrong side (−4.05e-5, t −1.31).
- **F2:** The effect is graded, and its sign is the reverse of the theory's. Among bars with a positive coefficient, the next-day unusual return regressed on the last move's z-score has a slope of −40.6 bps per z (t −2.96, 1,898 bars). On the recomputed coefficient's top quintile the slope is −62.3 bps per z (t −3.96); the lower quintiles have |t| under 1.5.
- **F3:** With a positive coefficient, the next day gives back the last move. The mean reversal is +39.5 bps unusual (+38.7 bps total), t 1.79 with each day's cases taken together (2,884 cases on 1,395 days). It grows with the coefficient's tercile (−33, +44, +54 bps) and with the last move's size (|z| quartiles −23, −13, +56, +73 bps). Per case this is about 1.4 times the cost of one trade (0.28 %), against 0.0 times for the tested idea.
- **F4:** The cases with the largest forecasts carry the wrong sign. The signed next-day unusual move in the top |forecast| quartile is −42.0 bps (2,537 bars), against +4.5, +18.9 and +2.5 bps in the three lower quartiles. The book's −9.05 bps a day in a position comes from betting on continuation exactly where reversal follows.
- **F5:** The tested slope's sign changes from window to window, from w16 (−14.0 bps, t −2.81) to w17 (+5.8 bps, t +2.48). Only 5 of 12 coins have a positive slope. Mixing the coefficient's two signs into one forecast leaves no stable direction.
- **F6:** The reversal under a positive coefficient is not confined to one trend regime: rising +41.9 bps (t 1.21), falling +33.7 bps (t 1.47) and choppy +40.2 bps (t 0.95). It is positive in 8 of 10 coins, with ZEC at +90 bps (t 2.32) and GRT at +477 bps (t 2.54, 17 cases).

## Ideas
- `133-01.b1_positive-autocorrelation-day-reverses` (from F1, F2, F3, F4, F6): The next day's return has the sign of minus the coin's last one-day return, only while its rolling 60-day lag-one autocorrelation coefficient is positive. The move is larger the larger that coefficient and the larger the last day's move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
