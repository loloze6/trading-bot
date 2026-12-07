---
line: 7.g patterns
backtest: 110-01_fast-recovery-speed-rise_1d
idea tested: 110-01_fast-recovery-speed-rise
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3883 USD
---
## Findings
- **F1:** In the rising agitated regime, on non-overlapping 5-day cells, the unusual 5-day move averaged +0.03 % (t 0.04, 358 cases), against −0.01 % outside the regime, so the brief's regime carries no move of its own for a long book to start from.
- **F2:** The brief's own situation shows no effect. After a sharp fall (a day of at least 2 usual moves down within the last 10 days) that the close had regained, the unusual move was +1.94 % over 2 days (t 1.03, 24 cases), +1.09 % over 5 days (t 0.17, 12 cases) and −5.13 % over 10 days (t −0.77, 7 cases). Falls not regained gave +0.22 % (98 cases), −0.44 % (32 cases) and −2.41 % (14 cases) at the same horizons, so neither the recovery nor its absence can be told from 0 at any horizon.
- **F3:** The speed of the recovery does not grade the move. The Spearman correlation of days since the fall with the next move among regained falls is −0.12 at 2 days and −0.20 at 5 days, then reverses to +0.53 at 10 days (7 cases). How far the close stands above the level before the fall gives −0.08 (p 0.39), −0.20 (p 0.19) and −0.14 (p 0.56), so neither speed nor completeness shows the grading the brief predicts.
- **F4:** The step 5 test agrees and is too thin to decide. It found only 28 cases on 27 distinct days, an unusual move of +1.82 % with t 0.80, and the book held a position on just 4 % of the regime's days, with a Sharpe of −0.07 and a Calmar of −0.08.
- **F5:** Nearness to the 20-day high is the only angle with a strong reading, and it is already held:
- **F6:** A wide day relative to the coin's usual move was followed by weaker 5-day moves (Spearman −0.14, p 0.019, 281 cases; lowest tercile +1.31 %, highest −0.64 %, t −0.42). The reading is −0.04 (p 0.26) at 2 days and −0.13 (p 0.16) at 10 days, and it was one of about 40 tables read, so it does not stand out from chance.
- **F7:** The other angles read in the regime show nothing:

## Ideas
- No ideas: The theme's effect is not in the data. A quick, complete recovery of a sharp fall in a rising agitated market is followed by no move distinguishable from 0 at 2, 5 or 10 days, and its speed does not grade the move (F2–F4). The only clear pattern, nearness to the 20-day high (F5), is already held on the map in this regime, and the wide-day reading (F6) does not stand out from chance after about 40 tables.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
