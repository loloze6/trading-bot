---
line: 7.g patterns
backtest: 136-03.b1_light-breakout-fails-more-coins_4h
idea tested: 136-03.b1_light-breakout-fails-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6764 USD
---
## Findings
- **F1:** On breakout bars (a 4-hour close above the highest high of the prior 6 bars), the unusual move afterwards grows with the bar's log volume against its prior-30-bar mean: 0.92 % per unit of log ratio over 12 hours (t 2.18; 2595 cases, 1047 days) and 0.17 % over 8 hours (t 2.08; 3560 cases). Over 12 hours, the heaviest volume quintile gains +1.70 % (t 2.54; 556 cases, 363 days) and the lightest loses -0.45 % (t -2.55; 452 cases, 335 days).
- **F2:** Heavy-volume breakouts carry and light ones do not. Over 12 hours, breakouts with volume above the 5-day mean gain +0.56 % up to 2020 (t 2.88; 1204 cases, strength 0.14) and +0.63 % after 2020 (t 0.98; 574 cases). Light breakouts move -0.02 % up to 2020 (t -0.12) and +0.05 % after 2020 (t 0.14).
- **F3:** The volume grading holds across regimes, periods and most coins. The breakout slope at 12 hours is 0.77 % in agitated markets (t 3.21) and 0.52 % in calm ones (t 3.41). It is 0.53 % up to 2020 (t 4.27) and 2.18 % after 2020 (t 1.27). By coin: LTC t 3.95, XRP t 3.45, BCH t 3.15, BTC t 2.10; ATOM is opposite (t -0.97) and so is GRT (t -1.71).
- **F4:** The grading is not limited to breakouts; it holds on every up bar.
- **F5:** Up bars on light volume fall back over the next 24 hours. In the lowest volume quintile they lose -0.63 % (t -2.93; 1138 cases, 733 days), and in the second quintile -0.59 % (t -2.81; 1137 cases). Down bars in the same quintiles move -0.01 % (t -0.04) and -0.26 % (t -1.27).
- **F6:** The tested short on light breakouts is far smaller than the cost of a trade, while the heavy end is not.

## Ideas
- `136-03.b1.g1_heavy-breakout-volume-carries` (from F1, F2, F3, F6): After a 4-hour bar closes above the highest high of the prior 24 hours on volume above the coin's average 4-hour volume of the past 5 days, the price rises over the next 12 hours, more the heavier that volume is against usual.
- `136-03.b1.g2_breakout-volume-signs-follow-through` (from F1, F2, F3): After a 4-hour bar closes above the highest high of the prior 24 hours, the price over the next 12 hours follows that bar's volume against the coin's average 4-hour volume of the past 5 days: it falls after the lightest bars and rises after the heaviest, more the further the volume sits from usual.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `136-03.b1.g3_heavy-volume-up-bar-continues` (from F4): After any 4-hour bar that closes up on volume above the coin's average 4-hour volume of the past 5 days, the price keeps rising over the next 24 hours, more the heavier that volume is against usual.
- `136-03.b1.g4_light-volume-up-bar-fades` (from F5, F4): After a 4-hour bar that closes up on volume below the coin's average 4-hour volume of the past 5 days, the price falls over the next 24 hours, more the lighter that volume is against usual.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
