---
line: 7.b inconclusive
backtest: 107-02.e2.e1_steady-up-closes-twenty-days_1d
idea tested: 107-02.e2.e1_steady-up-closes-twenty-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4983 USD
---
## Findings
- **F1:** Inside rising calm, the 10-day share of up closes stops predicting once the size of the coin's 10-day rise (scaled by its 60-day volatility) is in the same regression; the share's own t falls to -0.18 at 5 days (231 cases, 137 days), 0.15 at 10 days (114 cases) and -0.20 at 20 days (54 cases, 32 days), while the rise's t is 1.91, 1.29 and 1.91.
- **F2:** The share and the scaled 10-day rise are strongly tied in rising calm (correlation 0.71 to 0.75), so the share's positive slope alone is mostly the rise's slope: alone it has t 1.66, 1.65 and 1.81 at 5, 10 and 20 days, which is the same side as step 5's slope t of 1.02 (148 cases).
- **F3:** Across all regimes, where there are more cases, steadiness given the rise points the wrong way: at 20 days the share's t given the rise is -2.42 against the rise's +3.86 (397 cases, 95 days); at 10 days they are -0.77 and +3.45 (812 cases).
- **F4:** The cases cannot separate the two at 20 days: all 14 rising-calm cases with a share above 0.65 sit in the higher-rise half, with a mean excess of +14.1 %, and the lower-rise half has none.
- **F5:** The 20-day slope is not stable within rising calm: by year it is -0.97 (t -1.69) in 2019 and about 0 in 2020 (t 0.05) and 2021 (t 0.02); by coin it is carried by ETH (1.10, t 1.84) more than BTC (0.16, t 0.45), on 17 cases each.

## Ideas
- No ideas: The theme's effect is not in the data. The brief itself says the theory fails if steadiness adds nothing once the size of the past rise is matched, and that is what happens: given the rise, the share of up closes has t near 0 in rising calm (F1) and -2.42 across all regimes (F3). Running the same idea on more coins would test the rise under another name (F2, F4), not how steadily the coin went up.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
