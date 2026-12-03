---
line: 7.e profitable but not proven
backtest: 077-02.g2_choppy-calm-swing-rise-carries_1d
idea tested: 077-02.g2_choppy-calm-swing-rise-carries
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5717 USD
---
## Findings
- **F1:** On the explore half the book makes no timing gain. On the 372 days of its regime it earns 7.2 bps a day with a t of 0.68, its Sharpe of 0.68 is below holding the same coins on the same days at 0.89, and its timing part (the position times the coin's move above its normal drift) is -0.5 bps a day with a t of -0.05.
- **F2:** Over the 553 coin-days of the regime, the market's own rise accounts for all of the book's gain. The position times each coin's mean daily return gives 9.0 bps, against a total gain of 8.7 bps.
- **F3:** The gain sits in one period and one coin. Windows w13 and w14 (2020) earn +0.56 and +0.44 in summed coin-day gains while w12 and w18 lose -0.34 and -0.32. XRP alone earns 0.41 of the 0.48 total, and leaving XRP out drops the regime Sharpe to 0.40.
- **F4:** The gain rests on a few trades. Of 85 trades, the top 3 net +175 % and the top 10 net +378 %, against +255 % for all of them. The median trade is +0.41 % and 51 % of trades win.
- **F5:** The swing-scaled move predicts nothing in choppy calm at any horizon. On non-overlapping grids, its correlation with the unusual move is -0.004 at 1 day (384 cases), +0.005 at 3 days (128), -0.045 at 7 days (51) and -0.35 at 14 days (21). The largest moves (z above 2) are followed by -5.4 % at 7 days (7 cases) and -20 % at 14 days (5 cases, t -4.1), which points to reversal rather than carry.
- **F6:** The book's high gain near the top of its 20-day range is the coins' own rise, not an unusual move. Coin-days in the top 10 % of the range earn 50.6 bps with 96 % of them in a position, but their unusual move is only +2.6 bps a day. On the 7-day grid, range position against the unusual move has a correlation of 0.008 (63 cases).
- **F7:** How long the regime has lasted does not separate gains either. The 7-day unusual move against regime age has a correlation of 0.011 (63 cases), and no age bucket has a t above 0.9.

## Ideas
- No ideas: The book's gain in choppy calm comes from the coins' own rise, concentrated in 2020, XRP and a few large trades (F1–F4). The swing-scaled move, range position and regime age show no long-side effect at any horizon from 1 to 14 days (F5–F7), so no finding supports an idea the book captures.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
