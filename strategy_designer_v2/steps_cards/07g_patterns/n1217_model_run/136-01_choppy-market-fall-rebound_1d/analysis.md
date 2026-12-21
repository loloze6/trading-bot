---
line: 7.g patterns
backtest: 136-01_choppy-market-fall-rebound_1d
idea tested: 136-01_choppy-market-fall-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4250 USD
---
## Findings
- **F1:** In choppy agitated bars, a fall of 1 to 2 of its 20-day swings was followed by a 2-day excess return of +6.46 % (t 3.66, 29 non-overlapping cases); after the same falls in choppy calm bars it was +1.60 % (t 1.49, 29 cases), and in choppy bars of unknown agitation -1.09 % (t -0.84, 33 cases).
- **F2:** The choppy agitated rebound after falls deeper than 1 swing does not depend on where the day closed: +4.69 % (t 2.42 by day, 23 cases on 19 days) after a close in the lowest third of the range, and +7.19 % (t 1.64, 11 cases) after a higher close.
- **F3:** The choppy agitated rebound has the same sign in both halves of the explore period: +2.95 % (t 1.25, 9 cases) in w1-w9 and +6.41 % (t 2.51, 25 cases on 19 days) in w10-w18. Across all choppy agitated grid bars, the 2-day excess return falls by 89 bps per unit of the day's scaled return (t -1.54, 333 cases), so deeper falls are followed by larger rises.
- **F4:** In falling bars there is no rebound after large scaled falls: the 2-day excess return was -0.22 % (t -0.27, 48 cases) after falls beyond 2 swings and -0.12 % (t -0.20, 124 cases) after falls of 1 to 2 swings. In choppy bars the same falls were followed by +2.10 % and +2.17 % (t 2.51), which is what the brief's reason predicts.
- **F5:** In falling calm bars a steep 5-day fall continued: after a 5-day return below -2 scaled swings the 2-day excess return was -4.64 % (t -2.60 by day, 24 cases), and after one between -2 and -1 the 5-day excess return was -5.63 % (t -2.46, 27 cases). This is already held on the regime map (falling calm short: calm decline depth fade, deep calm decline relief fade), so it is not a discovery.
- **F6:** In rising bars a strong 5-day rise continued: after a 5-day scaled return above 2 the 2-day excess return was +4.22 % (t 2.46, 113 cases), and it was +1.42 % (t 2.33, 246 cases) for 1 to 2. Rising long already holds 28 calm and 11 agitated continuation strategies, so this is not new.
- **F7:** The tested idea's size across all choppy falls is +0.24 % unusual move per case, below the 0.28 % cost of a trade. The choppy agitated cases in F1 move about 25 times more (+6.46 % in excess), so narrowing to that regime is the change that can give a move larger than its cost.

## Ideas
- `136-01.g1_choppy-agitated-scaled-fall-rebound` (from F1, F2, F3, F4, F7): In a choppy, agitated market, the deeper a coin's one-day fall measured in units of its 20-day swing of daily returns, the larger its rise over the next two days, wherever the day closed in its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
