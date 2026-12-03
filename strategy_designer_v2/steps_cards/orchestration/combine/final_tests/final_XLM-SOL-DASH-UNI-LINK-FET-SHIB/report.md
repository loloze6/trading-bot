# The final test of v8 on final_XLM-SOL-DASH-UNI-LINK-FET-SHIB (`orchestration/combine/card.md`, "The final test")

**result; the operator decides go or no-go.** The operator's decision: **go** (2026-12-03) (the record `final_tests/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB.json`, field `decision`, filled by hand).

Coins: XLM, SOL, DASH, UNI, LINK, FET, SHIB. Strategies: 15, at the version's weights.

- The portfolio: Sharpe 1.479, yearly +18.2%, worst fall 13.9%; holding the same coins (equal weight, the same days): Sharpe 0.375, yearly -8.7%.
- The workflow's bar, information only (Sharpe after costs above 0 and above holding's (step 11's bar, on the final coins)): **met**.

## (a) and (c): step 6's checks on the portfolio (`06_profitability/card.md`, "On a portfolio")

| Measure | Bar | (a) final coins | passed | (c) portfolio coins | passed |
|---|---|---|---|---|---|
| Sharpe | above 0 | 1.479 | yes | 2.161 | yes |
| Sharpe minus holding's Sharpe | above 0 | 1.104 | yes | 1.103 | yes |
| Lowest Sharpe, one window left out | above 0 | 1.376 | yes | 2.02 | yes |
| Calmar | above 0.75 | 1.312 | yes | 3.288 | yes |
| Trades per day | at least 0.01 | 1.42 | yes | 1.313 | yes |

| Informative | (a) final coins | (c) portfolio coins |
|---|---|---|
| yearly | +18.2% | +21.6% |
| worst fall | +13.9% | +6.6% |
| daily standard deviation | 0.006147 | 0.004842 |
| holding sharpe | 0.3749 | 1.058 |
| at worst fall 20pct | +27.6% (x 1.488) | +80.1% (x 3.154) |
| worst window left out | w13 | w16 |
| days | 3258 | 3864 |
| coin days | 15095 | 55782 |
| trades | 21441 | 73245 |
| windows | 27 | 32 |

Coins: (a) 7, (c) 25.

## (b) The portfolio's analysis on the final records (`analysis/analysis.md`)

Weak windows (step 6's Sharpe and Calmar on the window): 8 of 27: w11 (2019), w12 (2019), w18 (2021), w19 (2022), w21 (2022), w30 (2025), w31 (2026), w32 (2026).
The windows, the contributions by box and side, by kind of idea, and the crossings: `analysis/`. The version on the portfolio coins: `orchestration/portfolio_analysis/v8/analysis.md`.

## After the test

Step 13 (`common/data_use.md`): the final group is redrawn by `common/coins.md`'s rule with a new seed, by the operator or on the operator's go. The research does not restart by itself.
