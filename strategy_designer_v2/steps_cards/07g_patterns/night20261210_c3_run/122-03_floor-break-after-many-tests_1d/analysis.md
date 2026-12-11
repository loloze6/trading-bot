---
line: 7.g patterns
backtest: 122-03_floor-break-after-many-tests_1d
idea tested: 122-03_floor-break-after-many-tests
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4338 USD
---
## Findings
- **F1:** Inside rising calm, the coin's distance under its 20-day high grades the next move toward the short side. On non-overlapping 10-day cases, the deepest fifth (close 18 % to 37 % under the high) gives an unusual short move of +6.54 % (t 2.32, 23 cases), and the fifth nearest the high gives -11.30 % (t -2.21). Spearman rho is -0.371 (p < 0.0001, 115 cases), and the 5-day horizon shows the same with rho -0.234 (p 0.0003, 233 cases; deepest fifth +2.40 %, nearest -6.98 %, t -2.65).
- **F2:** Measuring the same depth against the prior 10-day high, or scaling it by the coin's 20-day swing, gives the same ordering. At 10 days, rho is -0.393 for the 10-day high (p < 0.0001, 127 cases) and -0.262 for the swing-scaled depth (p 0.0047, 115 cases).
- **F3:** The short gain of the deeper 40 % of rising-calm 5-day cases is broad: it is positive on all 8 coins and positive in 5 of 6 years (2017 is -7.9 % on only 6 cases). It is positive in 62 % of cases, with a median of +1.76 %. But the graded relation inside coins points the wrong way on ADA (rho +0.45, 12 cases) and BCH (+0.18, 12 cases).
- **F4:** The tested situation itself is rare and points against the short in the shown windows. Only 16 rising-calm bars closed below their prior 20-day low, and they rose by a mean of 1.93 % over the next 5 days. This matches the verdict's unusual short move of -0.99 % (t -0.80, 65 cases).
- **F5:** The other angles stand out less than F1 once the number of angles tried is counted:

## Ideas
- No ideas: The one pattern that stands out (F1–F3: the deeper a coin sits under its recent high in a calm rise, the more it falls) is the short half of the nearness-to-high books the regime map already holds in rising calm on both sides (034-01, 034-01.b1, 035-01.b1, 058-02.b1.b2.b1.b2.b1). The brief's floor break shows no fall to build on (F4), and no other angle stands clear of chance (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
