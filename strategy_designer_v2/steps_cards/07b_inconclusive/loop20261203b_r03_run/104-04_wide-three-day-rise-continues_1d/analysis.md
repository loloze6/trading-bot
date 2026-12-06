---
line: 7.b inconclusive
backtest: 104-04_wide-three-day-rise-continues_1d
idea tested: 104-04_wide-three-day-rise-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3614 USD
---
## Findings
- **F1:** The test's slope sits on the side the idea predicts, but the mean move of its cases does not: the slope of the 5-day excess return on the forecast has t +2.70 over 308 grid cases, while the mean excess return of those cases is −0.23 %, and the unusual move per case is +0.06 % (t 0.08 over 283 days, 0.001 of the coin's usual move of 11.22 %).
- **F2:** Inside rising agitated markets with a 3-day rise (explore half, 5-day grid, 56 cases), the effect sits in the widest ranges. The top quartile of the 3-day range multiple ends +8.05 % above drift over 5 days (t 3.42, 14 cases). The three lower quartiles end +5.2 %, +0.4 % and +0.7 %, none with a t above 0.8. The cases above the median multiple average +4.4 % (day-clustered t 2.02), those below +2.8 % (t 0.74).
- **F3:** The grading is clearer at 3 days than at 5. On the 3-day grid the range multiple's slope has t 2.57 over 95 cases. On the 5-day grid it has t 1.61 over 56 cases, and on the 10-day grid t 0.01 over 25 cases.
- **F4:** The effect needs the 3-day rise the idea names. Without it, the slope turns negative: t −0.69 at 5 days (45 cases) and t −1.13 at 3 days (75 cases).
- **F5:** The data behind the test is thin and uneven. Only 4 of the 12 coins ran, and only ETH, XMR and XRP give cases in the explore half: 25, 21 and 10 cases, with mean excess −0.4 %, +4.8 % and +11.0 %. One window, w16, holds 30 of the 56 cases with +8.9 %, while w15 shows −0.6 % and w17 −5.2%. The regime covers only 15 % of the coins' days, so the market's own swings in a few windows drown the mean.
- **F6:** The range multiple cannot be told apart from the size of the 3-day rise on this sample. In a joint regression on the 5-day excess return, the multiple has t 1.07 and the rise scaled by the usual range has t −0.16. Mean excess by tercile of the scaled rise is +3.5 %, +2.0 % and +5.2 %, while the mean multiple climbs from 1.31 to 2.69 across those terciles.

## Ideas
- `104-04.b1_wide-three-day-rise-more-coins` (from F1, F2, F5): In a rising, agitated market, when a coin's close is higher than it was 3 days ago, the wider its high-to-low range over those 3 days against its average daily range over the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
