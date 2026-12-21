---
line: 7.c no effect
backtest: 134-01.g1.g1.g1.b1.b1.d3_quiet-coin-slide-continues_1d
idea tested: 134-01.g1.g1.g1.b1.b1.d3_quiet-coin-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5794 USD
---
## Findings
- **F1:** The idea's grading is present when read on the raw two-day slide in usual daily moves. On falling-calm bars two days after a fall of 2 usual moves or more, the coin's short-side excess return falls on the slide with a slope of -0.0366 per usual move over 10 days (t -3.12, 28 grid cases). The slope is -0.0204 over 5 days (t -2.42, 32 cases) and -0.0514 over 20 days (t -2.10, 22 cases). So the plan's forecast, standardised against its own last 60 values, read t +0.16 on 85 cases where the plain slide in usual moves reads about t 3.
- **F2:** Over 10 days the move is graded across the whole range of the two-day move after a sharp falling-calm fall. By slide quartile, deepest to highest, the short excess is +13.7 %, +11.0 %, +1.2 % and -1.6 % (7 cases each). Failed rebounds give +11.6 % (t 3.72, 15 cases, 87 % hits) against +0.3 % (t 0.23, 18 cases) for rebounds. This holds at 5 days (+9.6 % t 4.16 against +0.9 % t 1.24) and at 20 days (+19.7 % t 3.37 against +2.7 % t 0.85).
- **F3:** The plan's added condition, "larger the quieter the past twenty days", is not shown. Among the 15 failed rebounds, short excess by 20-day-swing tercile is +15.8 % (quiet), +13.2 % and +5.8 % (loud), 5 cases each, with Spearman -0.32 (p 0.24).
- **F4:** The effect lives in falling calm. Failed rebounds after a sharp fall give a 10-day short excess of +11.6 % (t 3.72, 15 cases) in falling calm, against +1.8 % (t 0.35, 5 cases) in rising calm and +3.7 % (t 1.12, 4 cases) in choppy calm. Over all calm markets together, the slide slope is still -0.0232 (t -2.50, 47 cases, mean +4.55 %).
- **F5:** The brief's control does not hold fully. In falling calm, two-day slides of more than 1.5 usual moves with no sharp fall before them also give a 10-day short excess of +4.3 % (t 2.61, 60 cases). Over all falling-calm bars, the 20-day short excess grows with the 3-day return in usual moves (slope -0.039, t -3.21, 64 cases). That is a broader continuation, but at about a third of the size after a sharp fall (+11.6 %).
- **F6:** The evidence is concentrated in time and in coins. Sharp-fall cases in falling calm fall in 2018 (13 cases, +9.3 %) and 2019 (11 cases, +2.8 %). Falling-calm bars overall lose in 2020 (-10.6 %, 10 cases), 2021 (-1.6 %, 17 cases) and 2016 (-0.8 %, 9 cases). LTC and XMR carry 12 of the 15 failed rebounds (+13.8 % and +12.4 %).
- **F7:** The move is large against cost. The total move per case is +3.91 % and the unusual move +4.48 % (t 2.49, 48 days), against a trade cost of 0.31 %. The book's failure on Calmar (0.17) comes from a forecast that does not grade (F1), not from cost.

## Ideas
- `134-01.g1.g1.g1.b1.b1.d3.c1_falling-calm-slide-grades-fall` (from F1, F2, F4, F7): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the lower the coin's close two days later sits against the fall day's close (in usual daily moves), from a rebound above it to a slide below it, the larger the coin's fall over the next ten days.
- `134-01.g1.g1.g1.b1.b1.d3.c2_failed-rebound-five-day-fall` (from F1, F2, F7): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next five days.
- `134-01.g1.g1.g1.b1.b1.d3.c3_calm-sharp-fall-slide-continues` (from F1, F4): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
