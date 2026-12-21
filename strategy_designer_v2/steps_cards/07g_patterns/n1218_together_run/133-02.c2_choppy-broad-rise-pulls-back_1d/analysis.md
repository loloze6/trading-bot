---
line: 7.g patterns
backtest: 133-02.c2_choppy-broad-rise-pulls-back_1d
idea tested: 133-02.c2_choppy-broad-rise-pulls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4197 USD
---
## Findings
- **F1:** The tested idea's setting shows no reliable fade. Coins in a choppy market that rose over 3 days while more than 75 % of the other coins also rose gave back only 2.8 % against their drift over the next 5 days (t -1.90 against continuation, 62 cases, 30 days). That is weaker than the 2 needed, and the step-5 measure on every signal was -0.02 % (t -0.04, 845 cases).
- **F2:** The brief's contrast does not show across breadth. On non-overlapping 5-day cases in all regimes, continuation of the coin's own 3-day move after the move was +1.3 % when more than 75 % of the other coins moved with it (t 1.65, 657 cases). When 25 % or fewer moved with it, continuation was -1.1 % (t -0.90, 107 cases). Broad moves continued slightly more than lone ones, the opposite of the brief, and neither can be told from 0.
- **F3:** A regression of the 5-day unusual move on the coin's own 3-day move apart from the market and on the market's mean 3-day move found nothing in any trend. In choppy markets the coin's own part had t 0.86 and the market part t -1.39 (274 cases). On all cases the two had t 0.71 and t 0.46 (1070 cases).
- **F4:** The strongest cell was a broad 3-day fall in a calm market. It continued 4.0 % against the drift over 5 days (t 2.68 with cases summed per day; 105 cases, 49 days). This was one of about 60 cells read across trend, agitation, sign, breadth, year, weekday and volatility level, so it does not stand out from what chance gives over that many looks.
- **F5:** Broad rises in a rising market continued 7.7 % over 5 days (t 1.53; 102 cases, 43 days). The gain rose from 2.7 % to 4.8 % to 9.0 % with the size of the coin's own move (terciles, t 1.06, 1.95, 1.32), and 2.9 % of the 3.5 % mean in 2017 to 2021 came from 2021 (t 1.78). This is already held by the map's rising-market continuation books (for example 133-02.g2.g1, "rising crowd burst rise continues"), and none of its t values reach 2.
- **F6:** No calendar or volatility pattern stood out. Unusual 5-day moves by weekday ranged from -2.9 % (t -1.69) to +4.7 % (t 0.99). Large 3-day moves by volatility tercile had at most 18 cases per cell.
- **F7:** The book earned +0.06 % on its active coin-days against +0.31 % for the coin on the same days (1248 coin-days, 45 % of them up). A short book in choppy markets paid the coins' rise without any timing gain, which is the -0.70 % per-case drift against it, set against a 0.33 % cost per trade.

## Ideas
- No ideas: Across about 60 cuts of the bars and the book, no pattern stood out beyond what chance gives over that many looks. The best was F4 at t 2.68, the brief's contrast did not appear (F2, F3), and the one graded continuation in rising markets (F5) repeats books the map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
