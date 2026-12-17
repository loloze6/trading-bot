---
line: 7.b inconclusive
backtest: 133-03_broken-tested-low-runs-down_1d
idea tested: 133-03_broken-tested-low-runs-down
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3870 USD
---
## Findings
- **F1:** The test's own result points the way the idea predicts but falls just short of the bar: the mean short-signed unusual 5-day move is +0.82 % with t 1.96 over 780 cases on 568 days, strength 0.055. In the explore half the same reading is +0.88 % with pooled t 1.17 over 196 cases on 176 days.
- **F2:** The "unusual" fall comes from removing the coins' positive drift, not from an actual fall.
- **F3:** The effect lives in calm markets and reverses in agitated ones.
- **F4:** The move grows past the plan's 5-day horizon. On non-overlapping grids, the unusual move is +0.88 % at 5 days (t 1.17), +3.30 % at 10 days (t 2.25, 138 cases) and +1.74 % at 20 days (t 0.59).
- **F5:** The grading by touch count that the idea claims is not seen.
- **F6:** The effect is mixed across coins and years.
- **F7:** Only 10 of the brief's 12 coins ran, several of them on 1 to 6 windows. Nine coins of the data were not used: BTC, ZEC, ADA, LINK, TRX, UNI, AAVE, SOL and INJ. More data is available for the same test.

## Ideas
- `133-03.b1_broken-tested-low-more-coins` (from F1, F7): When a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 5 days, and the more often that low had held before, the larger the further fall.
- `133-03.b2_calm-broken-low-runs-down` (from F3, F4, F5): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the more often that low had held before, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
