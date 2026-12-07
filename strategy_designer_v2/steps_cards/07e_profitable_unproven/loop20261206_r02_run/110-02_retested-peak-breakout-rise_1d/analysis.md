---
line: 7.e profitable but not proven
backtest: 110-02_retested-peak-breakout-rise_1d
idea tested: 110-02_retested-peak-breakout-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4942 USD
---
## Findings
- **F1:** On the 842 days of its rising calm regime the book earns 63.0 bps a day (Sharpe 2.60, t 3.95). Of that, 33.6 bps is the market's own rise (the position held times the coin's mean daily return), so about 53 % is drift and about 29 bps a day is timing.
- **F2:** Nearly all of the in-position gain is taken right after a new closing high.
- **F3:** The book's money comes from two coins, BTC and ETH.
- **F4:** Across periods the gain is uneven. By year, 2020 sums +2.54 and 2016 +1.70, while 2021 loses −0.20. By window, w18 sums −0.44 and w13 −0.20.
- **F5:** The plan's signal is not the situation the book earns on.
- **F6:** The brief's grading by the age of the cleared peak is positive but unproven.
- **F7:** The size of the clearance grades the move only weakly: the Spearman correlation between the margin of the close above the old 90-day high and the 20-day unusual move is 0.17 (p 0.28, 44 cases).
- **F8:** Graded nearness to the 90-day high in rising calm also separates the 20-day unusual move. The closest fifth averages +14.9 % and the two farthest fifths −9.9 % and −11.0 %, with 10 to 11 grid cases per fifth. This is the "nearness to high" family the regime map already holds (034-01, 035-01.b1, 058-02), so it is not a discovery.

## Ideas
- `110-02.e1_aged-ninety-day-high-clearance` (from F2, F5, F6): In a rising, calm market, a daily close above the highest close of the past 90 days rises over the next 20 days. The longer that earlier highest close had stood before being cleared, the larger the rise.
- `110-02.e2_decisive-new-high-short-follow` (from F1, F2, F5, F7): In a rising, calm market, a daily close above the highest close of the past 90 days rises over the next 10 days. The rise is larger the further the close sits above that earlier high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
