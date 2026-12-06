---
line: 7.g patterns
backtest: 109-01_chop-closing-range-position-rises_1d
idea tested: 109-01_chop-closing-range-position-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3742 USD
---
## Findings
- **F1:** In the explore half, the range position over 30 closes did not grade the 5-day excess return in the choppy agitated regime: the top tercile averaged +1.27 % (t 0.62), the middle +3.01 % (t 0.97) and the bottom -2.36 % (t -0.61), with a Spearman rho of 0.129 (p 0.198, 102 cases); the regime averaged +1.24 % (t 0.77, 129 cases on 84 days), all from 5 coins.
- **F2:** The book's edge in the regime is small and unsure. Coin-days in a position earned 80.3 bps the next day (t 1.79, 332), against 7.9 bps out of a position (t 0.14, 327). That fits the step-6 result of a Sharpe 0.31 below holding's.
- **F3:** The strongest one-day patterns in the regime are a rebound after a weak day:
- **F4:** These rebound patterns are not graded at the extreme and stand out little against the roughly 60 groupings examined. Falls beyond 2 daily swings were followed by +432.8 bps but with only 12 cases (t 1.22). Across range quintiles the 1-day excess return alternated: -114.8, +99.0, +103.9, -17.2 bps.
- **F5:** No other angle stood out:

## Ideas
- No ideas: The one pattern that stands out (F3, a weak or low-closing day rebounding in choppy agitated markets on the long side) only reaches t of about 2.5 to 2.8 after some 60 angles. The regime map already holds it as 077-03.d1 "choppy agitated low close rebound", 077-01 and 076-02.b1. Nothing else I looked at (range position, 5- and 20-day returns, volatility, range width, weekday, year, window, position vs no position) stands apart from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
