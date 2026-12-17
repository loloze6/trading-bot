---
line: 7.g patterns
backtest: 133-03.b1.b2_broken-tested-low-ten-days_1d
idea tested: 133-03.b1.b2_broken-tested-low-ten-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4497 USD
---
## Findings
- **F1:** The broken-low continuation shows up only in calm markets. In my 10-day grid, cases with the close under a swing low touched once or twice moved against the coin's drift by -4.1 % in choppy calm (t -2.07, 21 cases, 17 days), -3.7 % in falling calm (t -1.51, 75 cases, 43 days) and -5.4 % in rising calm (t -1.88, 24 cases, 20 days). In falling agitated the same cases moved +4.6 % (t 1.01, 40 cases), and lows touched 3 or more times in falling calm moved -6.1 % (t -1.11, 21 cases).
- **F2:** The book loses its short positions in agitated regimes and earns about nothing in calm ones. The mean gain per position-day was -19.7 bps in falling agitated (the coin rose +39.1 bps) and -15.2 bps in rising agitated (the coin rose +24.7 bps), against +0.05 bps in falling calm and +1.4 bps in choppy calm.
- **F3:** The touch count does not grade the follow-through. The excess move by touch count was -1.8 % for 1 touch (314 cases), -1.6 % for 2 (101), +1.9 % for 3 (27) and -1.7 % for 4 (14). The slope of the excess move on touches was +0.0045 (p 0.60), whereas a further fall per extra touch would give a negative slope here. Step 5's own slope was the wrong sign too (-0.0082).
- **F4:** How far the close sits below the broken low does not grade the fall either. Across depth quintiles the excess move stays between -0.7 % and -2.5 %, each with t under 1.1 in absolute value (93 cases each).
- **F5:** The day after the most negative fifth of vol-scaled daily moves, the coin rises +135 bps (t 4.6, 1,592 coin-days), against +6 to +26 bps after the middle quintiles. This holds in every trend regime.
- **F6:** The rebound after the largest down days also holds in rising markets, where the regime map holds only continuation ideas: +106 bps the next day in rising calm (t 2.5, 164 coin-days) and +126 bps in rising agitated (t 2.7, 254 coin-days).
- **F7:** The 10-day grid cases with the close in the top fifth of its 20-day range moved +5.6 % beyond drift (t 2.1, 155 cases), and the top fifth of 10-day returns +4.9 % (t 1.9). This is momentum, which the portfolio already holds widely, so I write no idea from it.

## Ideas
- `133-03.b1.b2.g1_calm-broken-low-continuation` (from F1, F2, F3): In a calm market, when a coin closes below a swing low it bounced from in the past 90 days, it keeps falling over the next 10 days, and the more times that low had held, the larger the further fall.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.b1.b2.g2_uptrend-sharp-drop-rebound` (from F5, F6): In a rising market, after a day whose fall is large against the coin's own recent daily swings, the coin rises over the next day, and the larger that fall measured in its usual daily swings, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
