---
line: 7.b inconclusive
backtest: 115-01.g1.b1_choppy-depth-slide-more-coins_1d
idea tested: 115-01.g1.b1_choppy-depth-slide-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2313 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), choppy bars on a 10-day grid show the predicted grading. Raw depth regressed on the 10-day excess return gives slope +0.0150 with t 3.67 over 185 cases, and the strategy's own forecast gives t 2.65 over 169 cases. Over all windows, step 5 read only t 1.26 over 606 cases. So the effect points the predicted way but weakens on the check half.
- **F2:** The fall sits at the deep end, as the brief says. In choppy markets over 10 days, the deepest fifth (mean depth -7.0 swings) has excess return -8.5 % and the second fifth (-4.4) has -5.3 %. The three shallower fifths sit at -0.5 %, +0.3 % and +0.7 %, 37 cases each. Step 5's deepest-minus-shallowest fifth was -1.3 %, below 0.
- **F3:** The effect is specific to choppy markets. The same 10-day depth slope is t 0.56 in falling markets (263 cases), with fifths of no order (-4.0 %, +2.5 %, -0.1 %, -2.8 %, +1.4 %).
- **F4:** The effect lives at the 10-day horizon and fades at 20 days. Choppy slope t is 2.13 at 5 days (369 cases), 3.67 at 10 days (185) and 0.25 at 20 days (79).
- **F5:** The effect is mixed across periods. The choppy 10-day slope is negative in 2016 (t -1.27), 2017 (t -0.33) and 2018 (t -0.90), and positive in 2019 (t 1.48), 2020 (t 4.42) and 2021 (t 1.92).
- **F6:** Across coins, the slope is positive wherever there are enough cases: ZEC t 2.57, BCH t 2.34, ADA t 2.22, XMR t 1.53, LTC t 0.78 and BTC t 0.44. Within choppy, it is stronger in calm markets (t 2.75, 75 cases) than in agitated ones (t 1.36, 68 cases).
- **F7:** The test ran on fewer coins than the plan named. The plan named 19 coins, but the backtest held only the brief's 12. Its explore half has 10 of them, several with 1 to 4 windows (GRT 1, DOT 2, TRX 3, DOGE 4). ETH, XRP, LINK, UNI, AAVE, SOL, NEAR, SUI, TAO and ONDO were left out, so more data is available.
- **F8:** The idea's measured size is small and uncertain: an unusual move of -0.88 % per case (t -1.08 over 405 days), a strength of -0.055. The total move of -2.41 % is 8 times the 0.30 % trade cost, so cost is not what blocks the book.

## Ideas
- `115-01.g1.b1.b1_choppy-depth-slide-nineteen-coins` (from F1, F2, F7): In a choppy market, the further a coin's close sits below its highest close of the past 30 days, measured in units of the coin's own typical 30-day swing, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
