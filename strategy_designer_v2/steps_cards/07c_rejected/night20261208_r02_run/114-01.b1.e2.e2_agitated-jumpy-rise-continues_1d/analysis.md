---
line: 7.c no effect
backtest: 114-01.b1.e2.e2_agitated-jumpy-rise-continues_1d
idea tested: 114-01.b1.e2.e2_agitated-jumpy-rise-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4489 USD
---
## Findings
- **F1:** In agitated markets, how jumpy a coin's 28-day rise was does not grade its next 14 days. The share of the rise carried by the 3 largest up-days has a t of -1.49 (99 cases, 50 days); bounded to 0 to 1 it reads t 0.85; the number of up-days reads t -1.04. Smooth, mid and jumpy terciles earn +7.81 %, +4.15 % and +8.69 % excess, and the jumpy tercile's median is -1.14 %. This matches step 5's slope t of 0.56.
- **F2:** What the market did instead in agitated rises was a flat drift above normal, not a graded one. All three terciles by rise size beat the coin's mean 14-day return (+5.77 %, +11.56 % and +3.32 % for small, mid and large), but the rise's size has a t of -0.41. The idea's own size is an unusual move of +0.45 % (t 0.38) against a total move of +2.37 %, so the book's Sharpe of 1.09 rests mostly on the coins' normal drift.
- **F3:** On the down side of agitated markets, the brief's mirror appears. The smoother a 28-day fall (its net move as a share of its whole path), the more it keeps falling over 14 days: t 1.89 (81 cases, 37 days). Jumpy, mid and smooth falls end +3.48 %, +0.39 % and -2.04 % against the coin's mean.
- **F4:** Larger agitated falls continue and smaller ones bounce. Over the next 14 days, the small, mid and large terciles of the 28-day fall end +4.02 %, +2.68 % and -4.87 % against the coin's mean. Signed 28-day momentum in agitated markets reads t 0.72, 1.39 and 1.70 at 7, 14 and 28 days.
- **F5:** In calm markets, the brief's own claim (smooth rises continue) shows at 28 days. The more up-days a coin's 28-day rise came in, the more it rose over the next 28 days: t 2.83 (52 cases, 20 days). At 14 days it reads t 1.41 and at 7 days t 1.49.
- **F6:** The strong calm reading of the plan's own jump share at 14 days does not hold up. The unbounded share reads t 3.10, but bounded to 0 to 1 it reads t 0.11, its grid offsets give t from -1.52 to 0.59, and its terciles differ by 2 points (-4.94 % to -2.85 %).

## Ideas
- `114-01.b1.e2.e2.c1_agitated-smooth-fall-continues` (from F3, F4): In an agitated market, the larger a coin's 28-day fall and the more of its path ran the same way in small, steady down days rather than a few large drops, the more it keeps falling over the next 14 days.
- `114-01.b1.e2.e2.c2_calm-steady-rise-continues` (from F5, F6): In a calm market, the larger a coin's 28-day rise and the more of its 28 days were up days, the more it keeps rising over the next 28 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
