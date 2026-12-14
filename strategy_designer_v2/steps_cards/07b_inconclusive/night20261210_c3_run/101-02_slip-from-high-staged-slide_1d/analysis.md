---
line: 7.b inconclusive
backtest: 101-02_slip-from-high-staged-slide_1d
idea tested: 101-02_slip-from-high-staged-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3817 USD
---
## Findings
- **F1:** On the explore half, the predicted grading is there in rising-calm cases on the plan's 20-day grid. Regressing the day-5-to-day-20 excess return on the slip measured in 30-day usual moves gives a positive slope of 0.039 with t 2.34 on 56 cases. The deepest third minus the shallowest third is -14.1 %. The whole-data verdict is on the same side but weaker: slope +0.0025, t 1.32, 188 cases.
- **F2:** The grading is monotone in the slip's depth. By slip quintile, the excess day-5-to-day-20 return runs from -15.4 % in the deepest quintile (mean slip -5.0 usual moves) to -5.2 %, +3.2 %, +0.5 % and +9.2 % in the shallowest quintile (slip -0.05). The excess day-0-to-day-20 return runs from -16.6 % to +20.0 %.
- **F3:** The effect does not depend on where the grid starts, but each grid is small. The slip's slope on the day-5-to-day-20 return is positive on all four grid offsets (0, 5, 10, 15 days), with t of 2.27, 1.39, 2.18 and 2.46 on only 43 to 56 rising-calm cases each. The test is short of the bar because it has few independent cases, not because the effect is absent.
- **F4:** The slip rarely reaches the strategy's own forecast at full strength, which weakens the reading. The 60-day standardisation correlates 0.89 with the raw slip, but its slope t on the day-5-to-day-20 return is 1.50 at offset 0, against 2.27 for the raw slip on the same cases. Of the rising-calm grid cases, 16 % have no slip at all (the close is at the 20-day high), and these rise strongly: +13.2 % over days 5 to 20, +20.7 % over days 0 to 20.
- **F5:** The effect is uneven across coins and years, which is what a thin sample looks like. XMR shows t 2.67 (8 cases), ETH 1.61 (17) and BTC 0.78 (17); the other coins have 3 to 5 cases each. Of the years with enough cases, 2020 shows t 1.33 (19 cases) and 2019 and 2021 show near zero (t -0.38 and 0.44).
- **F6:** The idea's size is small against the market's own rise, so the book loses even though the grading is real. The step-5 unusual move is -0.43 % per case (t -0.21, 159 days), 0.003 of a usual 26 % move. The rising-calm cases' mean excess day-0-to-day-20 return is +2.0 %, and shallow slips rise strongly. Only the deepest slips give a short its move.
- **F7:** Outside rising calm the grading is much weaker: the same regression on 279 cases in the other regimes gives t 0.69 on the day-5-to-day-20 return. This keeps the idea in its brief's regime.

## Ideas
- `101-02.b1_peak-slip-all-coins` (from F1, F2, F3, F5): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall from the fifth to the twentieth day after it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
