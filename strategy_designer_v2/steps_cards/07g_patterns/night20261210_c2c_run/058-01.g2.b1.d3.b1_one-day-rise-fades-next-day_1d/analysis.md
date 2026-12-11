---
line: 7.g patterns
backtest: 058-01.g2.b1.d3.b1_one-day-rise-fades-next-day_1d
idea tested: 058-01.g2.b1.d3.b1_one-day-rise-fades-next-day
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3708 USD
---
## Findings
- **F1:** In falling agitated markets the coin's next day ran above its normal drift rather than below it. The mean excess was +0.43 % with t 1.96 over 363 bars, and 54.0 % of next days were above drift. Every coin and 4 of 5 windows were positive: ATOM +0.51 %, BTC +0.28 %, XMR +0.43 %, ZEC +0.73 %; w10 was the only negative window at -0.22 %. This is the opposite side from the brief's short.
- **F2:** Over 5 days the same lean shows. On non-overlapping samples, falling agitated was the only regime with a clear excess: +2.25 % with t 2.03 over 72 cases. Every other regime sat between -0.89 % and +0.53 %, with |t| at or below 1.18.
- **F3:** The tested signal does not lead to a fade. Sorted into quintiles of the one-day rise scaled by its 30-day swing, the highest quintile was followed by a next-day excess of +0.61 % (t 1.38), not a fall. The rank correlation over 333 cases was -0.011. Over 3, 5 and 10 days the highest quintile was also positive: +2.08 %, +4.13 % and +2.54 %.
- **F4:** The book lost most where it was shortest. Its mean next-day gain was -7.6, -44.4 and -62.5 bps in the third, fourth and fifth quintiles of the scaled rise. Shorting larger rises cost more.
- **F5:** The brief's own situation does not fade either. Past rises scaled by swing over 3, 5 and 10 days (z3, z5, z10) had rank correlations between -0.22 and +0.13 with the excess over the next 1, 3, 5 and 10 days. The top groups were positive wherever their t passed 2: z10 top quintile +5.51 % over 5 days (t 2.86), z5 top tercile +2.73 % over 3 days (t 2.52).
- **F6:** None of the other bar shapes gave a usable short signal. I checked close location, upper wick (all days and up days only), a close far from the day's high, range, volume (all days and up days), distance from the 10-day high, distance from the 20-day high and weekday. No rank correlation had p below 0.11. The only tercile with |t| above 3 were negative-side readings of the up-day signals over 5 days, on about 12 cases each: wick-heavy up days were followed by +8.53 % (t 6.08), up days closing far from their high by +5.26 % (t 3.42), and up days with low volume by +5.35 % (t 3.21). All three point up, not down. The weakest weekday was Wednesday at -0.49 % on 54 days, which is within noise.

## Ideas
- No ideas: Across the forecast, the book's positions, multi-day rises, bar shape, volume, drawdown, weekday and regime, nothing points to a short edge in falling agitated markets. Every result that stood out points the other way, a continued rise above drift (F1–F5), so no idea fits this research's short-only side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
