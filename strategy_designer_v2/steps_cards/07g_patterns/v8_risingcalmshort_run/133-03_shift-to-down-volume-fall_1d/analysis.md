---
line: 7.g patterns
backtest: 133-03_shift-to-down-volume-fall_1d
idea tested: 133-03_shift-to-down-volume-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4232 USD
---
## Findings
- **F1:** The tested shift of volume onto down days does not order the next moves in rising calm bars. Its slope on the coin's excess return has t -0.81 over 1 day, -1.58 over 2 days and -1.68 over 3 days. Its top quintile over 2 days has mean excess 0.00 % (t 0.00), against +0.37 % (t 0.66) in its bottom quintile. The book's own forecast quintiles run from t -0.14 to +0.80, with no grading in the short's favour.
- **F2:** The book's short bars lose most on its longest-held coin. BTCUSD's mean gain per short bar is -0.354 % over 232 bars, and ZECUSD's is -0.371 % over 57. The rising calm regime carries a normal drift of -0.28 % per 2 days against the short. So the book's Sharpe of -0.90 and yearly return of -29 % come from shorting a coin that drifts up, not from a reversed signal (unusual move -0.02 %, t -0.07).
- **F3:** The level of the 5-day down-volume share, not its shift, has a negative slope on the 3-day excess return (t -2.00). Its top quintile is followed by -2.03 % (t -2.62). But the same quintile gives t -0.72 over 2 days and t 0.23 over 1 day.
- **F4:** A higher close in the day's range comes before a lower 2-day excess return (slope t -2.33; top quintile -1.04 %, t -1.33). The slope disappears over 1 day (t -0.37) and over 3 days (t -0.35).
- **F5:** A larger standardised up-move on the bar comes before a lower 3-day excess return (slope t -2.19; top quintile -1.43 %, t -1.64). The top decile of up-moves gives +0.54 % over 1 day (t 0.66) and -1.11 % over 3 days (t -1.04, 28 cases).
- **F6:** The weekday is the only angle with a single cell above t 2, and it points to the long side. Rising calm days entered on Friday gain +1.16 % excess the next day (t 2.51, 148 days). Monday is the weakest day for a short (-1.15 %, t -1.86, 149 days), and it falls in both window groups (-1.31 % in w1–w12, -1.07 % in w13–w18).

## Ideas
- No ideas: Over about 150 slices (20 bar features × 1-, 2- and 3-day horizons × quintiles and slopes, plus weekday, coin and window), no short-side pattern in rising calm bars stands out from chance. The best t values (-2.0 to -2.6 in F3 to F5) each hold at one horizon only and vanish at the next. The idea's measured move is -0.02 % per 2 days against a 0.30 % trade cost and a -0.28 % drift against the short, so no follow-up on this sample would pay.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
