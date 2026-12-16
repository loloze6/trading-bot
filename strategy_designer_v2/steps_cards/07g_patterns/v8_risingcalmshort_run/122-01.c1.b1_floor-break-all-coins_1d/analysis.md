---
line: 7.g patterns
backtest: 122-01.c1.b1_floor-break-all-coins_1d
idea tested: 122-01.c1.b1_floor-break-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4496 USD
---
## Findings
- **F1:** In rising calm bars, the coin's distance under its 20-day high grades what follows, but the strong end is the long one. Spearman of the distance against the short-signed 20-day excess move is -0.47 (p 0.002, 41 non-overlapping cases); at 10 days it is -0.29 (p 0.008, 84 cases) and at 5 days -0.26 (p 0.0008, 171 cases). The 10-day quintiles run from +1.7 % (deepest under the high) to -10.4 % (nearest the high). So coins at their high keep rising, which is the continuation that the rising calm long and both-side books on the map already hold (034-01, 035-01.b1, 058-02.b1…).
- **F2:** The short side of that gradient is not distinct from noise. In the half furthest under the 20-day high, the short excess is +1.0 % over 5 days (t 0.84, 49 days), +1.4 % over 10 days (t 0.61, 25 days) and +6.3 % over 20 days (t 1.08, 13 days). The 40-day-high version is no better (t 0.66 to 0.86).
- **F3:** The gradient is not stable across time or coins. At 5 days, Spearman is -0.11 in w1–w9 (p 0.54, 33 cases) against -0.24 in w10–w18 (p 0.005, 138 cases). By coin it ranges from -0.44 on XRP to +0.44 on ADA, and only BTC reaches p < 0.05 (-0.28, 76 cases).
- **F4:** Shorting rising calm bars in general earns nothing. The short-signed excess move is -0.3 % over 5 days (t -0.33, 208 cases, 119 days), -0.7 % over 10 days (t -0.35) and -2.0 % over 20 days (t -0.45, 49 cases).
- **F5:** The tested floor break is rare and its book's losses are concentrated.
- **F6:** None of the other graded situations I tried separates the short excess in rising calm at any of the three horizons:

## Ideas
- No ideas: The only pattern that stands out in rising calm (F1) is the continuation near the recent high that the map's rising calm long and both-side books already hold. Its short side (F2) cannot be told from chance and is unstable across windows and coins (F3). The floor break itself and every other angle I looked at (F4–F6) shows no short effect beyond noise, so no short idea in rising calm is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
