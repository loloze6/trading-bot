---
line: 7.g patterns
backtest: 122-01.c1_calm-falling-weakness-continues_1d
idea tested: 122-01.c1_calm-falling-weakness-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4948 USD
---
## Findings
- **F1:** In falling calm, coins fell more than their normal drift at every horizon, but the drop the tested idea graded by did not carry it: mean excess return was -1.8 % over 5 days (t -3.7, 336 cases) and -6.1 % over 20 days (t -3.0, 83 cases). Yet over 20 days the slope of the forward return on the standardised past 20-day return was positive (+0.20, t 2.35, Spearman 0.23, p 0.04). The largest-drop quartile showed only -0.5 % (t -0.1), against -6.8 % (t -2.4) for the second quartile and -5.9 % for the third, so the deepest 20-day drops had already used up their selling.
- **F2:** Inside falling calm, the continuation grew with how long the coin had been in that regime. Periods 20 days old or younger showed nothing at any horizon (+0.8 % at 5 days, +2.1 % at 10, +1.2 % at 20). Periods aged 41 to 80 days showed -3.4 % over 5 days (t -2.5 day-clustered, 102 cases, 47 days), -6.6 % over 10 days (t -2.2, 49 cases) and -14.4 % over 20 days (t -4.0, 23 cases, 10 days). Periods past 80 days were weaker: -1.6 %, -3.8 % and -10.2 %, with t under 1.
- **F3:** The falling-calm continuation does not rest on one window. Leaving any one window out kept the 20-day mean excess between -6.5 % and -0.5 %, and the 5-day mean between -1.6 % and -0.2 %. It is uneven across years, though: 2018 gave -14.5 % over 20 days (t -3.7) and 2019 gave -6.8 % (t -1.6), while 2020 went the other way at +20.1 % (t 3.4, 16 cases).
- **F4:** In falling calm, the coins with the largest 5-day drop (bottom tercile) fell a further 2.9 % beyond drift over the next 5 days (t -3.1, 112 cases). The middle and top terciles fell 1.3 % (t -1.6 and -1.7).
- **F5:** The book lost on its days in a position. Its mean daily return was -5.1 bps over 1,969 coin-days, while the coin's own mean daily return on those days was +8.0 bps under a mean position of -0.63. Being short when the coins rose is what cost it.
- **F6:** Outside falling calm, the past 20-day return pointed the other way:

## Ideas
- `122-01.c1.g1_aged-calm-decline-keeps-falling` (from F2, F1, F3): In a falling, calm market, the longer the coin has stayed in that falling calm state, the more it falls over the next 20 days.
- `122-01.c1.g2_calm-decline-fresh-leg-continues` (from F4, F1): In a falling, calm market, the larger the coin's drop over its past 5 days, the more it keeps falling over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
