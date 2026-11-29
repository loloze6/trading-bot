---
line: 7.b inconclusive
backtest: 093-01_choppy-near-high-continuation-rise_1d
idea tested: 093-01_choppy-near-high-continuation-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2244 USD
---
## Findings
- **F1:** Step 5's slope is on the side the idea predicts but short of the bar: slope +0.0032 with a day-clustered t of 1.52 over 1140 grid cases on 408 days. The size is the same story: unusual move +0.54 % per case over 5 days, a strength of 0.038 of the coin's usual 12.57 % move, t 1.15 over 727 days. That is close to the 0.05 strength real ideas show, so the effect looks small and real but under-sampled.
- **F2:** In the explore half the effect points the same way on every coin with enough cases, and none has many: BCH slope t 2.04 (50 cases), ZEC 1.30 (44), ADA 1.17 (27), DOGE 0.93 (20), ATOM 0.21 (20). AAVE, ALGO, CRV, FIL, GRT and TRX have 1 to 16 cases each, too few for a slope. The test is short of cases per coin, not facing a contrary effect.
- **F3:** The grading holds across the forecast. The bottom two forecast quintiles have 5-day excess returns of -3.9 % (t -1.85) and -4.5 % (t -2.52), the middle two are about 0 (-0.2 %, -0.1 %), and the top quintile is +11.7 % (t 1.28). By raw distance from the 30-day high it is the same: -5.1 % at -36 % below the high, -4.9 % at -19 %, and +14.1 % at -1.3 %.
- **F4:** Both sides of the forecast fit the theory, but only the short side is clear so far. Short cases have a mean excess return of -3.7 % with t -2.96 (98 cases). Long cases have +4.1 % with t 1.19 (118 cases): larger, but too noisy to separate from zero.
- **F5:** The 5-day horizon is where the slope is strongest. Its t is 1.84 at 5 days against 0.77 at 1 day, 1.04 at 3 days, 1.50 at 10 days and -0.13 at 20 days. On the raw, unstandardised distance the slope reaches t 2.15 at 5 days (176 cases) and t 2.35 at 10 days (86 cases), so the plan measured the idea where it shows.
- **F6:** The test ran on only part of the data available. Thirteen coins from the data list were not used: BTC, ETH, LTC, XMR, XRP, LINK, UNI, AVAX, SOL, NEAR, SUI, TAO and ONDO. Six of the tested coins (AAVE, ALGO, CRV, FIL, GRT, TRX) add 2 to 4 windows each. Cases in the choppy profile could roughly double or triple on the same folds.

## Ideas
- `093-01.b1_choppy-near-high-carry-more-coins` (from F1, F2, F3, F6): In a choppy market, the nearer a coin's close is to its highest close of the past 30 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
