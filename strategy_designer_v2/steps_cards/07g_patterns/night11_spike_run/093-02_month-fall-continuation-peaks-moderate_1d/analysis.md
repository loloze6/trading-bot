---
line: 7.g patterns
backtest: 093-02_month-fall-continuation-peaks-moderate_1d
idea tested: 093-02_month-fall-continuation-peaks-moderate
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4289 USD
---
## Findings
- **F1:** The tested idea's situation shows no shape on the explore windows. Among grid cases with a negative 30-day depth (the return in the coin's usual moves), the slope of the drift-adjusted 3-day move on depth is -0.028 (t -0.29, 1134 cases, 368 days). The depth bins show no hump either: (-0.5,0] gives -0.61 % (t -0.72), (-1,-0.5] gives -1.04 % (t -1.30), (-1.5,-1] gives -1.59 % (t -1.83), and the deepest bin, at or below -1.5, rebounds +2.41 % (t 0.94, 69 cases). Continuation that peaks at a moderate depth is not visible, which matches step 5's Welch t of -0.04 and the size of +0.12 % (t 0.50).
- **F2:** The book is short only while the coins' normal 3-day drift is positive in 8 of 10 coins: DOGE +4.44 %, DOT +1.46 %, LTC +0.88 %, TRX +0.93 %. On grid bars where the book held a short, the coin's total 3-day move was +0.01 % and the drift-adjusted move -0.60 % (t -0.99, 1370 cases, 487 days). The short earned nothing before costs, and the 0.32 % cost per trade outweighs a total move of -0.16 % per case.
- **F3:** Across all depths, the slope of the drift-adjusted 3-day move on depth is +0.044 (t 1.22, 2174 cases, 565 days). It is +0.040 (t 0.69) in w1-w12 and +0.041 (t 0.87) in w13-w18. The 5-day scaled return gives a slope of +0.080 (t 1.91). This is a weak, consistent continuation in both halves of the windows, but it cannot be told from chance.
- **F4:** The largest group readings sit near t 2, among roughly 80 groupings looked at:
- **F5:** None of the other angles shows a pattern:

## Ideas
- No ideas: Over the depth, the last-day and 5-day moves, volatility, range, close position, weekday, year, trend and agitation profile, coin and window half, no pattern beyond the tested idea rises above |t| ≈ 2.1. With about 80 groupings examined, that is what chance alone gives. The two readings near that level are a choppy-trend continuation after negative depth (t -2.06, 35 days) and a rising-trend continuation (t 2.06), and the rising one is already held in the profile map, so neither supports a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
