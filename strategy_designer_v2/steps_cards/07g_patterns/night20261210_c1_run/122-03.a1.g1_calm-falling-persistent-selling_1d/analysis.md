---
line: 7.g patterns
backtest: 122-03.a1.g1_calm-falling-persistent-selling_1d
idea tested: 122-03.a1.g1_calm-falling-persistent-selling
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3975 USD
---
## Findings
- **F1:** The book never traded: on all 10,717 explore bars of 9 coins the forecast was 0 and the position was 0. This held even on the 2,034 bars the regime detector sent to the strategy's own slot, which are exactly the 2,034 falling calm coin-days. So the down-share component never produced a short, and the idea was not tested at all. Step 5's 0 cases and step 6's flat book come from this fault in the forecast, not from the market.
- **F2:** Across all falling calm grid cases, the coin trailed its normal 10-day drift by 3.3 % (163 cases, 59 days, day-clustered t -1.97). The shortfall sits in 2018 (-7.4 %, 64 cases) and 2019 (-4.2 %, 59 cases), while 2020 (+7.6 %, 16 cases) and 2021 (+2.9 %, 18 cases) went the other way. It is close to the "single collapse" the brief says would refute it, and the map already holds 8 falling calm short books.
- **F3:** In falling calm, the share of down days over the past 20 days does not grade the next 10 days. The slope is -0.13 with day-clustered t -0.96. By quartiles of down share (0.43, 0.53, 0.58, 0.64), the excess move was -1.1 %, -4.2 %, -5.4 % and -2.4 %, which is not monotone. The 20-day return (t 0.37), the 60-day return (t -0.23) and the distance from the 60-day high (t -0.28) do not grade it either.
- **F4:** In falling agitated, a higher down share was followed by a higher return, the opposite of continuation. By terciles of down share (0.37, 0.48, 0.61), the excess move was -1.7 %, +4.5 % and +9.4 % (69 cases, 25 days). The slope is +0.38 with day-clustered t 1.36, positive in each of 2019, 2020 and 2021 (yearly t 0.95, 1.70, 1.02). This is under chance once clustered, and the map already holds 5 falling agitated long rebound books.
- **F5:** The only graded reading past |t| 2 clustered is the age of the trend state in falling agitated: older states were followed by higher returns (slope +0.0021 per day, t 2.29, 81 cases, 30 days). It repeats the held "stretch age ten day rebound" (103-03.b1.e2.e1.e1). In falling calm, the state's age did not grade the next 10 days (t -0.96), though the youngest third (about 8 days in) returned +3.3 % against -4.3 % and -3.8 % for the older thirds.

## Ideas
- No ideas: Over the 14 angles read in round 2 (7 measures in 2 falling regimes), plus quartiles, terciles, years, windows and coins, no pattern stood out from chance once cases are clustered by day; the only one past t 2 (F5) is already held on the map, and the tested idea itself was never traded because its forecast stayed at 0 (F1), so it should be re-run once its down-share component is repaired rather than replaced.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
