---
line: 7.g patterns
backtest: 103-01.g2.d1_wide-cluster-lift-after-gains_1d
idea tested: 103-01.g2.d1_wide-cluster-lift-after-gains
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4220 USD
---
## Findings
- **F1:** On the choppy calm grid (3-day non-overlapping, 146 cases with history), the size of the coin's 5-day move in either direction, scaled by its 20-day daily standard deviation times √5, predicts the next 3-day excess return better than any other measure tried: Spearman rho 0.29 (p 0.0005), OLS t 3.39. Its quartiles step from −3.83 % (t −3.06) to −2.46 % to +2.16 % to +2.45 %.
- **F2:** When the 3-day range widening (the tested idea's measure, alone rho 0.16, p 0.047, OLS t 2.31) and the scaled 5-day move size enter one regression, the move size keeps t 2.60 and the range widening falls to t 0.93. The disturbance that carries the next days' rise is the coin's displacement, not its daily range.
- **F3:** The direction of the 5-day move does not carry it. The signed scaled 5-day move has rho −0.007 (p 0.94). Above-median move sizes are followed by +4.92 % after falls (26 cases) and +0.86 % after rises (47). Below-median sizes are followed by −2.50 % (42) and −4.05 % (31).
- **F4:** The split between above- and below-median move size points the same way in all 5 coins:
- **F5:** The same split points the same way in all 4 years:
- **F6:** At a 5-day horizon the move-size effect is weaker but on the same side: rho 0.21 (p 0.052, 88 cases), top quartile +2.44 % against about −2.5 % to −3.2 % for the two lowest. The effect lives mostly in the first 3 days.
- **F7:** In the choppy calm grid as a whole, the 3-day excess return is about zero (−0.31 %, t −0.46, 183 cases), and 80 of the 183 cases fall in window w18 (mean −1.77 %). The quiet stretches that follow small moves pull this mean down, which matches the brief's "sleepy drift lower".

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `103-01.g2.d1.g1_calm-chop-displacement-lift` (from F1, F2, F3, F4, F5, F6, F7): In a choppy, calm market, the larger the coin's 5-day move in either direction against its usual daily swing over the past 20 days, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
