---
line: 7.g patterns
backtest: 114-06.c1.b1_steady-deep-fall-more-coins_1d
idea tested: 114-06.c1.b1_steady-deep-fall-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6765 USD
---
## Findings
- **F1:** The smoothness grading the brief bets on runs the wrong way for falls. On the 28-day grid, the smoothest third of 28-day falls was followed by an excess return of -1.5 % (t -0.30, 52 cases), while the jumpiest third was followed by -5.6 % (t -1.68, 52 cases). At 14 days the smooth third was +4.5 % against -3.3 % for the jumpy third, and at 7 days it was -1.1 % against -2.3 %. A smooth fall never continued more than a jumpy one.
- **F2:** On the 28-day grid, the outcome after a fall splits by regime and does not depend on smoothness. In falling calm the next 28 days ran -14.1 % below drift (t -3.52, 49 cases). In falling agitated they ran +21.1 % above drift (t 2.71, 18 cases). The book lost -15.4 bps a bar in falling agitated (t -3.39, 710 bars, 92 % of them in a position). Both of these repeat strategies the regime map already holds: falling calm short (8 held) and falling agitated long (5 held).
- **F3:** In the choppy trend, a 28-day fall was followed by more fall at 14 days in all three agitation states, the only regime where every agitation state agreed. Choppy calm: -8.4 % below drift (t -4.63, 13 cases on 11 days). Choppy agitated: -6.6 % (t -1.25, 20 cases on 13 days). Choppy with unknown agitation: -6.6 % (t -1.34, 25 cases on 16 days). At 28 days the same signs held: -11.7 % (t -1.78), -4.8 % (t -0.96) and -3.4 % (t -0.47).
- **F4:** Inside choppy agitated, the 14-day excess return was graded by the 28-day return, though weakly. The lowest third was followed by -11.1 % (t -1.58, 12 cases), the middle third by -0.5 % (t -0.11), and the top third by +10.0 % (t 0.82).
- **F5:** The book also lost -22.5 bps a bar in rising calm (t -3.41, 1,133 bars, 58 % of them in a position). Shorting 28-day falls inside a rising market cost money there.
- **F6:** Large up days scaled by recent volatility were followed by gains, but not clearly enough to count. In the rising trend, the top fifth of such days was followed by +8.5 % above drift over 7 days (t 2.33, 107 cases on 54 days), and the top fifth beat the other four fifths in 10 of 12 coins. Pooled over all regimes, though, the top fifth gave only +4.0 % (t 1.64). In windows w1–w9 it gave +5.7 % (t 0.98). Given how many angles I looked at, this does not stand out, and rising longs are already held by 30 strategies.

## Ideas
- `114-06.c1.b1.g1_choppy-market-fall-continues` (from F3, F4, F1): In a choppy market, the deeper a coin's 28-day fall, the further the coin keeps falling over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
