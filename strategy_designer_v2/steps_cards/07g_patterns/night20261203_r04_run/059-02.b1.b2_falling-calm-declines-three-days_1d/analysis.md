---
line: 7.g patterns
backtest: 059-02.b1.b2_falling-calm-declines-three-days_1d
idea tested: 059-02.b1.b2_falling-calm-declines-three-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3707 USD
---
## Findings
- **F1:** In the falling calm regime, the short's 3-day excess fall grows with how long the coin has been in that regime: −0.40 % (t −0.57, 134 cases) in its first 20 days, +0.49 % (t 0.60, 106 cases) at 21–60 days and +2.89 % (t 2.12, 66 cases) at 61–120 days, on non-overlapping 3-day grids with each day's cases counted as one.
- **F2:** The same ordering by regime age holds at every horizon tested. Over 1 day the excess fall is −0.13 %, +0.14 % and +0.95 % (t 2.12, 206 cases). Over 5 days it is −0.54 %, +1.08 % and +4.40 % (t 1.67, 38 cases). Over 10 days it is −1.53 %, +2.31 % and +8.27 % (t 1.45, 18 cases).
- **F3:** Ranked by regime age, the book's best day-decile comes at a mean age of 50 days and its worst at 38 days. Both sit at the same depth: forecast −15.5 against −14.4, and 14-day return in swings −3.6 against −3.7. So depth alone does not separate the book's large gains from its large losses, and age partly does.
- **F4:** Depth below the 14-day high (the tested idea) is weak at 3 days: the deepest third gives +1.48 %, t 1.45, and the Spearman rho of forecast against excess return is −0.13, n 306. It strengthens with the horizon: the deepest third gives +2.79 % over 5 days (t 1.78, 60 cases) and +6.37 % over 10 days (t 2.11, 30 cases).
- **F5:** These patterns compete with about fifteen other angles, none of which stands out beyond chance. Those were the 1-, 3- and 14-day returns in swings, the close's place in its range, the range, volume, nearness to the 14-day low, volatility level and change, weekday (Wednesday at t 2.22 is a lone cell), coin and window. F1–F2 count only because the ordering is monotone over three age bins and repeats at four horizons. Even so, the 61–120-day bin's t of about 2.1 is modest given how many angles were looked at.
- **F6:** The excess fall in the oldest bin is about 9 times the 0.32 % cost of a trade (+2.89 % per 3-day case), whereas the tested idea's total move per case was 0.7 times that cost.

## Ideas
- `059-02.b1.b2.g1_aged-calm-decline-continues` (from F1, F2, F3, F6): In a falling, calm market, the more days a coin's close has stayed below its 200-day mean, the larger its fall over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
