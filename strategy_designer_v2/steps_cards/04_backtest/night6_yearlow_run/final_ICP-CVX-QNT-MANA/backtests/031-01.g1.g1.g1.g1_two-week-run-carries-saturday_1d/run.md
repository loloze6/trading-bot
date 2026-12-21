# Backtest of 031-01.g1.g1.g1.g1_two-week-run-carries-saturday_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g1_two-week-run-carries-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 15 | -0.074352 | -9.914 |
| w22 | 14 | 0.126468 | 12.896 |
| w23 | 14 | 0.040593 | 0.558 |
| w24 | 18 | 0.350839 | 56.269 |
| w25 | 14 | 0.010629 | 0.356 |
| w26 | 17 | -0.019085 | -5.996 |
| w27 | 16 | 0.022612 | 0.156 |
| w28 | 15 | -0.016864 | -2.539 |
| w29 | 16 | -0.021041 | -5.053 |
| w30 | 13 | 0.012488 | 0.565 |
| w31 | 16 | -0.06218 | -9.646 |
| w32 | 15 | -0.157931 | -23.919 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 15 | 0.075643 | 7.984 |
| w21 | 16 | 0.006065 | -1.447 |
| w22 | 12 | 0.023609 | 1.447 |
| w23 | 15 | 0.031679 | 2.33 |
| w24 | 14 | 0.008939 | -3.503 |
| w25 | 16 | 0.088251 | 5.3 |
| w26 | 17 | -0.006752 | -3.102 |
| w27 | 16 | 0.050115 | 15.832 |
| w28 | 16 | 0.021551 | -0.652 |
| w29 | 13 | 0.136361 | 12.413 |
| w30 | 16 | -0.020566 | -2.578 |
| w31 | 14 | 0.026605 | 0.391 |
| w32 | 13 | 0.031358 | -1.484 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | 0.074503 | 5.49 |
| w22 | 15 | -0.112803 | -16.321 |
| w23 | 14 | -0.057385 | -11.625 |
| w24 | 15 | 0.070432 | -3.04 |
| w25 | 14 | -0.002141 | -4.404 |
| w26 | 17 | 0.018219 | 0.059 |
| w27 | 17 | 0.103801 | 11.957 |
| w28 | 14 | -0.089524 | -7.571 |
| w29 | 14 | 0.110182 | 6.865 |
| w30 | 15 | -0.118164 | -16.286 |
| w31 | 13 | -0.009128 | -2.555 |
| w32 | 17 | -0.093542 | -17.982 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 17 | 0.13293 | 23.149 |
| w17 | 15 | 0.105333 | 8.369 |
| w18 | 17 | 0.362029 | 68.531 |
| w19 | 16 | 0.132093 | 15.589 |
| w20 | 14 | 0.006517 | 0.918 |
| w21 | 16 | -0.005822 | -0.375 |
| w22 | 14 | 0.057698 | 3.997 |
| w23 | 16 | 0.129064 | 13.048 |
| w24 | 14 | 0.116127 | 9.051 |
| w25 | 14 | 0.140431 | 12.093 |
| w26 | 18 | 0.005776 | -3.131 |
| w27 | 15 | 0.18268 | 29.62 |
| w28 | 14 | 0.059981 | 3.461 |
| w29 | 15 | 0.013693 | -1.369 |
| w30 | 14 | 0.019054 | 1.646 |
| w31 | 16 | 0.009408 | -2.619 |
| w32 | 16 | -0.100314 | -14.506 |

