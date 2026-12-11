---
line: 7.c no effect
backtest: 123-04_lower-highs-two-week-fall_1d
idea tested: 123-04_lower-highs-two-week-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3698 USD
---
## Findings
- **F1:** In the falling agitated regime the coins rose after every case, not fell: the mean excess return was +1.29 % over 3 days (t 2.30, 120 non-overlapping cases), +3.63 % over 7 days (t 2.29, 53 cases) and +7.83 % over 14 days (t 1.99, 24 cases). Step 5's supporting check agrees: the forecast-weighted excess return from t+1 to t+14 was +3.95 %, the wrong sign for a short.
- **F2:** The length of the run of lower highs does not grade the move at any horizon, so it gives a short no edge. The OLS slope of the excess return on run length was +0.00145 (t 0.79, 363 cases) at 1 day, -0.00095 (t -0.20, 120) at 3 days, -0.0161 (t -1.09, 53) at 7 days and -0.0297 (t -0.72, 24) at 14 days. Step 5's slope on the forecast was -0.00053 (t -0.31), and the idea's size was -0.53 % per case (t -0.37, 133 days).
- **F3:** The rebound is largest on days with no run of lower highs, but a run does not turn it into a fall. At 14 days, run-0 bars rose +11.5 % (13 cases) against +1.2 % after a 1-day run (6 cases). At 7 days, run-0 bars rose +4.8 % (32 cases), 2-day runs +5.8 % (7) and 3-4-day runs fell -2.4 % (5, t -0.72). Every run bucket has at most 9 cases and |t| under 1 where negative.
- **F4:** Other measures of the overhead supply did not grade a fall either. Over 7 days, the fall of the highs in units of the 20-day range had slope -0.039 (t -1.14, 51 cases). The depth below the 20-day high had slope +0.036 (t 0.20, 53 cases), and its quartiles showed no order (+2.5 %, +0.3 %, +9.2 %, +2.5 %). The past 14-day return had slope -0.31 (t -1.36, 23 cases) over 14 days.
- **F5:** The rebound is spread over years and coins rather than held in one place. The 7-day excess return was +3.9 % in 2018 (5 cases), -1.1 % in 2019 (13), +7.5 % in 2020 (7) and +4.8 % in 2021 (28). The only negative 14-day cell after a run was BTC, at -4.4 % (6 cases).
- **F6:** The regime is thin in this half of the data. It holds 5.9 % of the bars, on 4 coins (BTC, XMR, ZEC, ATOM) and 12 coin-windows. The book that shorted it lost, with a Sharpe of -0.84 and a yearly return of -47.2 % over 2.36 years.

## Ideas
- No ideas: the theme's effect is not in the data. In the falling agitated regime the coins rebounded over 3 to 14 days (F1). Neither the length of the run of lower highs nor any other measure of overhead supply graded a fall (F2, F3, F4). That leaves nothing on the short side of this theme a trader could act on, and the rebound itself belongs to the long side, outside this research's box.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
