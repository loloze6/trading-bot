---
line: 7.g patterns
backtest: 136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day_1d
idea tested: 136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4309 USD
---
## Findings
- **F1:** In choppy agitated markets, one-day falls larger than one 20-day standard deviation (z below -1) were followed by a next-day unusual move of +3.25 % (t 2.34, 64 cases on 50 days), while the same falls in choppy calm markets gave only +0.53 % (t 0.76, 67 days), so the rebound lives in the agitated part of the choppy market.
- **F2:** Over two days, on a non-overlapping 2-day grid, falls beyond one standard deviation in choppy agitated markets were followed by an unusual move of +5.96 % (t 2.62, 29 cases on 24 days). That is about twice the one-day move and more than the same falls gave elsewhere: falling agitated +3.52 % (t 1.88), choppy calm +1.71 % (t 1.68), falling calm -0.41 % (t -0.51) and rising agitated -1.11 % (t -0.85).
- **F3:** In choppy agitated markets, the next-day unusual move steps up sharply past one usual move but is flat below it. By bin it was +0.09 % (t 0.13, 93 cases) for falls of 0.5 to 1 sd, +0.45 % (t 0.79) for falls of 0 to 0.5 sd, and about +3.2 % for every bin beyond 1 sd (t 2.02, 2.14 and 1.53). The slope across all falls is +1.55 % per sd (t 2.65, n 278), but inside the beyond-1-sd falls it is +1.19 % per sd with t 0.83, so the grading is mostly the step between ordinary and outsized falls.
- **F4:** The rebound after choppy falls beyond one standard deviation does not need a close at the low. Days closing in the middle third of their range were followed by +2.64 % (t 2.09, 39 cases), and days closing in the lowest third by +1.47 % (t 2.90, 156 cases).
- **F5:** The choppy agitated rebound is concentrated in time and is a caution for the check half. By year it was -0.36 % in 2017 (t -0.35), +0.76 % in 2019 (t 0.54), +4.29 % in 2020 (t 2.31) and +3.75 % in 2021 (t 1.20). By coin it was positive on all four coins with enough days (BTC +4.10 %, LTC +2.88 %, XRP +6.98 %, ZEC +2.35 %), each with a t under 2.
- **F6:** The book's 118 trades lasted 1.36 days on average and earned +1.55 % net mean (median +0.43 %, 55 % winners). The lowest quarter of entry forecasts (2.1 to 3.5, the small falls the cubic still buys) earned only +0.56 % mean (median -0.02 %), against +2.98 % and +1.35 % for the higher quarters. This matches F3: the small-fall cases dilute the idea's measured size.
- **F7:** Other angles showed nothing beyond chance or nothing new.

## Ideas
- `136-01.g1.b1.e1.g1_choppy-agitated-fall-two-day-rebound` (from F1, F2, F3, F4, F6): In a choppy, agitated market, the further a coin's one-day fall exceeds its 20-day swing of daily returns, the larger its rise over the next two days, wherever the day closed in its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
