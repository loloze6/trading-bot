---
line: 7.c no effect
backtest: 086-02_rejected-rise-share-fall_1d
idea tested: 086-02_rejected-rise-share-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3694 USD
---
## Findings
- **F1:** In falling agitated markets the coin rose rather than fell: the mean excess return over the coin's normal drift was +1.29 % over 3 days (120 non-overlapping cases), +0.43 % over 1 day (363) and +4.5 % over 10 days (37), and only 35 % to 45 % of 3-day cases ended down on every coin tested (ATOM +1.56 %, BTC +0.91 %, XMR +1.74 %, ZEC +1.50 %). The short side of the theme fought a rebound.
- **F2:** Bars that gave back part of their rise did not fall over 3 days in any quartile of the share given back. Mean excess was +1.96 %, +2.12 %, +0.18 % and +0.13 % from the lowest to the highest quartile, 28 to 29 cases each. Over 5 days the top quartile was −0.99 % with t −0.41, which cannot be told from zero.
- **F3:** The upper shadow scaled by the coin's usual range did not predict later falls in this market. Its 3-day slope was −0.012 (t −0.44, 118 cases) in falling agitated against −0.014 (t −1.59, 1759 cases) elsewhere. Its 5-day top quartile rose +5.40 % (t 3.23, 17 cases), the opposite of the brief.
- **F4:** On the explore half the share given back had a 3-day slope on excess return of −0.025 (t −1.63, 110 cases), a faint sign in the brief's direction. On all windows the plan's slope was positive (+0.00136, t +2.03, 278 case-days) and the mean short excess was −1.44 %. The gradient does not hold across the data, and it never turns into a fall.
- **F5:** The rebound varied by window and was largest after up-closing days. The 3-day excess was +4.45 % in w13 (t 2.87, 17 cases) against −0.26 % in w10 (t −0.32, 31 cases). By body quartile it went from −0.12 % for the most down-closing days to +2.56 % (t 2.08) for the most up-closing days. Every pocket that moved strongly moved up, and no condition on the brief's situation gave a negative excess with a t beyond 1 at 1, 3 or 5 days.
- **F6:** The book could not pay on the short side. The total move per case was −0.97 % against a cost of 0.31 % per trade, and the book's Sharpe was −1.03 with a yearly return of −34.1 %.

## Ideas
- No ideas: In falling agitated markets the coins tested rebounded over 1 to 10 days whatever share of the day's rise was given back or however long the upper shadow (F1 to F5). The rejected-rise share showed no consistent gradient across the data (F4), and no part of it gave a short-side fall a trader could act on, so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
