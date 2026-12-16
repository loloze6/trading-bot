---
line: 7.e profitable but not proven
backtest: 107-03.e1.e3.e2_smooth-climb-ten-day_1d
idea tested: 107-03.e1.e3.e2_smooth-climb-ten-day
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4327 USD
---
## Findings
- **F1:** Within rising calm, the book's mean daily return over 684 days in the explore windows is 39.0 bps (t 2.86), but 18.3 bps of it is the position times the coins' normal drift and only 20.7 bps is timing; the book's Sharpe on those days (2.09) is below holding the same coins on the same coin-days (2.19, mean 49.7 bps).
- **F2:** The gain is concentrated in a few places: BTC gives 2.11 of the 4.07 summed daily book return (459 of 1060 coin-days); 2020 gives 2.18 and 2016 gives 1.04; the 10 best days give 58 % of the sum; and window w4 (2017) loses -0.38 at the largest mean position (1.93).
- **F3:** On the non-overlapping rising-calm grid, the signal works as a step rather than a grade. Bars with a positive forecast beat bars with a zero forecast at every horizon up to 10 days (1 day: +0.36 % vs -0.50 %, Welch t 2.80, n 1060; 3 days: t 2.42, n 348; 5 days: +2.35 % vs -2.09 %, t 2.81, n 209; 10 days: +3.63 % vs -3.73 %, t 2.19, n 104). The linear slope's t is weaker each time (1.86, 1.63, 1.36, 1.17).
- **F4:** The effect fades with horizon and is gone at 20 days (on minus off t -0.17, n 52; zero-forecast bars +3.75 % excess). It is strongest and best measured at 1 to 5 days, not at the plan's 10 days, where the size is t 1.17 over 160 days.
- **F5:** The response saturates. The 5-10 forecast bucket has the largest excess move at every horizon (5 days: +4.55 %, n 30; 10 days: +5.68 %, n 13), and the 10+ bucket gives less (+2.15 % and +3.30 %, n 67 and 33). Much of the measured edge comes from zero-forecast bars falling below drift (20-day rise below its own past level: -2.09 % over 5 days, -3.73 % over 10 days).
- **F6:** The brief's own measure, the 20-day share of up days, shows no consistent ordering once the 20-day rise is held in terciles. The top up-share tercile gives -1.34 % in the middle rise tercile (n 5) and +8.55 % in the top one (n 16), while the low tercile gives +8.24 % (n 3). The cells are too small to support the steadiness reading.

## Ideas
- `107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day` (from F3, F4, F5): In a rising, calm market, the higher a coin's 20-day rise stands against its own past year's 20-day rises, the more it rises over the next 5 days.
- `107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day` (from F3, F4): In a rising, calm market, the more a coin's 20-day rise exceeds its own past year's typical 20-day rise, the more it rises the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
