---
line: 7.e profitable but not proven
backtest: 126-02.e3_single-heavy-up-day-continues_1d
idea tested: 126-02.e3_single-heavy-up-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5882 USD
---
## Findings
- **F1:** The book's gain rests on one coin. ETH gives 1.64 of the 2.27 summed daily position gains in rising calm (73 days in a position). Without ETH the book on its regime days falls from 28.0 bps a day (Sharpe 2.04, 620 days) to 9.7 bps (Sharpe 0.98, 462 days). LTC (-0.16) and XMR (-0.04) lose.
- **F2:** One period and a few trades carry much of the rest. Window w4 (2017) alone gives 0.95 of the 2.27, and without it the book's Sharpe drops to 1.47 (13.1 bps a day). The top 5 of 75 trades make 504 of the 931 summed net percent, and the top 10 make 727.
- **F3:** Holding the coin explains only part of the gain. The market's own rise accounts for 0.55 of the 2.27 summed gain, so about three quarters is timing.
- **F4:** The heavier volume itself is not graded. On rising calm days the Spearman correlation of the volume ratio with the 5-day unusual move is 0.006 (p 0.94, 162 non-overlapping cases) and -0.11 at 10 days (81 cases). Up days with a ratio of 2 to 3 averaged -5.2 % over 5 days (4 cases) and -1.2 % over 3 days (17 cases).
- **F5:** What does grade the 5-day move in rising calm is the size of the day's rise, but weakly. Its Spearman correlation with the 5-day unusual move is 0.164 (p 0.037, 162 cases), and the top quintile of the 1-day return gives +5.5 % (t 1.57, 33 cases). The sign flips at 3 days (-0.10, p 0.095, 281 cases).
- **F6:** Among heavy-volume up days (ratio at least 2) in rising calm, the day's own size separates the follow-through. The smallest third of 1-day returns rises +0.8 % over 5 days and +8.2 % over 10 days (21 days). The middle and top thirds rise +6.9 % and +6.5 % over 5 days and +16.4 % and +13.1 % over 10 days (19 and 21 days).
- **F7:** Big up days that are also heavy (volume ratio at least 1.5, top third of the day's rise) average +17.7 % unusual over 5 days (t 1.43, 8 cases) and +21.3 % over 10 days (5 cases). Big up days on lighter volume average only +2.7 % over 5 days (19 cases). Big up days outside ETH average +2.4 % against -0.7 % for other days (19 and 102 cases).

## Ideas
- `126-02.e3.e1_heavy-day-move-size-continues` (from F4, F5, F6, F7): In a rising, calm market, on an up day traded on unusually heavy volume against the coin's own 30-day average, the larger that day's rise against the coin's usual daily swing over the past 30 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
