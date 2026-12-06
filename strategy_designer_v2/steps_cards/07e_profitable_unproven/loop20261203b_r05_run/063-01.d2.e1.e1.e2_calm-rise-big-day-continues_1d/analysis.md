---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e2_calm-rise-big-day-continues_1d
idea tested: 063-01.d2.e1.e1.e2_calm-rise-big-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3946 USD
---
## Findings
- **F1:** Most of the book's gain is the market's own rise, not timing: on the 956 rising-calm coin-days it earned 48.1 bps a coin-day (t 2.97), of which 33.2 bps came from the position times the coin's mean daily return; the timing left was 14.9 bps (t 0.92), which cannot be told from 0.
- **F2:** The gain rests on a few coin-days: the top 10 of 956 coin-days give 2.28 of the 4.60 total (50 %) and the top 20 give 3.68 (80 %).
- **F3:** The gain rests on a few periods and one small coin: 2020 gave 496 coin-days at 65.6 bps, while 2021 gave 214 coin-days at 3.5 bps (w18 −5.0 bps). ZEC made 141.9 bps a coin-day on only 57 coin-days, on a coin that itself rose 198.8 bps a day in the regime.
- **F4:** The book's sizing amplifies the drift rather than the idea's grading. Its position correlates −0.68 (Spearman) with the coin's 30-day swing, and averages 1.09 to 1.21 after ordinary days against 1.40 after days above 1.5 swings. That is a vol-targeted long held almost all the time: 94 % of the regime's days.
- **F5:** The idea itself shows up on the raw measure at 5 days. On rising-calm grid bars, the one-day return in 30-day swings predicts the coin's 5-day return beyond its drift with a slope of 312 bps per swing (t 3.58, 149 independent cases). At 10 days the slope is 463 bps (t 2.79, 73 cases), against the step-5 test's t 1.00. That test used the forecast standardised against its own last 60 values and clipped, not the scaled return itself.
- **F6:** The continuation is not immediate. Over 1 and 3 days the same one-day scaled return has slopes of −4 bps (t −0.29, 773 cases) and −68 bps (t −1.75, 250 cases). The move carries on only from about 5 days.
- **F7:** Days that stand out carry the 10-day effect but unevenly across coins. On the 50 distinct days with a rise above 1.5 swings, the coins' next 10 days beat their drift by 8.5 % (t 2.50 by day). XRP's 6 cases average +66.8 % while XMR's 9 cases average −0.8 % and ZEC's 9 average +3.1 %.
- **F8:** Rises over several days predict as well at every horizon. The 5-day rise in swings has slope t 2.25, 2.29, 2.94 and 3.45 at 1, 3, 5 and 10 days, and the 10-day rise has t 1.91, 2.39, 3.22 and 3.35. That multi-day stretch is already held on the map (058-03, calm rise stretch continuation), so it is not new.

## Ideas
- `063-01.d2.e1.e1.e2.e1_calm-rise-big-day-five-days` (from F5, F6, F7, F1): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing (the standard deviation of its daily returns over the past 30 days), the larger its rise over the next 5 days beyond the coin's normal drift.
- `063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days` (from F5, F6, F7): In a rising, calm market, the larger a coin's one-day rise measured directly in units of its 30-day daily swing, the larger its rise over the next 10 days beyond the coin's normal drift, the move building only after the first few days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
