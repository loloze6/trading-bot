---
line: 7.c no effect
backtest: 077-01.b1.b1.b2_largest-swing-scaled-rises-carry_1d
idea tested: 077-01.b1.b1.b2_largest-swing-scaled-rises-carry
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4001 USD
---
## Findings
- **F1:** In choppy calm markets the swing-scaled 14-day rise does not carry over 7 days. The Spearman correlation between the rise and the unusual 7-day move is -0.013 (p 0.93, 51 non-overlapping cases). The top fifth of rises (mean scaled rise 2.51) is followed by an unusual move of -4.0% (t -1.33, n 10). This matches step 5's +0.53% (t 0.40, 182 cases, 146 days).
- **F2:** At longer horizons the largest rises reverse. Over 14 days the correlation is -0.44 (p 0.047, n 21), and the top fifth of rises is followed by -23.5% (t -5.2, only 4 cases). Over 3 days the correlation is +0.027 (p 0.77, n 128), so the carry is not there at a shorter horizon either.
- **F3:** Over 7 days the market reverses the coin's recent move instead. Against the swing-scaled 5-day return the correlation is -0.33 (p 0.018, n 51), and against the 3-day return it is -0.33 (p 0.019). The lowest third of 5-day moves is followed by an unusual +6.6% and the highest third by -3.3% (Welch t of high minus low -1.85).
- **F4:** Over 3 days the rebound after the largest swing-scaled 5-day falls is +3.6% unusual (t 1.64, 32 cases; quartile mean scaled move -0.86). It is positive on 4 of 5 coins (BCH +2.9%, ETH +1.7%, XMR +1.5%, ZEC +16.0%; XRP -0.6%) and in every year seen (2019 +1.7%, 2020 +3.4%, 2021 +4.0%). Middling 5-day moves are followed by -2.8% (t -2.26).
- **F5:** Across all regimes the top fifth of swing-scaled 14-day rises is followed by +4.8% unusual over 7 days (t 1.85, n 87), against -1.9% for the bottom fifth. The carry the brief describes shows outside choppy calm, not inside it.
- **F6:** The book's profit in choppy calm does not come from the idea's timing:

## Ideas
- `077-01.b1.b1.b2.c1_choppy-calm-swing-scaled-dip-rebounds` (from F3, F4, F1, F2): In a choppy, calm market, a coin whose 5-day fall is large against its own daily swing over the past 30 days rises over the next 7 days, and the larger the swing-scaled fall, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
