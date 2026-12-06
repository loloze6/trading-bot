---
line: 7.g patterns
backtest: 103-02.g1.d1.e2_calm-chop-width-five-day-lift_1d
idea tested: 103-02.g1.d1.e2_calm-chop-width-five-day-lift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4109 USD
---
## Findings
- **F1:** In choppy calm bars, the 5-day excess return rises with the day's range against its 20-day mean on the tested grid (slope 0.298 of a usual move per unit of ratio, t 2.38, 98 cases), but the slope is not robust to where the grid starts. On the other four 5-day offsets it is 0.155 (t 1.27), 0.009 (t 0.06), 0.017 (t 0.17) and -0.013 (t -0.09). On 10-day grids it ranges from -0.260 to 0.273 with no t above 1.6.
- **F2:** The grading comes from narrow days falling, not from wide days rising. By range quintile on the grid, the two narrowest quintiles have excess 5-day returns of -3.9 % (t -1.83, 20 cases) and -4.5 % (t -2.09, 19). The two widest have +1.9 % (t 0.92) and +1.4 % (t 1.29). Over all overlapping choppy calm bars, every range tercile has a negative 10-day excess: -4.6 %, -2.9 % and -1.9 % (170 bars each).
- **F3:** The choppy calm sample is thin and concentrated. There are 108 grid cases on 5 coins, and window w18 alone holds 47 of them, with a mean excess of -3.4 % (t -2.75). The wide-minus-narrow tercile gap changes sign by year (2018 +11.8 %, 2019 -1.7 %, 2020 -0.6 %, 2021 +3.4 %) and by coin (XMR -2.1 %, the other four +1.6 % to +7.6 %).
- **F4:** Close location, the day's direction, volume, and the 5- and 20-day past returns show nothing that holds up across 24 groupings on about 20 cases each:
- **F5:** The book cannot pay on this effect. Its total move per case is +0.26 % against a 0.35 % round-trip cost (0.7 times the cost), with an unusual move of -0.28 % (t -0.48, 335 days). Trades entered on the lower forecast tercile earned more net (+3.56 %, 68 trades) than higher ones (+1.59 %, 135 trades), the opposite of the graded claim.

## Ideas
- No ideas: Every angle examined in choppy calm long cases is either the tested width idea, which does not survive a shift of the grid's start (F1), or a pattern resting on about 20 cases among many tries (F3, F4); nothing stands out enough to support a new long idea in this regime.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
