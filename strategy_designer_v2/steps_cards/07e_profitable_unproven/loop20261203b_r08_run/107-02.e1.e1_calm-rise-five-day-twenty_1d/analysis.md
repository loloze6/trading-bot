---
line: 7.e profitable but not proven
backtest: 107-02.e1.e1_calm-rise-five-day-twenty_1d
idea tested: 107-02.e1.e1_calm-rise-five-day-twenty
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4554 USD
---
## Findings
- **F1:** The book's gain in the rising calm regime comes from the market's own rise, not from timing. On 602 regime coin-days the book earned 14.0 bps a day (t 0.76). Of that, 22.2 bps was drift (a mean position of 0.79 times the coins' mean daily return of 28.6 bps), so timing was -8.2 bps. On days the book was in a position the coin returned -2.5 bps a day; on the 45 days it was flat the coin returned +46.4 bps.
- **F2:** The gain sits in a few places.
- **F3:** The 5-day rise does predict the coin's move once it is scaled by the coin's own swing. In rising calm, on non-overlapping grids with day-clustered t, the 5-day return over its 60-day daily standard deviation (r5z) predicts the excess return:
- **F4:** The recorded forecast, which is clipped at 0, gives an unstable 20-day slope: t -0.17 on the plan's grid (31 cases) but t 3.13 on the grid shifted 10 days (23 cases). Over 10 days its t is 0.75 and 1.95. Much of the information sits in the weeks it sets to 0: on the 10-day grid, a negative 5-day return was followed by -4.9 % excess (30 cases) and a positive one by +6.3 % (22 cases).
- **F5:** Steadiness adds nothing beyond the size of the rise, which goes against the brief's mechanism. In one regression on the 10-day grid (47 cases), the 5-day return keeps t 2.85 while the 10-day share of up days falls to t 0.21. Alone, the 20-day up-share has t 1.05 over 20 days (no clustering).
- **F6:** The 5-day rise effect over 10 days points the same way on every coin and year with cases.

## Ideas
- `107-02.e1.e1.e1_calm-swing-scaled-week-continues` (from F3, F4, F5, F6): In a rising, calm market, the larger a coin's rise over the last 5 days measured in units of its own usual daily swing over the past two months, the more it rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
