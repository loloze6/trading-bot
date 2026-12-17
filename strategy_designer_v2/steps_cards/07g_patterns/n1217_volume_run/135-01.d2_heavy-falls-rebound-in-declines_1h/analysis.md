---
line: 7.g patterns
backtest: 135-01.d2_heavy-falls-rebound-in-declines_1h
idea tested: 135-01.d2_heavy-falls-rebound-in-declines
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4332 USD
---
## Findings
- **F1:** The tested idea's grading does not survive inside its own regime on the 48-hour grid: among falling agitated falls, the slope of the next-48-hour excess return on the fall-times-volume product is 0.0027 (t 0.69, 72 cases) on the grid from offset 0 and -0.0003 (t -0.23, 72 cases) on the grid shifted by 24 hours. Volume alone gives 0.0137 (t 0.69) and -0.0055 (t -0.85).
- **F2:** Among falling agitated falls, volume relative to the usual day does not rise steadily from quartile to quartile. The mean excess returns across the four volume quartiles are +3.31 % (t 2.34), +0.09 % (t 0.06), +3.43 % (t 2.34) and +1.86 % (t 0.93), 18 cases each. The forecast quartiles are just as uneven: +2.75 %, +1.10 %, +0.01 % and +3.98 %.
- **F3:** Hourly volume concentration gives no direction across both grids. In falling agitated falls its top quartile gives +4.99 % (t 3.76, 18 cases) on offset 0. Its rank slope over all agitated falls is -0.008 (t -0.47) on offset 0 and -0.002 (t -0.06) on offset 24. On offset 24 the quartiles read -0.07 %, +2.26 %, -0.60 % and +0.03 %. This agrees with the brief's claim that shape adds nothing, but it gives no pattern.
- **F4:** Moderate falls of 1 to 2 usual daily swings rebound in several regimes:
- **F5:** Across all regimes, the slope on fall depth is 0.0041 (t 1.24, 979 cases) on offset 0 and 0.0096 (t 2.26, 984 cases) on offset 24. A t that changes this much with a 24-hour shift of the grid shows how unstable these cases are.
- **F6:** The single standouts do not hold up as findings:
- **F7:** The book mostly follows the coin on its days in a position. In window w17, which carries the most days (121), it earned 0.47 % a day against the coin's 0.52 %. In w13 it earned 0.22 % against 1.12 %. This matches its Sharpe minus holding's Sharpe of -0.016.

## Ideas
- No ideas: Over forecast, volume, concentration, regime, depth, hour, weekday, year and window, no pattern held across both grid offsets and both years with a t that stands out from the roughly 100 cells examined. The only repeated shape is the moderate-fall rebound in agitated markets, and it is already held by the falling-agitated and choppy-agitated long rebound strategies on the map.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
