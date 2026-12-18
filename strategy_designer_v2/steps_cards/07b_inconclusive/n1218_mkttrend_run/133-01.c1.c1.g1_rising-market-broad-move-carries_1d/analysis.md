---
line: 7.b inconclusive
backtest: 133-01.c1.c1.g1_rising-market-broad-move-carries_1d
idea tested: 133-01.c1.c1.g1_rising-market-broad-move-carries
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4053 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar. Step 5's t of the mean of day sums is +1.64 over 983 independent days and 3365 cases, and the supporting check passed: the largest third beat the smallest by +0.36 %. On the explore half the same 3-day measure gives t +1.91 over 538 days and 1474 cases, so the sign holds on both halves.
- **F2:** The effect is weak, which is why the result stays under the bar rather than being wrong. The unusual move per case is +0.10 % over 3 days, with t 0.29 on 929 days. That is a strength of 0.016 of the coin's usual 9.04 % move, about a third of the 0.05 that real ideas usually reach.
- **F3:** The effect does not belong to one side, one horizon or one forecast size. Both sides are positive, with t +1.22 for shorts (230 days) and +1.52 for longs (308 days). The 3-day horizon is the best one, with t +1.91, against +0.04 at 1 day, +1.61 at 5 days and +0.46 at 10 days. The largest third of forecasts gives a mean signed excess of +1.9 % against +0.9 % for the smallest, but its t is only +1.43 on 159 days.
- **F4:** The result swings from year to year and leans on a few periods. The year t's are 2016 −0.49, 2017 +1.12, 2018 −0.36, 2019 +2.13, 2020 −0.83 and 2021 +1.83, and 2021 carries a mean of +2.7 % on 496 cases. By agitation, agitated bars give t +1.69 (349 days) and calm bars t −0.16 (233 days), but this split is not sharp enough to rest an amendment on.
- **F5:** The brief's mechanism, a lagging coin catching up by its own move, is not what carries the gain. Across five quintiles of the coin's signed lag behind the market there is no gradient: q1 (ahead) t +0.89, q5 (lagged) t +1.58, and the Spearman correlation of lag with the outcome is 0.03 on 1156 cases. Coins that lagged moved with the market afterwards (+1.27 %, t +2.15) but not beyond it (+0.50 %, t +1.07). What shows is the broad move carrying on, not a catch-up.
- **F6:** No change of holding or threshold makes this book pay; only a clearer answer on the idea's reality can come from more data. The total move per case, +0.13 %, is 0.4 times the 0.32 % cost of a trade. The book's Sharpe is 0.17 against holding's, about 1.05.

## Ideas
- `133-01.c1.c1.g1.b1_broad-move-carries-more-coins` (from F1, F2, F3, F6): In a rising market, the larger the run's coins' average 3-day move is against its usual 3-day swing, the further a coin moves the same way over the next 3 days: up after broad rises, down after broad falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
