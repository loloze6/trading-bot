---
line: 7.e profitable but not proven
backtest: 104-01.b1.b1_signed-three-day-range-stretch_1d
idea tested: 104-01.b1.b1_signed-three-day-range-stretch
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4501 USD
---
## Findings
- **F1:** The range-stretch width, which is the idea's graded part, does not grade the following move. Among up-closed 3-day stretches on the in-regime 5-bar grid, the width quartiles (ratio 0.92, 1.34, 1.75, 3.08) are followed by excess 5-day returns of +0.94 %, +0.51 %, +3.16 % and +0.96 % (about 40 cases each). The slope of the excess return on the width ratio has a day-clustered t of 0.15 at 5 days (297 cases), 0.51 at 1 day (1530) and 0.90 at 3 days (497).
- **F2:** What separates the cases is the sign of the 3-day return, the condition the plan added, not the width. Up-closed stretches against down-closed ones give excess returns of:
- **F3:** The edge sits in the strongest recent rises only. By quintile of the 3-day return, the excess 5-day return is −0.84 %, −0.32 %, −0.38 %, +0.37 % and +3.24 % (about 60 cases each). By quintile of where the close sits in its 3-day high-to-low range, it is −0.60 %, −3.74 %, −0.84 %, +0.21 % and +2.56 % (69 each; slope t 1.00 at 5 days, 344 cases).
- **F4:** Just over half the book's gain is the market's own rise. Summed over in-regime coin-days, position × next-day return gives 3.215, of which 1.745 (54 %) is position × the coin's mean daily return. The average position is 0.40 after an up-closed 3-day stretch and 0.14 after a down-closed one.
- **F5:** The gain is concentrated in one boom period and a few days:
- **F6:** By coin, the gain is BTC 1.612 and ETH 1.223. BCH adds 0.451 and ZEC 0.162. ATOM (−0.205) and DOGE (−0.028) lose.
- **F7:** The book's timing gain also lines up with the 10-day return measured against the usual daily range, but that reading is not robust. By tercile of this measure, the book's excess-over-drift gain is 0.074, 0.166 and 1.013. Its 5-day excess quintiles run +0.31 %, −2.35 %, +0.69 %, +1.14 % and +3.01 %. Its slope t is 0.71 at 5 days and 1.83 at 10 days, and only 0.17 without 2017 (211 cases). It repeats the held idea "agitated uptrend twenty day strength" (103-02.d1.e2, rising agitated long), so it is not a discovery.

## Ideas
- `104-01.b1.b1.e1_close-high-in-three-day-range` (from F1, F2, F3): In a rising, agitated market, the nearer a coin closes to the top of its high-to-low range over the last 3 days, the larger its rise over the next 3 days.
- `104-01.b1.b1.e2_range-scaled-three-day-rise-continues` (from F2, F3, F1): In a rising, agitated market, the larger a coin's 3-day rise measured against its average daily high-to-low range over the past 20 days, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
