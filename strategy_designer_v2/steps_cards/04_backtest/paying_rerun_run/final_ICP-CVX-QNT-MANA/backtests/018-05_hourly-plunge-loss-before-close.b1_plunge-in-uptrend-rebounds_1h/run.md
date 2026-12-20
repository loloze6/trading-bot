# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.003828 | -11.122 |
| w22 | 52 | 0.013535 | 12.705 |
| w23 | 33 | 0.005144 | -12.627 |
| w24 | 55 | 0.03546 | 116.276 |
| w25 | 79 | 0.023791 | 3.35 |
| w26 | 24 | -0.031802 | -11.17 |
| w27 | 62 | 0.008799 | 36.634 |
| w28 | 8 | 0.031274 | -6.415 |
| w29 | 74 | 0.004077 | 8.355 |
| w30 | 17 | 0.032253 | 10.043 |
| w31 | 62 | 0.020765 | -26.623 |
| w32 | 54 | -0.010901 | -13.463 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 29 | 0.005452 | 7.388 |
| w21 | 18 | 0.006724 | -8.291 |
| w22 | 64 | -0.001273 | 30.424 |
| w23 | 23 | 0.012667 | -13.963 |
| w24 | 68 | 0.016663 | -10.375 |
| w25 | 24 | 0.054032 | 9.35 |
| w26 | 36 | -0.009791 | -20.471 |
| w27 | 49 | 0.024744 | 88.231 |
| w28 | 28 | 0.002022 | -2.217 |
| w29 | 50 | -0.017982 | -13.036 |
| w30 | 12 | -0.009561 | -19.838 |
| w31 | 63 | 0.009248 | -13.884 |
| w32 | 52 | -0.015409 | 32.437 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 52 | 0.041123 | 9.785 |
| w22 | 36 | 0.027553 | 23.551 |
| w23 | 28 | 0.006792 | -30.197 |
| w24 | 36 | 0.040417 | 0.98 |
| w25 | 42 | 0.036862 | -1.698 |
| w26 | 4 | 0.005376 | -0.607 |
| w27 | 68 | 0.03147 | 19.461 |
| w28 | 11 | 0.036956 | 1.819 |
| w29 | 79 | 0.010609 | 30.372 |
| w30 | 20 | 0.027697 | -1.581 |
| w31 | 64 | -0.017239 | -17.085 |
| w32 | 34 | -0.015616 | -21.194 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 69 | 0.030954 | 73.976 |
| w17 | 47 | 0.038233 | 21.455 |
| w18 | 46 | 0.002255 | 152.674 |
| w19 | 30 | 0.020322 | -9.1 |
| w20 | 41 | -0.003191 | -13.842 |
| w21 | 6 | 0.006052 | -28.593 |
| w22 | 60 | 0.024021 | 62.539 |
| w23 | 16 | 0.030019 | 0.797 |
| w24 | 51 | 0.013036 | 36.204 |
| w25 | 37 | 0.029615 | 6.779 |
| w26 | 30 | -0.0177 | -4.861 |
| w27 | 81 | 0.003822 | 40.095 |
| w28 | 16 | 0.043439 | 0.876 |
| w29 | 42 | 0.016906 | -2.154 |
| w30 | 38 | 0.016373 | -29.675 |
| w31 | 15 | 0.011396 | -25.393 |
| w32 | 33 | 0.036269 | -9.615 |

