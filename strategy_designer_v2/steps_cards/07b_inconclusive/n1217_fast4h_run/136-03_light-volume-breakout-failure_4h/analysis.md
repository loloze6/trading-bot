---
line: 7.b inconclusive
backtest: 136-03_light-volume-breakout-failure_4h
idea tested: 136-03_light-volume-breakout-failure
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3636 USD
---
## Findings
- **F1:** The test's main measure is on the side the idea predicts but short of the bar: the short-direction move net of drift is +0.13 % per case, with t 1.87 (5,000 cases, 1,949 days). My recount of light-volume breakouts over 3 bars in the long direction agrees in sign: -0.15 %, t -1.20 (1,973 cases, 904 days).
- **F2:** The fall after a light-volume breakout is clearest over the very next 4-hour bar: -0.20 %, t -3.14 (1,978 cases, 906 days). For the lightest volume quintile it is -0.26 %, t -3.26 (1,090 cases, 633 days). Over 6 bars it is still -0.41 % (t -2.17), but over 3 bars it is only t -1.20.
- **F3:** The move after a breakout grows step by step with the bar's volume, as the brief says. Over 3 bars, from lightest to heaviest quintile, it is -0.21 % (t -1.36), -0.15 %, +0.08 %, +0.32 % (t 1.97) and +1.18 % (t 2.65). Over 12 bars it runs from -0.42 % to +1.28 % (t 2.44).
- **F4:** The light-volume effect is small and spread thin, not held in one place. Over 3 bars it is negative on 8 of 11 coins, with no coin beyond |t| 1.5 (LTC -0.28 %, t -1.34; ZEC -0.31 %, t -1.20; DOGE -0.62 %, t -1.47). It is about the same in rising (-0.15 %), falling (-0.12 %) and choppy (-0.13 %) trends. What it needs is more cases, which more coins would give, not a narrower condition.
- **F5:** The effect is far smaller than a trade costs. The total move is +0.04 % per case and the unusual move +0.13 %, against 0.31 % per trade (0.1 and 0.4 times the cost), and the book's Sharpe is -1.26. A clear answer on whether it is real will still not make it a paying book at this horizon.

## Ideas
- `136-03.b1_light-breakout-fails-more-coins` (from F1, F4): After a 4-hour bar closes above the highest high of the prior 24 hours on volume below the coin's average 4-hour volume of the past 5 days, the price falls over the next 12 hours, more the lighter that volume is against usual.
- `136-03.b2_light-breakout-fades-within-4h` (from F2, F3): After a 4-hour bar closes above the highest high of the prior 24 hours on volume below the coin's average 4-hour volume of the past 5 days, the price falls over the next 4 hours, more the lighter that volume is against usual.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
