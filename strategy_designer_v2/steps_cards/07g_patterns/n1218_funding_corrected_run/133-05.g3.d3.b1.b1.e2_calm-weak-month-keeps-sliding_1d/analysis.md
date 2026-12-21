---
line: 7.g patterns
backtest: 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d
idea tested: 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4099 USD
---
## Findings
- **F1:** On the explore windows, inside calm bars, the 20-day return scaled by its 20 daily moves predicts the next 10 days' excess return only weakly. The day-clustered slope is +0.0217 with t 1.69 (221 cases, 93 days). The sign is unstable over time: t -0.86 in w1–w9 and t +2.01 in w10–w18. Without LTC, t is 1.84 (143 cases). This matches step 5's t of 0.39, so there is no reliable graded effect.
- **F2:** In calm bars the weakness is not graded but flat. The three lowest quintiles of the scaled return have excess 10-day returns of -4.9 %, -4.3 % and -7.0 % (t -2.4, -2.6, -3.9; about 44 cases each). The two highest quintiles have +0.3 % and -0.2 %. So what the short captures is mostly the calm regime's own low drift, not the depth of the weakness.
- **F3:** Being calm at all comes with a lower 10-day excess return than being agitated. On day means the difference is -4.79 % (Welch t -1.96; 93 calm days against 90 agitated). It is negative in 3 of the 4 years that have both states. This is a regime condition alone, not a graded situation, and the regime table of regime.md already shows it (calm regimes: +1.7 % to +3.5 % over 20 days, against +2.5 % to +4.3 % for agitated).
- **F4:** Coins rose more on Fridays and Saturdays. The day-mean return was +0.68 % (t 2.22, 309 days) on Fridays and +0.85 % (t 3.00, 310 days) on Saturdays, against -0.16 % to +0.45 % on the other days. Friday and Saturday beat the rest in 5 of 6 years and on 6 of 8 coins. But this is one calendar angle among many I looked at; it is not graded, and the map already holds "rising market late week gain" (045-01).
- **F5:** The other angles showed nothing that stands out once you allow for how many angles were tried:

## Ideas
- No ideas: Across the forecast, the regimes, the volatility level, the short-horizon moves and the weekdays, the only patterns that stand out are a calm-regime drift that is not graded (F2, F3) and a Friday–Saturday calendar effect that the map already holds (F4). Neither yields a new graded idea that is distinct from what is held and that the explore windows support beyond chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
