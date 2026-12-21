# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 8 | -0.009135 | 12.176 |
| w22 | 3 | 0.010209 | -1.159 |
| w23 | 2 | -0.006972 | -7.947 |
| w24 | 7 | -0.020134 | -17.424 |
| w25 | 4 | 0.078126 | 13.38 |
| w26 | 6 | 0.064471 | 5.977 |
| w27 | 10 | 0.011447 | -4.332 |
| w28 | 4 | 0.06853 | 0.588 |
| w29 | 12 | 0.012294 | 8.444 |
| w30 | 8 | -0.037598 | 18.702 |
| w31 | 7 | -0.005089 | -1.707 |
| w32 | 6 | 0.011351 | -0.523 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | 0.015568 | 12.457 |
| w21 | 5 | -0.035964 | -5.21 |
| w22 | 6 | -0.011884 | 13.672 |
| w23 | 10 | -0.031011 | 0.513 |
| w24 | 14 | 0.029896 | 9.201 |
| w25 | 8 | -0.023901 | -11.565 |
| w26 | 2 | -0.061249 | 12.508 |
| w27 | 13 | 0.025465 | 11.208 |
| w28 | 10 | 0.081068 | 14.879 |
| w29 | 5 | 0.002719 | 1.195 |
| w30 | 4 | -0.014314 | 0.811 |
| w31 | 8 | -0.014694 | -3.42 |
| w32 | 8 | -0.025157 | 1.665 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.020578 | 4.713 |
| w22 | 6 | 0.027482 | 7.262 |
| w23 | 10 | 0.012333 | -6.0 |
| w24 | 11 | 0.035349 | 12.929 |
| w25 | 2 | 0.039873 | 0.219 |
| w26 | 4 | 0.053718 | -1.404 |
| w27 | 18 | 0.041524 | 7.828 |
| w28 | 8 | 0.033992 | -2.947 |
| w29 | 5 | 0.034751 | -8.931 |
| w30 | 4 | -0.073177 | -4.054 |
| w31 | 4 | -0.048595 | 0.287 |
| w32 | 10 | -0.007949 | -0.774 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 12 | -0.011027 | -4.244 |
| w17 | 7 | 0.024415 | -5.455 |
| w18 | 8 | 0.026286 | 0.885 |
| w19 | 4 | 0.019225 | 2.249 |
| w20 | 6 | -0.009843 | -2.744 |
| w21 | 6 | -0.024416 | 5.055 |
| w22 | 8 | 0.055373 | 1.105 |
| w23 | 6 | -0.015774 | -8.992 |
| w24 | 9 | 0.020739 | 14.782 |
| w25 | 6 | 0.002225 | 0.461 |
| w26 | 2 | 0.08391 | 0.262 |
| w27 | 10 | -0.03 | -6.365 |
| w28 | 3 | 0.098196 | 0.59 |
| w29 | 8 | 0.003482 | -7.717 |
| w30 | 4 | 0.016109 | -0.927 |
| w31 | 8 | -0.087756 | -6.243 |
| w32 | 12 | 0.007751 | -6.191 |

