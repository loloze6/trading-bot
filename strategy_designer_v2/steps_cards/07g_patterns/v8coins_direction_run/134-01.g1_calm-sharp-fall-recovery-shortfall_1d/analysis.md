---
line: 7.g patterns
backtest: 134-01.g1_calm-sharp-fall-recovery-shortfall_1d
idea tested: 134-01.g1_calm-sharp-fall-recovery-shortfall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4145 USD
---
## Findings
- **F1:** In a calm market, after a 1-day fall of at least 2 usual daily moves, the coin's 10-day return 2 days later depends on how far it has recovered. Measured against its normal drift, a recovery of more than 1 usual move is followed by +0.9 % (t 0.31, 16 cases, 11 days). A close below the fall day's close is followed by -6.7 % (t -2.23, 10 cases) when the slide is past -1 usual move, and by -12.6 % (t -1.98, 9 cases) when it is between -1 and 0. Taken case by case, the Spearman correlation between the raw 2-day recovery (in usual moves) and the excess 10-day return is 0.39 (p 0.009, 43 cases, 28 days).
- **F2:** Step 5 used a forecast standardised against its own past 60 values, and its rank correlation was only 0.07. The raw 2-day recovery in usual daily moves grades the later fall far better (0.39 in F1).
- **F3:** Among calm sharp-fall cases that had not recovered two days later, the later fall sits in falling calm. There the coin returned -12.9 % against its drift over 10 days (t -2.97, 13 cases, 10 days, 85 % below drift). In choppy calm it returned -3.2 % (t -0.69, 3 cases), and in rising calm -0.9 % (t -0.56, 3 cases).
- **F4:** The decline is not specific to sharp falls, which contradicts the brief's claim. In calm markets, a 2-day slide of at least 1.5 usual moves with no sharp fall before it was also followed by -4.0 % against drift (t -2.89, 92 cases, 64 days). In agitated markets the same slide was followed by +2.5 % (t 0.78, 52 cases).
- **F5:** On a non-overlapping 10-day grid of all calm bars, the coin's recent 2-, 5- or 10-day return does not rank its next 10 days. The Spearman correlation lies between -0.08 and +0.10, every p above 0.3, in choppy, falling and rising calm alike.
- **F6:** Calm grid bars with a 5-day fall split by whether a sharp fall sits in the last 5 days. With a sharp fall they returned -7.5 % against drift over the next 10 days (t -2.42, 28 cases, 15 days). Without one they returned -2.2 % (t -1.09, 91 cases).
- **F7:** Other angles showed nothing that stands out after this many looks:

## Ideas
- `134-01.g1.g1_calm-downtrend-failed-rebound-slide` (from F1, F2, F3, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves, from a strong rebound down to a further slide), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
