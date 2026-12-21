# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 8 | -0.071549 | -6.101 |
| w22 | 8 | 0.115673 | 13.14 |
| w23 | 5 | -0.028257 | -3.02 |
| w24 | 6 | 0.357447 | 51.353 |
| w25 | 8 | 0.143385 | 7.396 |
| w26 | 5 | 0.14437 | 8.162 |
| w27 | 8 | -0.048248 | -5.167 |
| w28 | 8 | -0.005596 | -2.044 |
| w29 | 5 | 0.180338 | 10.928 |
| w30 | 4 | 0.059467 | 0.259 |
| w31 | 9 | -0.097694 | -9.192 |
| w32 | 7 | -0.14036 | -15.506 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.070056 | 2.079 |
| w21 | 9 | -0.03536 | -4.953 |
| w22 | 9 | -0.069932 | -5.114 |
| w23 | 4 | -0.02722 | -3.667 |
| w24 | 9 | 0.031614 | 1.266 |
| w25 | 8 | 0.013174 | -0.711 |
| w26 | 5 | 0.053934 | 4.1 |
| w27 | 8 | 0.057347 | 11.056 |
| w28 | 9 | -0.038163 | -2.491 |
| w29 | 7 | 0.165812 | 14.458 |
| w30 | 5 | 0.012761 | -0.798 |
| w31 | 9 | 0.023473 | -0.211 |
| w32 | 8 | 0.089401 | 6.996 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | 0.009763 | 1.017 |
| w22 | 8 | -0.052 | -5.007 |
| w23 | 6 | -0.180892 | -13.053 |
| w24 | 6 | -0.068992 | -7.717 |
| w25 | 6 | -0.119372 | -11.761 |
| w26 | 7 | 0.045099 | -0.553 |
| w27 | 8 | 0.070273 | 6.161 |
| w28 | 8 | -0.034676 | -2.424 |
| w29 | 9 | 0.123684 | 7.708 |
| w30 | 3 | -0.043286 | -5.411 |
| w31 | 9 | -0.018027 | -4.374 |
| w32 | 6 | -0.084827 | -9.777 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 10 | 0.221153 | 31.449 |
| w17 | 8 | 0.00964 | 0.005 |
| w18 | 8 | 0.608825 | 67.801 |
| w19 | 5 | 0.141261 | 3.633 |
| w20 | 5 | 0.061443 | 2.068 |
| w21 | 8 | 0.075901 | 1.374 |
| w22 | 7 | 0.114589 | 8.918 |
| w23 | 3 | 0.088199 | 2.855 |
| w24 | 9 | 0.083902 | 9.099 |
| w25 | 7 | 0.062571 | 2.639 |
| w26 | 7 | 0.104684 | 3.691 |
| w27 | 8 | 0.075898 | 9.463 |
| w28 | 8 | 0.034649 | 1.629 |
| w29 | 7 | 0.15255 | 9.001 |
| w30 | 6 | 0.015824 | -1.202 |
| w31 | 10 | 0.010591 | -3.159 |
| w32 | 4 | -0.11928 | -10.379 |

