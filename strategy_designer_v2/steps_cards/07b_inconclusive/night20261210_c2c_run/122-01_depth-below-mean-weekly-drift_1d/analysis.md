---
line: 7.b inconclusive
backtest: 122-01_depth-below-mean-weekly-drift_1d
idea tested: 122-01_depth-below-mean-weekly-drift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3500 USD
---
## Findings
- **F1:** The test's result is near zero and leans the wrong way for a short. Step 5's slope has t 1.11 over 365 cases, its supporting check fails (mean excess 7-day return × short sign = −0.83 %), and the idea's size is an unusual move of −0.12 % per case (t −0.11, 138 days, strength −0.016). The coins did not fall more than usual after the signal, and on average they rose.
- **F2:** On the explore half, the 53 non-overlapping in-regime falling agitated cases rose over every horizon past 3 days, not fell. Excess return was +3.6 % over 7 days (t 2.29), +6.9 % over 14 days (t 2.92) and +10.8 % over 21 days (t 3.68), and the total 7-day move was +5.5 % (t 3.46).
- **F3:** The brief's own falsifying condition is met. The next day rose +1.5 % (t 3.15), so the predicted one-day bounce is there, but days 2 to 7 then rose a further +4.0 % (t 2.54). The coin ended higher several days later than one day later, not lower.
- **F4:** Deeper closes below the 200-day mean were not followed by larger falls. The deepest forecast quartile had a 7-day excess of +0.5 % (t 0.27, 14 cases) and +1.1 % over 14 days (t 0.35). The middle quartiles rose most, at +7.1 % (t 2.02) and +4.8 % (t 1.63).
- **F5:** No part of the data shows a decline a short could take:

## Ideas
- No ideas: The theme's effect is not in the data. In a falling agitated market the coins rose over the following week rather than kept falling (F2, F3), no depth, coin, window or recent-move subset shows a decline that can be told from zero (F4, F5), and the tested idea's size is zero (F1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
