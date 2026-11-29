---
line: 7.g patterns
backtest: 093-01_choppy-near-high-continuation-rise_1d
idea tested: 093-01_choppy-near-high-continuation-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4102 USD
---
## Findings
- **F1:** Inside the choppy profile (216 grid cases in the explore half, the 5-day forward return minus the coin's normal drift), the coin's distance below its 30-day closing high grades the next 5 days: the day-clustered slope of strength on distance is 2.17 with t 2.78 (176 cases, 92 days, Spearman 0.25). Outside the profile the same slope is -0.03 with t -0.06 (929 cases, 258 days), so the grading lives only in the flat two-month market, as the brief's reason says.
- **F2:** The choppy grading comes mostly from the deep side. The two deepest distance quintiles (more than 15 % below the 30-day high) are followed by excess 5-day returns of -5.1 % (t -2.30, 36 cases) and -4.9 % (t -2.73, 35 cases), with medians of -3.1 % and -3.8 %. The nearest quintile (within 3 % of the high) has a mean of +14.1 % but t only 1.27; clipped it is +4.6 % and its median is +0.6 %, so the long side rests on a few large rises.
- **F3:** Inside the choppy profile, the coin's own 5-day return also carries over the next 5 days: slope t 2.01 (210 cases, 114 days, Spearman 0.18). The quintiles run from -4.8 % (t -2.41) and -5.5 % (t -3.64) after the two weakest 5-day returns to +6.3 % (t 3.32) and +7.8 % after the two strongest. Outside the profile the slope is -0.10 with t -0.56 (1205 cases), and over all bars it is t -0.14.
- **F4:** The book's forecast sign separates the choppy cases: grid cases with a negative forecast are followed by a -3.65 % excess 5-day return (98 cases) and those with a positive forecast by +4.11 % (118 cases). Yet the book earned only +0.5 % a year (Sharpe 0.12), because it was in a position on only 27 % of coin-days and the idea's measured total move of +0.64 % per case is just 1.7 times the 0.37 % trade cost.
- **F5:** The choppy continuation is not uniform across coins or years. By coin, ATOM runs against it (5-day-return slope t -2.66, 18 cases) while BCH (t 1.91), ZEC (t 1.41) and DOGE (t 1.18) follow it. By year, 2019 is negative (t -1.53) and 2021 positive (t 1.77).
- **F6:** Monday and Tuesday coin returns are below the coin's mean (-0.49 %, t -2.15 and -0.52 %, t -2.61). The pattern flips by year (Monday and Tuesday +2.6 % in 2017, -0.84 % in 2021), so it is not a finding to build on.

## Ideas
- `093-01.g1_choppy-deep-below-high-falls` (from F1, F2, F4): In a choppy market, the further a coin's close lies below its highest close of the past 30 days, the larger its fall over the next 5 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `093-01.g2_choppy-five-day-continuation` (from F3, F5): In a choppy market, the larger a coin's return over the last 5 days, the larger its move in the same direction over the next 5 days: a rise is followed by a further rise and a fall by a further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
