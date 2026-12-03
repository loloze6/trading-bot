# The final test of vT on final_BTC-ETH-LTC (`orchestration/combine/card.md`, "The final test")

**result; the operator decides go or no-go.** The operator's decision: `not yet written` (the record `final_tests/final_BTC-ETH-LTC.json`, field `decision`, filled by hand).

Coins: BTC, ETH, LTC. Strategies: 4, at the version's weights.

- The portfolio: Sharpe 1.7, yearly +10.9%, worst fall 6.5%; holding the same coins (equal weight, the same days): Sharpe 1.09, yearly +71.1%.
- The workflow's bar, information only (Sharpe after costs above 0 and above holding's (step 11's bar, on the final coins)): **met**.

## (a) and (c): step 6's checks on the portfolio (`06_profitability/card.md`, "On a portfolio")

| Measure | Bar | (a) final coins | passed | (c) portfolio coins | passed |
|---|---|---|---|---|---|
| Sharpe | above 0 | 1.7 | yes | 1.922 | yes |
| Sharpe minus holding's Sharpe | above 0 | 0.6107 | yes | 0.8631 | yes |
| Lowest Sharpe, one window left out | above 0 | 1.569 | yes | 1.751 | yes |
| Calmar | above 0.75 | 1.674 | yes | 2.204 | yes |
| Trades per day | at least 0.01 | 0.7423 | yes | 0.5914 | yes |

| Informative | (a) final coins | (c) portfolio coins |
|---|---|---|
| yearly | 0.1095 | 0.095 |
| worst fall | 0.0654 | 0.0431 |
| daily standard deviation | 0.003259 | 0.002504 |
| holding sharpe | 1.09 | 1.058 |
| at worst fall 20pct | +37.5% (x 3.19) | +50.2% (x 4.701) |
| worst window left out | w5 | w5 |
| days | 3864 | 3864 |
| coin days | 11589 | 55782 |
| trades | 8602 | 32988 |
| windows | 32 | 32 |

Coins: (a) 3, (c) 25.

## (b) The portfolio's analysis on the final records (`analysis/analysis.md`)

Weak windows (step 6's Sharpe and Calmar on the window): 10 of 32: w12 (2019), w18 (2021), w19 (2022), w20 (2022), w21 (2022), w23 (2023), w26 (2024), w30 (2025), w31 (2026), w32 (2026).
The windows, the contributions by box and side, by kind of idea, and the crossings: `analysis/`. The version on the portfolio coins: `orchestration/portfolio_analysis/vT/analysis.md`.

## After the test

Step 13 (`common/data_use.md`): the final group is redrawn by `common/coins.md`'s rule with a new seed, by the operator or on the operator's go. The research does not restart by itself.
