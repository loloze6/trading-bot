---
line: 7.b inconclusive
backtest: 110-01_old-peak-breakout-age-graded_1d
idea tested: 110-01_old-peak-breakout-age-graded
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3652 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: step 5's excess is +6.42 % per 20-day case with t 1.47 over 31 cases on 31 days. On the explore half, my 21 grid cases give a mean excess of +9.76 % (median +4.97 %, t 1.57, 62 % above 0), with a standard deviation of 28.5 % per case.
- **F2:** The situation is rare. Only 107 clearing bars fall among the roughly 1,190 rising-calm coin-days, so the test runs on few cases. Inside the regime, clearing days earn a 20-day excess of +5.8 % (77 overlapping days) against +1.9 % on the regime's other days (944). On the grid this is a Welch t of only 1.37 (21 cases against the others).
- **F3:** The effect points the same way over 5, 10 and 20 days: +3.3 % with t 1.42 (44 cases), +5.5 % with t 1.40 (29 cases), and +9.8 % with t 1.57 (21 cases). It fades at 40 days (mean +8.1 % but median −9.2 %, t 0.55, 11 cases). So the 20-day horizon is where it shows, and the test measured it there.
- **F4:** The cases come from few coins. In the explore half only 4 of the 6 recorded coins produce a case (BTC 11 cases, mean +6.7 %; ETH 8 cases, mean +20.6 %; BCH 1; ZEC 1). Seven of the brief's coins (ALGO, CRV, FIL, LDO, GRT, and DOGE's missing windows among them) add nothing. Thirteen coins in the data available were never tested (XMR, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO).
- **F5:** The grading points the idea's way. Step 5's older-half minus younger-half difference is +7.99 %. The top tercile of the forecast earns +18.0 % at 20 days against +5.2 % for the lowest (7 cases each). Its sign is also stable by year where cases exist: 2016 +21 % (4 cases), 2017 +31 % (3 cases), 2021 +3.7 % (5 cases). 2020 is flat at −0.03 % (8 cases).

## Ideas
- `110-01.b1_old-peak-breakout-more-coins` (from F1, F2, F4, F5): In a rising, calm market, when a coin closes above the highest close it had made before, it keeps rising over the next 20 days. The more days that earlier peak had stood unbroken before this close cleared it, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
