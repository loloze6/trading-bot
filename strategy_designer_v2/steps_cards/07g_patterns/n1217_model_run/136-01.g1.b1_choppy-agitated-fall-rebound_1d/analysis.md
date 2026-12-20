---
line: 7.g patterns
backtest: 136-01.g1.b1_choppy-agitated-fall-rebound_1d
idea tested: 136-01.g1.b1_choppy-agitated-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4577 USD
---
## Findings
- **F1:** In choppy agitated bars, the 2-day unusual move after a fall of 1 to 2 of the 20-day swing was +6.50 % (t 2.60 with each day's cases taken together, 26 cases on 21 days), while milder falls of 0.3 to 1 swing were followed by -0.11 % (t -0.08, 68 cases) and flat days by +0.10 % (84 cases). The rebound is therefore concentrated in the large falls. The rank correlation of the day's scaled move with the next 2 days' unusual move is -0.138 there (p 0.019, 291 cases).
- **F2:** The book's gain sits in its strongest signals. Days in a position in the top forecast quartile returned +1.47 % on average (t 2.70, 103 days), against +0.29 %, +0.29 % and -0.04 % in the other three quartiles. The 10 best days add up to +127 points of the book's +207 summed points (411 days), and those days followed falls averaging -1.12 swings. This matches F1's convexity, which the map already holds (136-01.g1.e2, convex scaled fall rebound).
- **F3:** In choppy calm bars the same situation points the same way but more weakly. A fall of 1 to 2 swings was followed by a +1.69 % unusual 2-day move (t 1.76, 29 cases on 24 days), and the rank correlation of the scaled move with the next 2 days is -0.113 (p 0.031, 363 cases). Neither number is beyond chance on its own.
- **F4:** In choppy agitated, where the day closed did not decide the rebound after falls of more than one swing. Closes in the lowest third were followed by +5.42 % (t 2.54, 19 cases) and middle-third closes by +7.65 % (t 1.35, 9 cases), as the brief says ("wherever the day closed").
- **F5:** The other angles gave nothing that stands out from chance across the many cells looked at:

## Ideas
- `136-01.g1.b1.g1_calm-chop-scaled-fall-rebound` (from F3, F1, F4): In a choppy, calm market, the deeper a coin's one-day fall measured in units of its 20-day swing of daily returns, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
