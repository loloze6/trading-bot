---
line: 7.c no effect
backtest: 047-01.g1_agitated-wide-up-day-next-day-fade_1d
idea tested: 047-01.g1_agitated-wide-up-day-next-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5847 USD
---
## Findings
- **F1:** In falling agitated markets, up days were followed by a further rise, not a fall: the next day was +0.20 % above drift (t 0.75, 205 days, 54 % positive), and the book's own position times the next day's move averaged -11 bps (t -0.94, 197 held bars), in line with step 5's unusual move of +0.09 % (t 0.35).
- **F2:** Next-day moves after up days were U-shaped in the day's range multiple, not graded toward a fall: the narrowest fifth gained +1.31 % (t 1.94) and the widest fifth gained +1.08 % (t 1.91). On a 2-day grid these were +3.94 % (t 3.00) and +2.90 % (t 3.28). The middle fifths sat between -0.55 % and +0.06 %.
- **F3:** What the market did instead was drift upward on every kind of day in this regime: all 363 falling agitated days were followed by a raw next-day gain of +0.69 % (t 3.19) and +0.43 % above drift (t 1.96). Down days were followed by +0.71 % (t 2.00), and the largest-fall decile (mean -6.7 %) by +1.43 % (t 1.96).
- **F4:** The two-way size fade the brief describes is absent. The correlation between a day's return and the next day's drift-adjusted return is -0.06 on 364 regime days. The largest-rise decile (mean +8.4 %) was followed by +0.45 % (t 0.75), not a fall. Splitting up days into big and small moves gave +0.31 % (t 0.71) against +0.10 % (t 0.24).
- **F5:** Where the range was wide, closing in the upper or lower half of the range did not change this: wide up days were followed by +0.10 % (t 0.23, 80 days) and -0.27 % (t -0.32, 16 days). Across all 62 days with wide up days, the day-clustered next-day move was +0.04 % (t 0.08).
- **F6:** The only pocket that fell was up days coming after the deepest 10-day decline (lowest quartile, mean 10-day return -9.9 %). It is not robust:
- **F7:** Up-day results split by window had no consistent short side: only w10 was negative (-0.57 %, t -1.14, 46 days), while w13 was +0.71 % (t 1.53) and w17 +0.33 % (t 0.83, 106 days).
- **F8:** The cost of a trade is out of reach of the tested idea's size. The total move per case (-0.02 %) is -0.1 times the 0.31 % cost of a trade, and the unusual move (+0.09 %) is 0.3 times it. No regrading of the same signal can cover the cost when the sign is wrong.

## Ideas
- No ideas: In falling agitated markets the coins rose the next day after up days and down days alike, and after the widest up days most of all (F1–F4), and the one short pocket is ungraded, flips sign within three days and rests on a single window (F6, F7), so the theme's effect is not in the data for the short side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
