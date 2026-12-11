---
line: 7.g patterns
backtest: 099-01.b1.b1_high-close-fade-all-coins_1d
idea tested: 099-01.b1.b1_high-close-fade-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3785 USD
---
## Findings
- **F1:** Where the close sits in the day's range has no direction that holds on these bars. In rising calm, on the 2-day grid from position 0, the slope of the 2-day excess return on the close location is -0.758 % per standard deviation (t -2.10, 721 cases), but on the grid shifted by one day it is +0.721 % (t +2.32, 711 cases). On 3-day grids the three offsets give t -1.69, +2.07 and -0.70; over 1 day t is +0.33 (1448 cases). The step-5 slope of t +0.92 is grid noise, not a hidden effect.
- **F2:** Even at its widest, the idea's move cannot pay for a trade. Per case over 2 days the total move is -0.01 % and the unusual move +0.33 % (t 1.38, 784 days), against a cost of 0.29 % per trade. The book shows it: Sharpe -2.04, yearly return -71.3 %, -30.9 bps a day on days in a position.
- **F3:** The close location's sign looks steady across windows (10 of 11 windows with at least 15 cases have a negative slope on the offset-0 grid), but every one of those windows has |t| < 1.7, mean t -0.95. That grid's sign reverses on the other offset (F1), so the consistency belongs to the grid, not to the market.
- **F4:** Among the 12 bar features screened on rising calm cases (2-day excess return), the strongest slopes are:
- **F5:** Weekday means of the 2-day excess return range from -1.54 % (Sunday, t -1.83, 102 cases) to +1.37 % (Friday, t 1.77, 95 cases), none above |t| 2 across seven groups. The mean excess over all rising calm cases is -0.07 % (t -0.25, 721 cases).

## Ideas
- No ideas: Across the close location (several horizons and grid offsets), range, volume, wicks, distance to highs, recent returns, streaks, weekday, window and coin, nothing gives rising calm coins a reliably lower return for a short: the brief's signal flips sign with the grid offset (F1), it is below a trade's cost (F2), and every other pattern sits near |t| 2 among 12+ angles and points long (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
