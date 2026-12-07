---
line: 7.g patterns
backtest: 105-01.b1_fresh-low-rebound-more-coins_1d
idea tested: 105-01.b1_fresh-low-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5630 USD
---
## Findings
- **F1:** In the explore half, the falling agitated grid at 5 days held only 103 cases on 49 days. Their mean excess 5-day return was +1.59 % (t 1.74, total +2.85 % against +1.40 % for all grid cases), so the regime's own drift could not be told from 0.
- **F2:** The tested recency effect pointed the idea's way but was not sure. The slope of the 5-day excess return on days since the 30-day low was -2.25 % per standard deviation (day-clustered t -1.70, 82 cases, 38 days), and both window halves shared the sign (rho -0.08 in w1–w12, -0.20 in w13–w18). Age buckets gave +7.7 % (0–2 days, 4 cases), +10.1 % (3–7, 10 cases), +3.0 % (8–15, 22 cases) and +0.1 % (16–29, 46 cases), but the fresh buckets are too thin to rely on.
- **F3:** The same slope weakened at 3 days (t -1.12, 138 cases) and at 10 days (t -0.45, 41 cases), so no horizon carried it clearly.
- **F4:** The strongest pattern was the volume on the day the 30-day low was set, relative to the 30-day mean volume. A higher ratio was followed by a smaller 5-day rise: -2.95 % per standard deviation (t -2.22, 82 cases, 38 days). The sign held in both halves (rho -0.05, -0.35) and at 3 days (t -1.39) and 10 days (t -1.77). About 25 feature-horizon pairs were examined, so a t of 2.2 does not clear the bar for that many looks.
- **F5:** No other bar pattern reached a |t| of 1.7 in falling agitated markets at 5 days:
- **F6:** The book's gain rests on rare days. Its best 5 % of active coin-days (mean +481 bps) carry 96 % of its total gain, against a mean of +25 bps over 539 active coin-days. Its losses are not spread across many small days either: the worst 5 % average -321 bps.
- **F7:** The idea is smaller than its cost. Its size over 5 days is -0.76 % unusual move and -0.15 % total move per case (174 cases), against a cost of 0.29 % per trade. Even the freshest-low buckets of F2 rest on 14 cases.

## Ideas
- No ideas: Across about 25 feature-horizon pairs in a falling agitated sample of only 38–64 days, nothing stood out beyond what that many looks would produce by chance. The best candidate, light volume on the day of the low preceding a larger rebound (t -2.2), contradicts the brief's forced-selling reason and is too weak to stand as a finding.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
