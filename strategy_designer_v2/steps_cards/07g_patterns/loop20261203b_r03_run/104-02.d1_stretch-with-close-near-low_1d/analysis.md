---
line: 7.g patterns
backtest: 104-02.d1_stretch-with-close-near-low_1d
idea tested: 104-02.d1_stretch-with-close-near-low
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3463 USD
---
## Findings
- **F1:** Over the explore windows the rising agitated regime is thin: 115 of 596 non-overlapping 5-day grid cases. Their mean excess 5-day return is +0.25 % (t 0.18), so there is no general edge in the regime to build on.
- **F2:** Graded by the 3-day range over 20-day volatility, rising agitated cases show no reliable effect. The pooled slope t is 1.04 (101 cases), and across the five grid offsets it runs 1.04, 1.41, -0.42, -0.80, 0.16. The top quintile's +5.9 % excess rests on about 20 cases.
- **F3:** The tested condition, a close in the lower half of the 3-day range, does not stand out. Inside it the range's slope t is 0.92 (40 cases, mean excess -0.15 %). Closes in the upper half average +2.29 % (61 cases), but upper minus lower half flips sign across grid offsets (Welch t 0.85, 0.47, -0.93, -0.58, 0.75).
- **F4:** The other bar features were all within chance and unstable across offsets: the 3-day return scaled by volatility (slope t 1.59, 1.63, 0.22, -1.01, 1.17), the 10- and 20-day returns (t 1.41, 1.37), distance from the 20-day high (t 1.64), and the single-day range (t -0.02).
- **F5:** The book's 220 trades average +1.99 % net (t 1.87, 76 % winners, held 6.8 days), but that rests on windows. w16 gives +8.35 % mean over 89 trades and w17 gives -8.12 % over 61, matching the regime's excess by window (w16 +5.3 %, w17 -7.5 %). That is market timing by period, not the forecast.
- **F6:** By weekday, the rising agitated excess runs from Thursday +6.0 % (19 cases) to Sunday -6.5 % (20 cases). With 12 to 20 cases per day and seven groups looked at, this does not stand out from chance.

## Ideas
- No ideas: Across range width, close location, recent returns, distance from highs, volatility ratio, weekday, coin, window and grid offset, no pattern in the rising agitated long cases (115 grid cases) stood out from chance or kept its sign across grid offsets, so none supports a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
