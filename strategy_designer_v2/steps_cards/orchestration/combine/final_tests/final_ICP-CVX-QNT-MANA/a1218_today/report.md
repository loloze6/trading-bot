# The final test of a1218_today on final_ICP-CVX-QNT-MANA (`orchestration/combine/card.md`, "The final test")

**result; the operator decides go or no-go.** The operator's decision: `not yet written` (the record `final_tests/final_ICP-CVX-QNT-MANA.json`, field `decision`, filled by hand).

Coins: ICP, CVX, QNT, MANA. Strategies: 18, at the version's weights.

- The portfolio: Sharpe 0.642, yearly +12.1%, worst fall 28.5%; holding the same coins (equal weight, the same days): Sharpe 0.688, yearly +21.3%.
- The workflow's bar, information only (Sharpe after costs above 0 and above holding's (step 11's bar, on the final coins)): **not met**.

## (a) and (c): step 6's checks on the portfolio (`06_profitability/card.md`, "On a portfolio")

| Measure | Bar | (a) final coins | passed | (c) portfolio coins | passed |
|---|---|---|---|---|---|
| Sharpe | above 0 | 0.6424 | yes | 1.939 | yes |
| Sharpe minus holding's Sharpe | above 0 | -0.04572 | no | 0.8753 | yes |
| Lowest Sharpe, one window left out | above 0 | 0.3976 | yes | 1.801 | yes |
| Calmar | above 0.75 | 0.4233 | no | 2.395 | yes |
| Trades per day | at least 0.01 | 2.86 | yes | 2.388 | yes |

| Informative | (a) final coins | (c) portfolio coins |
|---|---|---|
| yearly | +12.1% | +20.6% |
| worst fall | +28.5% | +8.6% |
| daily standard deviation | 0.01078 | 0.005189 |
| holding sharpe | 0.6881 | 1.064 |
| at worst fall 20pct | +8.3% (x 0.669) | +54.8% (x 2.425) |
| worst window left out | w18 | w16 |
| days | 2052 | 3864 |
| coin days | 6521 | 56145 |
| trades | 18648 | 134074 |
| windows | 17 | 32 |

Coins: (a) 4, (c) 25.

## (b) The portfolio's analysis on the final records (`analysis/analysis.md`)

Weak windows (step 6's Sharpe and Calmar on the window): 10 of 17: w19 (2022), w21 (2022), w23 (2023), w25 (2024), w26 (2024), w28 (2025), w29 (2025), w30 (2025), w31 (2026), w32 (2026).
The windows, the contributions by box and side, by kind of idea, and the crossings: `analysis/`. The version on the portfolio coins: `orchestration/portfolio_analysis/a1218_today/analysis.md`.

## After the test

Step 13 (`common/data_use.md`): the final group is redrawn by `common/coins.md`'s rule with a new seed, by the operator or on the operator's go. The research does not restart by itself.
