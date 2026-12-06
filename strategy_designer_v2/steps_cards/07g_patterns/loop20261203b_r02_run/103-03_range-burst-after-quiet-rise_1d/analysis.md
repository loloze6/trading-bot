---
line: 7.g patterns
backtest: 103-03_range-burst-after-quiet-rise_1d
idea tested: 103-03_range-burst-after-quiet-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3859 USD
---
## Findings
- **F1:** In choppy calm on the explore half, the day's range against its prior 5 days predicts the 5-day excess return on the grid starting at offset 0 (clustered t 2.37, Spearman 0.28, 104 cases; quartile means -3.8 %, -2.7 %, +0.5 %, +0.7 %), but the other four grid offsets give t 1.38, 1.05, 0.61 and -0.26 (100 to 106 cases), and 3- and 10-day horizons give t 1.05 (174 cases) and 1.08 (51 cases). The tested idea's effect hangs on one sampling grid, which matches step 5's t of 0.97 over all windows.
- **F2:** Outside choppy calm, the same range ratio has no pull on the 5-day excess return (t 1.27, Spearman 0.05, 822 cases), and neither do the day's return, the 5- and 20-day returns, the close's place in the day's range, the volume ratio, the distance to the 20-day high or low, or the 20-day volatility (every |t| ≤ 1.22).
- **F3:** Inside choppy calm, no other bar feature beats the tested idea's own: the close's place in the day's range gives t 1.82 at offset 0 but -1.51, 0.30, -0.20 and -1.25 at the other offsets. The day's return gives t 0.62, -1.66, -0.33, -1.59 and -0.77. The 5-, 10- and 20-day returns give |t| ≤ 0.67.
- **F4:** The brief's claim that a wide down day rises is not there: on grid bars, the widest third that closed down averages -0.4 % excess over 5 days (25 cases), and the widest third that closed up averages -1.9 % (10 cases). The only clearly weak cell is narrow down days, at -7.4 % on 19 cases, too few to stand out among the dozen cells read.
- **F5:** Choppy calm is a losing place to hold these coins on the explore half: the mean 5-day excess return is -1.0 % (108 grid cases, 47 of them in w18). Window means swing from -5.7 % to +24 % on 2 to 13 cases, and the weekday means (-4.8 % to +4.0 % on 14 to 17 cases each) show no pattern beyond noise.
- **F6:** The book's result rests on a few days: the top 5 % of its 574 non-zero days carry 361 % of its summed return and the bottom 5 % carry -367 %. Its per-coin mean is between -7.1 and +8.9 bps a day (BCH -7.1, XRP +8.9). The total move per case, +0.26 %, is 0.7 times the 0.35 % cost of a trade.

## Ideas
- No ideas: Across 11 bar features, 3 horizons, 5 grid offsets, weekday, window, coin and the range-by-direction and range-by-close splits in choppy calm long, nothing stands out beyond chance; the one hint, the range ratio itself (F1), is the tested idea and fades on every other grid offset and horizon.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
