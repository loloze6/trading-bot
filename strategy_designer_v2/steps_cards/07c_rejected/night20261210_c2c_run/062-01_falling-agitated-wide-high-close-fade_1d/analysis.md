---
line: 7.c no effect
backtest: 062-01_falling-agitated-wide-high-close-fade_1d
idea tested: 062-01_falling-agitated-wide-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3880 USD
---
## Findings
- **F1:** In falling agitated markets, the day after a high close on a wide day was not a fall. The step-5 measure gives the short's excess gain over the coin's drift at -0.035 % per case, with t -0.51 over 2514 cases and 857 days. The idea's size is an unusual move of -0.08 % per case (t -0.34, 489 days), or -0.011 of the coin's usual 5.26 % daily move. That is -0.2 times the 0.31 % cost of a trade.
- **F2:** The market rose instead. On all 335 falling-agitated coin-days of the explore half (163 days), the coin's next-day return beat its drift by +0.55 % (t 1.75). The excess stays positive over longer horizons: +1.11 % over 2 days (t 1.61), +1.41 % over 3 days (t 1.74) and +2.48 % over 5 days (t 1.36). It is positive in each of the four windows that hold the regime: w7 +0.79 %, w10 +0.18 %, w13 +1.50 %, w17 +0.39 %.
- **F3:** The product does not grade the fall. Its Spearman correlation with the next-day excess return is -0.046. The bottom product quintile had the largest next-day rise, +1.50 % (t 2.67, 67 cases). The top quintile rose +0.60 % (t 1.26), and the step-5 supporting check found top-minus-bottom thirds at Welch t +0.95, failed.
- **F4:** On high closes, the width of the day changed only how much the coin rose, never making it fall. Narrow days closing high rose +1.71 % the next day (t 2.61, 37 cases, 33 days) and +3.86 % over 3 days (t 1.83). Wide days closing high were flat: -0.04 % the next day (t -0.05, 38 cases) and +0.94 % over 3 days (t 0.56).
- **F5:** The top-product cases do not fall on any coin or in any year with weight. BTC was -0.08 % (t -0.11, 29 cases), while ATOM, XMR and ZEC rose +0.9 % to +1.6 %. The only negative year, 2018 at -2.54 %, rests on 5 cases (t -1.45). Nearly all top-quintile days were up days (65 of 67).
- **F6:** The other short situations tried in the regime also fail. The top quintile of the prior 5-day return rose +0.41 % the next day (t 0.69). The top quintile of the prior 20-day return rose +1.13 % (t 1.42). The largest next-day rise came after the worst day-return quintile, +1.45 % (t 2.65), which is a rebound on the long side and outside this research's short side.

## Ideas
- No ideas: In falling agitated markets the coins rose after high closes on wide days, and after every other situation measured (F1–F6), so the theme's short-side give-back is not in the data and no short idea on the theme has a finding to rest on.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
