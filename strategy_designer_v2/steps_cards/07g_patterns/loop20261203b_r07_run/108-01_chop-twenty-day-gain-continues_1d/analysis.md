---
line: 7.g patterns
backtest: 108-01_chop-twenty-day-gain-continues_1d
idea tested: 108-01_chop-twenty-day-gain-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5333 USD
---
## Findings
- **F1:** The tested 20-day gain's effect grows with the horizon in choppy agitated bars. Its Spearman correlation with the drift-removed forward return is 0.007 over 1 day (589 cases), 0.12 over 5 days (about 114 cases, mean over the 5 grid offsets) and 0.32 over 10 days (56 cases). At 10 days the top tercile of the gain shows +7.25 % unusual move (t 1.45) against -6.81 % for the bottom tercile (t -1.94), Welch t 2.34.
- **F2:** Over the tested 5 days the effect is too weak to use. The top-against-bottom tercile Welch t of the 20-day gain ranges from 0.88 to 2.20 across the 5 grid offsets (mean 1.57), and the idea's size is -0.26 % of unusual move per case (t -0.27, 136 days). That is smaller than the 0.30 % a trade costs.
- **F3:** Nearness to the 30-day high points the same way as the gain, and also more strongly at 10 days. Its Spearman correlation is 0.12 at 5 days (Welch high-against-low 1.06 to 1.88 across offsets) and 0.32 at 10 days (Welch 1.74, 52 cases).
- **F4:** The book's gain sits on a handful of days. Its summed daily returns are 1.54, and the 5 best days give 1.47 of that out of 402 days with a non-zero return. One day returned more than 20 % (the largest +99 %), so its Sharpe of 0.90 rests on very few moves.
- **F5:** The strongest pattern in these bars is a close near the day's low followed by a rise, but the map already holds it. Low-close bars beat high-close bars at 1 day (Welch -2.66, 659 cases), at 5 days (-1.58 on average, down to -4.38 on one offset) and at 10 days (-2.46). This is the choppy agitated, long "low close rebound" family (077-01, 077-03.d1, 076-02.b1), so it is not a discovery.
- **F6:** No other angle stood out above chance across the 18 explore windows. These included volume against its 20-day mean, the 1-, 5- and 60-day returns, the swing level and its ratio, the day's width, the distance to the 200-day mean, weekday and year. Every tercile t was under 2, with 7 to 24 cases per weekday.

## Ideas
- `108-01.g1_chop-strength-ten-day-carry` (from F1, F2, F3): In a choppy, agitated market, a coin with a larger 20-day gain and a close nearer its 30-day high keeps rising over the next 10 days, and the larger that gain, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
