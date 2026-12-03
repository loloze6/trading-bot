---
line: 7.a not observable
backtest: 064-01.g2.c2.b1.b2_grown-volume-forty-day-fade_1d
idea tested: 064-01.g2.c2.b1.b2_grown-volume-forty-day-fade
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4780 USD
---
## Findings
- **F1:** The idea's horizon is long against the windows: a window averages 121.8 bars, so a 40-day horizon leaves at most 3 non-overlapping grid cells per coin-window (positions 0, 40 and 80, with 48, 48 and 39 cells), which gives only 135 valid grid cells over the whole explore half (5,848 bars, 16 windows).
- **F2:** The situation is rare on those cells: only 21.5 % of grid cells (29 of 135) are in rising agitated, against 24.1 % of all bars. Of those 29, only 37.9 % carry a negative forecast, because the forecast is exactly 0 on 58.3 % of regime bars (median 0). That leaves 11 cases in the explore half, 8.1 % of cells.
- **F3:** Distinct days are the binding limit, not cases. The grid is cut from each window's first row, so coins share grid days: the explore half has 44 distinct grid days, of which 18 hold any coin in the regime and 7 hold a case. The full test found 31 cases (minimum 30) but only 15 distinct days (minimum 20).
- **F4:** Too few coins ran. Of the 12 coins the idea names, only 6 have bars in the record (ADA only in w18, with 0 regime bars). Before w8 only BTC ran, and grid days averaged 3.07 coins. Grid days with 5 coins present held a case on 4 of 17 days, against 2 of 13 with one coin, so more coins per grid day turn more days into case days.
- **F5:** The cases are concentrated in time. 7 of the 11 explore-half cases fall in 2021, and 6 fall in window w17 alone. No year before 2021 gives more than 2.
- **F6:** The outcome varies widely but points the idea's way. On regime grid cells, the 11 cases returned a mean of −20.1 % over 40 days (std 30.4 %), against +13.5 % (std 37.7 %, 18 cells) on regime cells with no volume growth. BTC is the exception (+14.1 % over 3 cases). The full test's weighted mean had t 3.57 and was refused only on the day count.
- **F7:** Another bar size would not help. The idea's times are in real time, so on hourly bars the 40-day grid falls on the same 3 days per window and the regime keeps the same days. The way to more case days is more coins present on each grid day: all 19 coins in folds A and D, and the 6 partial coins in B and C.

## Ideas
- `064-01.g2.c2.b1.b2.a1_volume-fade-all-coins` (from F3, F4, F6, F7): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the more it falls over the next 40 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
