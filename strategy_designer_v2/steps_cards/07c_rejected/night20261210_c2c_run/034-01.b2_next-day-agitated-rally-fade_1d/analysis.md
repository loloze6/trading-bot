---
line: 7.c no effect
backtest: 034-01.b2_next-day-agitated-rally-fade_1d
idea tested: 034-01.b2_next-day-agitated-rally-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3668 USD
---
## Findings
- **F1:** In falling agitated markets, up days were not followed by a decline but by a small rise. Over the next day the excess return over the coin's drift was +0.35 % (t 1.09 with the cases of one day taken together, 192 cases). Over the next 3 days it was +2.33 % (t 2.49, 63 non-overlapping cases). This is the reverse of the tested idea, and it matches step 5's unusual move of +0.01 % (t 0.04).
- **F2:** The size of the up day does not make the next day weaker; it leans the other way. The Spearman correlation between the swing-scaled rise and the next-day excess return was +0.086 on up days. By tercile of the rise, the next-day mean was -0.06 % (low), +0.55 % (mid) and +0.55 % (high).
- **F3:** The rise after up days shows on every coin over 3 days: ATOM +2.19 %, BTC +1.37 % (t 2.08), XMR +2.95 % (t 2.90) and ZEC +1.56 %. The next day, only ZEC was slightly negative (-0.13 %, t -0.21, 40 cases).
- **F4:** The rise holds in every year over 3 days: 2018 +1.55 %, 2019 +0.86 %, 2020 +3.87 % (t 3.83), 2021 +1.63 % (t 2.47). No window shows a next-day decline after up days: w7 +0.46 %, w10 +0.05 %, w13 +0.71 %, w17 +0.33 %.
- **F5:** Down days in the same regime were also followed by rises. Days with a fall of 1 to 2 of the coin's 30-day swing were followed by +2.05 % the next day (t 2.42, 20 cases) and +3.45 % over 2 days (t 2.54). So the regime's bars lean upward after both up and down days, and they offer no short.
- **F6:** No other part of the up days gives a decline that a short could use. The lowest 1-day means by tercile were:

## Ideas
- No ideas: In falling agitated markets, up days of every size, on every coin and in every year were followed by flat-to-rising prices, not declines (F1 to F4), and no part of the theme's situation points to a fall a short could take (F5, F6), so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
