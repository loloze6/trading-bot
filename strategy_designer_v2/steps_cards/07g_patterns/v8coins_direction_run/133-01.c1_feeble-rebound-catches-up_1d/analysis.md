---
line: 7.g patterns
backtest: 133-01.c1_feeble-rebound-catches-up_1d
idea tested: 133-01.c1_feeble-rebound-catches-up
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4340 USD
---
## Findings
- **F1:** Across all regimes, two days after a sharp one-day fall (z ≤ -2 against the 20-day std), the 10-day excess return grows with the scaled move since the fall's close: slope 0.153 of a usual 10-day move per daily std, t 3.45 on 93 thinned cases (Spearman 0.31). The slope holds outside rising markets (t 3.47, 62 cases, Spearman 0.44) and is absent in rising ones (t 1.02, 31 cases, Spearman -0.00).
- **F2:** When the close two days after a sharp fall is still below the fall day's close (a rebound of less than nothing), the next 10 days run -6.9 % against the coin's drift (t -2.63 with cases of one day together, 35 cases on 28 days). Partial rebounds of 0 to 0.5 of the fall give -0.7 % (t -0.33), and rebounds of 0.5 to 1 give +1.7 % (t 0.64).
- **F3:** That failed-rebound decline lives in calm markets, at -8.8 % over 10 days (t -2.95, 23 cases on 18 days), against +4.4 % in agitated ones (5 cases) and +0.2 % for calm falls that did rebound (t 0.09, 27 cases). By trend it is strongest in falling markets, at -10.3 % (t -2.72, 16 cases), against -0.5 % in rising ones (t -0.12, 8 cases).
- **F4:** The failed-rebound decline points the same way on every coin with enough cases: LTC -6.6 % (16 cases), XMR -8.9 % (11 cases), XRP -6.0 % (5 cases). By window it is concentrated in w1-w13 (-8.9 %, t -2.87, 27 cases); w14-w18 hold only 8 cases (-0.1 %).
- **F5:** The control shows the decline needs a sharp fall first. On the non-overlapping grid, a 2-day scaled fall below -1 with no sharp fall before it gives +0.8 % over 10 days (t 0.27, 80 cases).
- **F6:** The brief's own regime does not show the theme. In rising agitated markets, 12 sharp falls were followed by +8.7 % over 10 days (t 1.76), and too few cases follow a feeble rebound there (2 below zero, 4 at 0 to 0.5) to grade anything. This matches the verdict's slope t of -1.50 on 44 cases.
- **F7:** Two other patterns are already held or not graded:

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c1.g1_calm-failed-rebound-slide` (from F1, F2, F3, F4, F5): In a calm market, after a sharp one-day fall, the further the coin's close two days later sits below that fall day's close (measured in the coin's usual daily moves), the more the coin falls over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
