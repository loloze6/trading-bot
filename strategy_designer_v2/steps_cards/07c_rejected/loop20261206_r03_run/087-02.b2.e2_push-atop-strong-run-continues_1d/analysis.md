---
line: 7.c no effect
backtest: 087-02.b2.e2_push-atop-strong-run-continues_1d
idea tested: 087-02.b2.e2_push-atop-strong-run-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4149 USD
---
## Findings
- **F1:** The tested situation is very rare in the explore half and gives no reliable effect. On the plan's grid in rising agitated bars, both swing-scaled rises at 2 or more gave only 7 cases at 3 days (mean excess -5.33 %, t -1.23), 5 at 5 days and 2 at 10 days, so the verdict's 36 cases rest mostly on the check half.
- **F2:** The 20-day scaled run, which the tested idea uses to grade the move, does not grade the 10-day move. Its slope of 10-day excess return was +0.94 %/unit (t 0.72, 129 cases); with the 3-day push in the same regression it fell to -0.16 % (t -0.12). Its top quartile earned +1.22 % (t 0.37) against +3.44 % in the second.
- **F3:** The 3-day swing-scaled push is what grades the 10-day move in rising agitated bars. Its slope was +3.92 % of excess return per unit (t 2.15, 129 non-overlapping cases, ordinary t not clustered by day). It was +4.01 % (t 2.02) with the 20-day run held fixed. Its top quartile (push of 0.67 or more) earned +6.58 % excess (t 2.00, 32 cases), against -3.18 % in its bottom quartile.
- **F4:** The effect peaks near 10 days and is absent at 20.
- **F5:** The push effect is uneven across coins and years.
- **F6:** In rising agitated bars, non-positive 3-day pushes were followed by no rebound. At 10 days they earned -0.82 % excess (t -0.25 by day, 56 cases) and at 5 days -1.35 % (t -0.95, 119 cases), which fits the brief's note that dips do not recover more than usual.
- **F7:** The tested book's per-case total move is large against costs. It was +4.78 %, 14.7 times the 0.33 % trade cost. Cost does not limit this book; what is missing is a reliable grading, and F3 locates it in the push, not the run.

## Ideas
- `087-02.b2.e2.c1_agitated-rise-push-graded-continuation` (from F3, F2, F4, F5, F6, F7): In a rising, agitated market, a coin's 3-day rise measured against its 30-day daily swing continues over the next 10 days, and the larger that swing-scaled 3-day rise, the larger the further rise, whatever the size of the 20-day run behind it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
