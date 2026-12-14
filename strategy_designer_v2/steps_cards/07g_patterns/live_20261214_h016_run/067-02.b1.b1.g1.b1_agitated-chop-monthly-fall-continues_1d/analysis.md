---
line: 7.g patterns
backtest: 067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues_1d
idea tested: 067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3877 USD
---
## Findings
- **F1:** In the choppy agitated regime, on a non-overlapping 7-day grid, the past 30-day return ranks with the next 7-day excess return the momentum way (Spearman rho 0.28, p 0.025, 65 cases). The sign holds on all 7 grid offsets (rho 0.12 to 0.33; three with p < 0.05) and in both halves of the windows (w1-9 rho 0.13 on 17 cases; w10-18 rho 0.34 on 48 cases). Among the 11 bar features checked, it is the only one with p < 0.05.
- **F2:** That momentum comes from the rising months, not from the falling ones the tested short idea trades. By ret30 quartile the next-7-day excess return is -1.3 %, -4.5 %, +8.8 % and +7.0 % (about 16 cases each), so it is a split by the month's sign, not a grading by its size. After a rising month the short-side excess return is -6.8 % to -8.4 % on every grid offset.
- **F3:** After a falling month, the short side earns a small and uncertain excess return: 0.2 % to 2.6 % across the 7 grid offsets, and +1.9 % on the main grid with t 0.70 over 28 independent days. In 2021 it went the wrong way (-4.3 % on 16 cases, mean short-side return +4.3 %... reversed: the coin beat its drift).
- **F4:** Inside falling months, a deeper fall is not followed by a larger fall, against the idea's grading. The deepest ret30 quartile gives a short-side excess return of +1.3 % against +4.5 % for the milder one. The rank correlation of depth with the short-side return moves between -0.26 and +0.09 across offsets. Step 5's deeper-minus-shallower check gave -4.1 %.
- **F5:** The book's short coin-days split into thirds by ret30 tell the same story. The two falling-month thirds earn a short-side excess return of +2.1 % and +2.8 % per 7 days. The third that is near flat or rising (ret30 +2.5 %) loses 2.7 %. No other angle stood out on the short side: weekday, 1-, 3-, 7-, 14- and 60-day returns, volatility, day range, close position, distance to the 20- and 30-day highs and lows, volume ratio and vol-scaled ret30 all had p > 0.08 or tiny counts.

## Ideas
- No ideas: In choppy agitated markets, the only pattern that stands out (F1, F2) is that a rising month keeps rising, which is a long bet outside this research's short side. Every short-side angle I looked at, including the depth of a falling month, stayed within chance (F3 to F5, t under 1 over 28 to 118 days).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
