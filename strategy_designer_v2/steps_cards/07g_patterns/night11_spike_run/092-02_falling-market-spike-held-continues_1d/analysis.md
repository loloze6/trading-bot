---
line: 7.g patterns
backtest: 092-02_falling-market-spike-held-continues_1d
idea tested: 092-02_falling-market-spike-held-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4379 USD
---
## Findings
- **F1:** In a falling market (60-day return below -10 %), the return on the second day after a rise, counted from the close of the day after it and net of the coin's mean, grows with the rise's size in usual daily moves. It is +0.21 % for 1 to 1.5 moves (n 103, t 0.41), +0.84 % for 1.5 to 2 (n 46, t 0.97), +2.06 % for 2 to 3 (n 46, t 1.63) and +4.10 % above 3 (n 19, t 2.78). All rises of at least 2 moves together give +2.66 % (n 65, t 2.68; day-clustered t 2.44 on 38 days). Ordinary up days of 0 to 1 move give -0.19 % (n 732, t -1.01).
- **F2:** The tested refinement, grading by how much of the rise the next day kept, adds nothing: upper minus lower half is +0.64 % (Welch t 0.86, 261 cases). After a rise of at least 2 moves, day two is still +1.60 % when the next day fell (n 40, t 2.32), against +4.35 % when it rose (n 25, t 1.87). So it is the rise's size that grades day two, not its hold.
- **F3:** The day-two gain after a rise of at least 2 moves sits mostly in the falling agitated market, at +3.43 % (n 38, t 2.23). It is +1.56 % in falling calm (n 27, t 1.56), about +1.1 to +1.2 % with t under 1 in rising (n 113), and +0.86 % pooled in choppy (n 38, t < 1). It is positive in 5 of the 6 years with more than one case: 2018 +2.99 % (n 30), 2021 +1.99 % (n 18), 2020 +4.35 % (n 6).
- **F4:** The size per case of F1's effect clears the cost of a trade by a wide margin. Rises of 2 to 3 moves are followed by +2.06 % on day two, and rises above 3 moves by +4.10 %. Both are against a cost of 0.32 % per trade. The tested book's +0.43 % total move per case was only 1.3 times that cost.
- **F5:** In a falling market, a moderate 5-day fall of 1 to 1.5 usual moves (scaled) is followed by -1.42 % the next day (n 217, t -3.47). The raw 5-day return's second quintile gives -0.94 % (n 434, t -4.08; day-clustered t -2.62 on 194 days), in agitated (-1.07 %, t -2.80) and calm (-0.96 %, t -2.91) markets alike. Deeper falls do not continue: below -1.5 moves the next day is +0.23 % (n 184). This continuation of a falling market is close to the falling-short fades the map already holds (the 074 family), so it is not a discovery.
- **F6:** Other patterns do not stand out against the number of angles looked at, which was roughly a hundred cells.

## Ideas
- `092-02.g1_falling-agitated-spike-day-two` (from F1, F2, F3, F4): In a falling, agitated market, the larger a one-day rise is in the coin's usual daily moves, the larger the coin's rise on the second day after it, counted from the close of the day after the rise, whatever that next day did.
- `092-02.g2_falling-spike-size-day-two` (from F1, F2, F4): In a falling market, the larger a one-day rise is in the coin's usual daily moves, the larger the coin's return on the second day after it, counted from the close of the day after the rise, with the strength read from the size of the rise alone.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
