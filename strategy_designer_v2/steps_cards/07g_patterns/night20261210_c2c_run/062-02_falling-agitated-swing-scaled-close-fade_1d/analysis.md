---
line: 7.g patterns
backtest: 062-02_falling-agitated-swing-scaled-close-fade_1d
idea tested: 062-02_falling-agitated-swing-scaled-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2455 USD
---
## Findings
- **F1:** In the explore half there are only 364 falling-agitated coin-days (BTC 169, XMR 80, ZEC 63, ATOM 52), and next-day short excess returns are negative in almost every grouping (for example close-in-range quintiles at 1 day: -0.51 %, -0.92 %, +0.10 %, -0.30 %, -0.50 %). In this regime the coins rose more than their usual drift, so a short side starts behind.
- **F2:** Where the close sat in the day's range says nothing about the next day or the next several days: Spearman rho with the short excess is +0.037 at 1 day (n 363, p 0.49), -0.056 at 3 days (n 120), -0.176 at 5 days (n 72, p 0.14). This agrees with step 5's no effect (t 0.33, size 0.013 of a usual move).
- **F3:** The day's width against its 20-day swing is not graded either: rho is +0.008 at 1 day (n 333, p 0.88). Both its narrowest and its widest quintile were followed by rises: short excess -1.72 % (t -2.06) and -1.39 % (t -1.97) at 1 day.
- **F4:** The other situations I checked show no short-side gain that stands out from chance, at 1 to 10 days: the 1-day, 5-day and 20-day returns in swing units, the gap, the volume surprise, the 20-day against 90-day swing ratio, and the weekday. Each has its best quintile or day at |t| ≤ 2.5 over about 36 groupings, with negative short excess dominating.
- **F5:** The one ordered pattern is the 60-day drawdown, and it points long, not short. Coins closer to their 60-day high rose more afterwards: rho -0.249 at 3 days (n 79, p 0.027) and -0.324 at 5 days (n 48, p 0.024). The quintile nearest the high had short excess -4.40 % over 3 days (t -2.59). The deepest-drawdown quintile showed only +1.14 % (t 0.56) on the short side.

## Ideas
- No ideas: Across the close-in-range, width, recent returns, gap, volume, swing-ratio, drawdown and weekday angles, at 1 to 10 days, nothing in the 364 falling-agitated coin-days pays a short position beyond chance. The one ordered pattern (F5) bets on a rise, which is outside this research's short-only side. The idea's measured size (0.013 of a usual move) sits far below the 0.31 % cost of a trade, and no angle found a larger short-side move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
