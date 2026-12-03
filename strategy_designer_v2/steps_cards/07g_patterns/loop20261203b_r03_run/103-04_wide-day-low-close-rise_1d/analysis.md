---
line: 7.g patterns
backtest: 103-04_wide-day-low-close-rise_1d
idea tested: 103-04_wide-day-low-close-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3830 USD
---
## Findings
- **F1:** In rising agitated bars, on the 5-day grid, the range ratio (today's range over its 20-day mean) does not grade the move that follows: Spearman rho 0.09 (p 0.36, 101 cases), and its quartiles run -0.72 %, +3.54 %, +0.96 %, +1.60 % (t -0.42, 1.79, 0.21, 0.63). The widest quartile does no better than the second narrowest.
- **F2:** Width matters on neither side of the close: wide days closing low average +1.39 % (t 0.34, 28 cases) against +2.07 % for narrow low closes (t 1.05, 24 cases). Wide high closes average +1.18 % (t 0.42, 23 cases) against +0.70 % for narrow high closes (t 0.38, 26 cases). Neither the tested idea nor the brief's "either way" version shows in the bars.
- **F3:** Nearness to the 20-day high is the only variable that reached p < 0.05: rho 0.216 (p 0.03, 101 cases), top quartile +7.80 % (t 1.99), on grid offset 0. It does not survive the other four grid offsets (rho -0.08 to +0.10, p ≥ 0.30) or scaling by volatility (rho 0.10, p 0.31). Its top-minus-bottom difference is negative on ETH (-2.9 %) and in w14 and w17 (-4.0 %, -2.6 %). It also repeats ideas the map already holds in rising agitated, long (034-01 nearness to high, 103-02.d1.e2 twenty-day strength).
- **F4:** The lowest-volatility quartile (20-day sd of daily returns 2.1 % to 3.9 %) averages +2.89 % (t 2.04, 26 cases). The overall link is weak (rho -0.18, p 0.08), and this was one of about 40 quartile cells read across nine variables, so it is not beyond chance.
- **F5:** No weekday stands out among 115 cases: Thursday +6.0 % (t 1.19), Sunday -6.5 % (t -1.42), all |t| < 1.5. Years 2020 and 2021 are both near zero (-0.13 %, t -0.07; +0.41 %, t 0.22).
- **F6:** The book's held coin-bars in the regime earn +0.147 % per bar (sd 3.98 %, 292 coin-bars, t ≈ 0.63), so it has no gain the bars can tell from zero. The whole regime grid averages +0.25 % unusual over 5 days (t 0.18, 115 cases).

## Ideas
- No ideas: Across range width, close location, 1-, 5- and 20-day returns, distance to the 20-day high and low, volatility, volume, weekday, year and coin, nothing stood out after counting how many angles I looked at. The only p < 0.05 pattern (nearness to the 20-day high, F3) disappears on the other grid offsets and is already held in this regime, so the brief's wide-day effect is not in this data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
