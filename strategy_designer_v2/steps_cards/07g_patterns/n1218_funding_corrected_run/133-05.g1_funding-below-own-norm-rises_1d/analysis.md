---
line: 7.g patterns
backtest: 133-05.g1_funding-below-own-norm-rises_1d
idea tested: 133-05.g1_funding-below-own-norm-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4091 USD
---
## Findings
- **F1:** In the explore half, the idea's own effect does not appear: across the 632 grid cases with a funding z-score (79 independent days), the 5-day excess return has a slope of +0.0068 on the below-mean part of funding (t 0.30). The step-5 slope on the forecast was likewise flat, t -0.09 on 2128 cases.
- **F2:** The opposite side of the brief, high funding followed by a fall, does not appear either. The above-mean part of funding has a positive slope (+0.019, t 0.97), and the top z octile's mean excess return is +2.1 % (t 0.55, 19 days), not negative.
- **F3:** The strongest graded pattern is funding z times the past 5-day return, slope +0.039 with t 1.91 over 79 days. That is persistence: in the "up_hi" cases (high funding after a rise) the mean excess is +9.0 % with t 1.59, from 86 cases on only 20 days. It falls short of t 2, which a pattern must clear after this many looks.
- **F4:** Funding's level and its regime context showed nothing reliable:
- **F5:** The bars themselves showed no stand-out pattern, with no group reaching |t| 2.2:
- **F6:** The book is mostly the coin's own move, not timing. Its daily returns correlate 0.73 with the coin's. Its best decile of days (+3.2 %) came on coin days of +11.2 %, and its worst (-2.9 %) on coin days of -9.2 %. The idea's size (unusual move -0.39 % per case, t -1.13) is below the 0.32 % cost of a trade in absolute value and of the wrong sign.

## Ideas
- No ideas: Across funding z, funding level and sign, trend and agitation regimes, past returns, the volatility ratio, weekday, year and the book's extreme days, no pattern clears t 2 in a graded way given how many angles were looked at. The best candidate, the persistence of high funding after a rise (F3, t 1.91 on 20 days of cases), cannot be told apart from chance on this explore half.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
