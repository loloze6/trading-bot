# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 8 | 0.144187 | 12.038 |
| w22 | 1 | -0.065657 | -0.858 |
| w23 | 11 | 0.046156 | -1.607 |
| w24 | 5 | -0.039129 | -5.634 |
| w25 | 7 | 0.006893 | -6.774 |
| w26 | 16 | 0.126135 | 12.925 |
| w27 | 9 | 0.081382 | 15.051 |
| w28 | 23 | 0.009991 | -4.013 |
| w29 | 8 | 0.091092 | 10.283 |
| w30 | 8 | -0.039428 | -5.204 |
| w31 | 14 | 0.034869 | -1.513 |
| w32 | 10 | 0.041545 | 45.656 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | -0.152198 | -34.699 |
| w21 | 11 | 0.101159 | -18.175 |
| w22 | 3 | -0.028171 | 3.409 |
| w23 | 9 | -0.222655 | -18.625 |
| w24 | 9 | -0.041802 | 2.547 |
| w25 | 8 | 0.117582 | 14.291 |
| w26 | 9 | 0.056399 | 18.33 |
| w27 | 9 | -0.033641 | 13.42 |
| w28 | 17 | -0.024837 | -2.32 |
| w29 | 7 | 0.153762 | 9.313 |
| w30 | 7 | -0.186633 | -2.157 |
| w31 | 12 | 0.134098 | 25.118 |
| w32 | 10 | 0.026204 | -12.673 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.003575 | -14.733 |
| w22 | 9 | -0.012726 | 9.405 |
| w23 | 8 | -0.035091 | -3.213 |
| w24 | 11 | -0.080399 | -11.285 |
| w25 | 11 | 0.033365 | -6.456 |
| w26 | 13 | 0.149151 | 0.469 |
| w27 | 8 | 0.076768 | 20.997 |
| w28 | 13 | -0.037477 | 12.9 |
| w29 | 7 | 0.064007 | 5.0 |
| w30 | 6 | -0.101049 | -6.717 |
| w31 | 11 | 0.041445 | 4.331 |
| w32 | 16 | -0.05253 | 5.178 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.089308 | 0.606 |
| w18 | 3 | -0.080361 | -6.406 |
| w19 | 12 | 0.043416 | 9.509 |
| w20 | 9 | -0.044294 | -30.715 |
| w21 | 13 | -0.032638 | -4.925 |
| w22 | 7 | -0.044935 | 4.29 |
| w23 | 11 | -0.084646 | -16.273 |
| w24 | 6 | -0.091464 | 2.93 |
| w25 | 11 | 0.113508 | 7.752 |
| w26 | 13 | 0.061982 | 1.599 |
| w27 | 9 | -0.003181 | 17.264 |
| w28 | 17 | 0.07985 | 11.845 |
| w29 | 8 | 0.05051 | 5.088 |
| w30 | 7 | -0.103088 | -14.869 |
| w31 | 21 | 0.06045 | 0.738 |
| w32 | 11 | 0.011204 | -5.141 |

