---
line: 7.b inconclusive
backtest: 114-03.g1.g1_choppy-slide-twenty-day-continuation_1d
idea tested: 114-03.g1.g1_choppy-slide-twenty-day-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5796 USD
---
## Findings
- **F1:** The test's result points the idea's way but falls short of the bar. Step 5's main measure is +0.91 % per short grid case, with t 1.60, on 162 distinct days (357 cases). On the explore half, choppy grid cases with a 20-day fall show a short-side excess of +3.2 % over 10 days (t 1.58, 122 cases, 61 days), against +0.1 % after a 20-day rise (t 0.05, 95 cases).
- **F2:** The effect is spread out rather than held by one part of the data. The short-side excess after a choppy 20-day fall is positive in 5 of the 6 years (2016 +1.7 %, 2018 +7.0 %, 2019 +9.2 %, 2020 +3.6 %, 2021 +4.4 %; 2017 −23.9 % on 6 cases) and on every coin shown (BCH +5.2 %, BTC +3.4 %, XMR +5.3 %, LTC +0.3 %, DOGE +6.8 %, TRX +9.0 %). Each part has a t under 2 except TRX (2.56, on 4 cases), so the problem is too few cases, not one carrying slice.
- **F3:** The grading is weak inside the falls. The short excess is +3.0 % for the deepest quartile (t 0.70), +2.9 % for q2, +8.1 % for q3 (t 2.94) and −1.0 % for the shallowest. The correlation of the 20-day return with the next 10-day excess is only 0.03 within falls, which matches the failing supporting check (−0.07).
- **F4:** Across the whole choppy range the continuation is graded. The correlation of the 20-day return with the next 10-day excess is 0.19 over 217 cases. The two falling quintiles show −2.8 % and −6.2 % (t −2.59), and the largest rises +2.6 %. This is consistent with the idea's direction once more cases are measured.
- **F5:** The effect is stronger in two places, each still on few cases:
- **F6:** The size is small against the cost. The unusual move is +0.30 % per case (t 0.32, 311 days), or 0.014 of a usual 16.5 % move, which is 1.0 times the 0.30 % cost of a trade. Only more cases can tell this size from zero, so testing on more coins is the next step.

## Ideas
- `114-03.g1.g1.b1_choppy-slide-on-more-coins` (from F1, F2, F4, F6): In a choppy market, the larger the coin's fall over the past 20 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
