---
line: 7.g patterns
backtest: 091-01.c1.c1_agitated-falling-month-jumps-fade_1d
idea tested: 091-01.c1.c1_agitated-falling-month-jumps-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4008 USD
---
## Findings
- **F1:** In coins whose 30-day return is between -30 % and -15 %, the next 3 days fall more than usual: -2.32 % below the coin's normal 3-day drift (t -4.37, 176 non-overlapping cases), about 7 times the 0.32 % cost of a trade. This holds in agitated bars (-2.25 %, t -2.41, 75 cases) and in calm bars (-2.37 %, t -3.86, 101 cases). It is negative on all four coins: LTC -2.82 % (t -3.79), XRP -2.71 %, BCH -1.68 %, XMR -1.36 %. It is negative in 2016, 2018, 2019 and 2021 (t -2.6 to -4.1); 2017 is the only positive year, with 3 cases.
- **F2:** Over all bars with a negative 30-day return, the deeper the fall measured in usual moves (30-day return over the 30-day daily std × √30), the weaker the next 3 days (Spearman +0.113, p 0.009). The second-lowest octile of that measure gives -1.60 % (t -2.23, 145 cases) and the lowest -1.13 % (t -1.50). The few months worse than -30 % give only -0.71 % (t -0.65, 107 cases), so the effect does not keep growing at the extreme.
- **F3:** Continuation also shows inside falling months on down days that close in the bottom third of their range: -1.46 % over 3 days (t -2.24, 141 cases). Such days closing in the top third give +1.52 % (t 0.78, 18 cases).
- **F4:** The tested fade is graded only inside the book's own regime, and on very few cases. On the 3-day grid, up days give -0.94 % (t -0.96, 54 cases) at 0.3 to 1 usual moves, -2.15 % (t -1.62, 20) at 1 to 2 usual moves and -8.05 % (t -2.57, 6) above 2. Over all falling months the rise's size barely ranks the outcome (Spearman -0.056, p 0.19).
- **F5:** The book's trades lose more the larger the short. The weakest third of entry forecasts nets +0.51 % per trade. The middle third nets -1.18 % and the strongest third -1.64 %, at the same median holding of 3 days. So the strongest jump-fade signals are the ones that lose.
- **F6:** Next-day returns are higher after Thursday and Friday closes: +0.57 % (t 2.67) and +0.82 % (t 3.74). The Welch t against the other weekdays is 2.89 (p 0.004). This holds on all four coins and in 5 of 6 years. A late-week gain idea is already held in the rising profile (045-01), so I do not propose it again.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `091-01.c1.c1.g1_falling-month-scaled-continuation` (from F1, F2, F3): In a coin whose 30-day return is negative, the deeper that 30-day fall is against the coin's usual move (its 30-day return over the standard deviation of its daily returns over the past 30 days, scaled to 30 days), the more the coin keeps falling over the next 3 days.
- `091-01.c1.c1.g2_falling-month-low-close-continuation` (from F3, F1): In a coin whose 30-day return is negative, the lower a down day closes within its high-low range, the more the coin falls over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
