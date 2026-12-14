---
line: 7.b inconclusive
backtest: 077-02.b2_deep-close-ten-day-rebound_1d
idea tested: 077-02.b2_deep-close-ten-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2183 USD
---
## Findings
- **F1:** The test's main measure leans the idea's way but is short of the bar: the slope is +0.00266 with t 1.25 on 263 grid cases over 99 days, the top third by forecast earns +1.96 % over holding across 10 bars, and the size is +0.87 % per case (strength 0.059, t 0.83 over 180 days), so the effect is about the size real ideas usually have, measured on too few independent days to show.
- **F2:** The effect is graded as the idea says, but the 10-day horizon is its noisiest reading: on the explore half's 40 grid cases the slope is positive at every horizon (1 day t 4.36, 3 days t 3.85, 5 days t 3.51, 10 days t 1.83, 20 days t 2.23), and the 10-day excess return rises from +0.1 % in the lowest forecast third to +2.6 % in the middle and +9.0 % in the highest (14, 12 and 14 cases).
- **F3:** The test's cases are thin and spread unevenly. The explore half holds only 40 cases on 4 coins (LTC 16, ETH 10, XMR 9, ATOM 5), and the backtest ran on 12 coins, mostly in a few windows each. The 10-day slope is positive on each of the three coins that can be measured (t 0.48, 0.66 and 1.30), so the effect is not one coin's.
- **F4:** The effect is not one period's: the yearly slopes are flat in 2019 (t -0.30, 16 cases) and 2020 (t -0.03, 9 cases) and positive in 2021 (t 2.08, 13 cases), while the mean 10-day excess return is positive in every year (+1.8 % to +12.7 %), which fits a real but small effect drowned by the market's 16 % usual 10-day move on few days.
- **F5:** The rebound comes from closes that follow a fall: cases after the deepest past-20-day falls (mean -20 %) and middling ones (-2.7 %) earn +7.5 % and +8.8 % over holding across 10 days, while those after a rise (+24 %) earn -0.0 %, matching the graded depth the forecast already measures (mean forecast 12.1, 9.2 and 3.2).
- **F6:** The idea pays before costs: its total move of +1.52 % per case is 4.5 times the 0.34 % cost of a trade, and the book has a Sharpe of 0.72, beats holding by 0.19 and fails only on Calmar (0.71 against 0.75). A clearer answer therefore needs more cases, not a different trade.

## Ideas
- `077-02.b2.b1_deep-close-rebound-all-coins` (from F1, F2, F3, F4): In a falling, agitated market, the further a coin's close sits below its highest high of the past 20 days, measured in its standard deviation of daily returns over the past 20 days, the larger its rise over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
