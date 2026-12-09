---
line: 7.g patterns
backtest: 114-03.g1.g1_choppy-slide-twenty-day-continuation_1d
idea tested: 114-03.g1.g1_choppy-slide-twenty-day-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4259 USD
---
## Findings
- **F1:** In the choppy regime just after a rising state, the 10-day grid cases (114 cases) end 3.9 % below the coin's normal drift (t -1.82). The fall is graded by how young the choppy stretch is: -6.0 % for 0 to 10 days in (47 cases, 30 days, t -1.83), -2.7 % for 10 to 20 days (42 cases, t -1.22) and -1.6 % for 20 to 40 days (22 cases, t -0.23). It points the same way in 5 of 6 years and on 8 of 10 coins, four of them with t below -2 (BCH -2.64, DOGE -2.53, TRX -2.41, LTC -2.33).
- **F2:** In the choppy regime the coin's raw 20-day return ranks with its next 10-day excess return (Spearman 0.186, p 0.006, 217 cases). The ranking holds in both agitations (agitated 0.273, p 0.020, 72 cases; calm 0.246, p 0.018, 92 cases). The tested standardised, short-only forecast instead correlated -0.07 with the outcome.
- **F3:** Choppy stretches that came after a rise and have a negative 20-day return end 4.6 % below drift over 10 days (90 cases, 44 days, t -1.92). Those with a positive 20-day return end 1.2 % above drift (19 cases, t 0.31).
- **F4:** Within the falling regime, youth does not bring a larger fall, contrary to the brief. The excess return is +0.3 % at ages 0 to 20 days (121 cases, t 0.32), +1.1 % at 20 to 40 days and -3.3 % at 40 to 80 days (t -1.04).
- **F5:** The book's daily return correlates -0.31 with the coin's own daily return. Its mean by weekday shows no stable pattern (from -44 to +17 bps on about 265 coin-days each, no t computed). So the book's loss is the short position held through rises, not timing.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-03.g1.g1.g1_fresh-break-after-rise-slides` (from F1, F3): In a choppy market reached from a rise, the fewer days since the coin's close crossed below its 200-day mean, the larger the coin's fall over the next 10 days.
- `114-03.g1.g1.g2_choppy-twenty-day-continuation` (from F2, F3): In a choppy market, the coin's 20-day return continues over the next 10 days: the larger its 20-day fall, the larger its fall next, and the larger its 20-day rise, the larger its rise next.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
