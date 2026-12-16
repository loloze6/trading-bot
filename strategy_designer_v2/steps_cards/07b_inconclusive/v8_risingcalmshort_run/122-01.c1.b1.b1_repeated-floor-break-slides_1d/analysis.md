---
line: 7.b inconclusive
backtest: 122-01.c1.b1.b1_repeated-floor-break-slides_1d
idea tested: 122-01.c1.b1.b1_repeated-floor-break-slides
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2558 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but falls short of the bar: the unusual move is +4.38 % per short case over 20 days, with t 1.78 when the cases of one day are taken together (41 cases on 34 days). The supporting larger-minus-smaller check could not be computed ("None"), so the recency grading was never actually tested.
- **F2:** Cases are scarce. Only 12 floor breaks occur in 864 rising calm coin-days of the explore half, which give 7 non-overlapping 20-day cases. Only 8 of the 12 planned coins ran at all (LDO, GRT, FIL and NEAR are absent), ADA and ATOM never took a short, and no coin has more than 2 cases.
- **F3:** On those few explore-half cases, the effect builds over the horizon rather than showing at once. The mean unusual move signed for the short is +0.2 % over 5 days (t 0.06, 10 cases), +5.3 % over 10 days (t 1.69, 9 cases) and +18.7 % over 20 days (t 2.13, 7 cases, 86 % positive). The plan's 20-day horizon is therefore where the effect shows.
- **F4:** On the other rising calm days, a short loses against the drift: −4.1 % over 20 days (t −1.12, 55 cases), −2.3 % over 10 days and −1.3 % over 5 days. Break days therefore differ from ordinary calm rising days in the direction the brief claims, which an outright market move does not explain.
- **F5:** The recency grading cannot be read on this data. The age bins hold 1 to 3 cases each at 20 days; the one readable bin, breaks 3 to 10 days after the previous one, shows +19.8 % (3 cases, all positive). The depth bins hold 3 to 4 cases each (shallow +20.3 %, mid +15.8 %, deep +7.6 %), too few to show any gradient.

## Ideas
- `122-01.c1.b1.b1.b1_floor-break-all-coins` (from F1, F2, F3, F4, F5): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days, and the fall is larger the sooner that break comes after the coin's previous close below its 20-day low.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
