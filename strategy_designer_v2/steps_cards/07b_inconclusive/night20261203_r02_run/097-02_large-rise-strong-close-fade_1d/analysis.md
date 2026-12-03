---
line: 7.b inconclusive
backtest: 097-02_large-rise-strong-close-fade_1d
idea tested: 097-02_large-rise-strong-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4125 USD
---
## Findings
- **F1:** Step 5's main measure, the short-side 2-day unusual move, is -0.17 % per case with t -0.46 over 541 cases on 361 days. In the explore half, cases built the same way show +1.45 % with t 2.25 over 112 cases. The remaining roughly 429 cases must therefore average about -0.6 %, which puts them on the opposite side. This is a mean, not a measured t. The fade appears in some coins and windows and reverses in the rest, so it does not hold across the data.
- **F2:** The grading the idea claims is absent. On the explore half's signal days, the 2-day fade by tercile of the rise against the 30-day mean range is 1.23 % (low), 2.63 % (mid) and 1.56 % (high). The correlation between the rise and the fade is 0.04. By forecast size the fade is 1.51 % at the -20 cap (60 cases), 0.59 % between -10 and -20 (35 cases) and 2.99 % above -10 (17 cases).
- **F3:** The supporting check could not run: 0 cases sat above the median forecast. The forecast's median is -20, the cap, and 54 % of cases sit at it. The test therefore never compared large rises with small ones.
- **F4:** The brief's other grading, by the close's height, is not in the data either. Among signal days, closes at the very top of the range (within 5 %) are followed by a 2-day unusual move of -0.74 % (t -0.46, 26 days). Closes near the top give +2.86 % (t 2.01, 29 days) and closes lower in the top quarter give +1.95 % (t 3.50, 83 days). The cleanest high closes fade least, the opposite of the brief.
- **F5:** Where the explore half does show a fade, it rests on a few windows. The book earned 3,092 bps in w18, 1,369 bps in w12, 1,121 bps in w13 and 1,129 bps in w7. It lost in w4, w8 and w10. The step-5-style cases average 3.06 % in w13 (23 cases) but only 0.70 % in w18 (50 cases).
- **F6:** Part of the apparent fade is the regime's own drift. All choppy calm grid days show a 2-day unusual move on the short side of +0.90 % (t 2.38, 244 cases). Choppy calm down days show +0.40 %. The fade measured on signal days is partly the regime's drift below each coin's all-window mean, not the situation's.
- **F7:** The per-case total move is -0.30 % against a trade cost of 0.34 %, so the book cannot pay. The book shows a Sharpe of -0.70 and a yearly return of -34.1 % on the regime's days.

## Ideas
- No ideas: The theme's effect is not in the data. The fade after strong up closes in choppy calm markets is positive in some windows and reverses across the full test (F1). It does not grow with the rise (F2), and it is weakest for the cleanest high closes (F4), so there is no graded effect left to amend the idea to.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
