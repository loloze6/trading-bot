# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | -0.054719 | -3.355 |
| w22 | 28 | 0.001005 | 6.095 |
| w23 | 8 | -0.059684 | -5.846 |
| w24 | 30 | -0.059895 | 25.999 |
| w25 | 16 | -0.024861 | -6.912 |
| w26 | 8 | -0.023114 | -4.479 |
| w27 | 28 | -0.031061 | 10.78 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | 0.021142 | 0.989 |
| w30 | 5 | -0.075981 | 24.564 |
| w31 | 11 | 0.080427 | 10.387 |
| w32 | 21 | -0.123515 | -8.404 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.010762 | 0.981 |
| w21 | 7 | -0.005478 | 4.42 |
| w22 | 24 | 0.07895 | 7.194 |
| w23 | 7 | 0.062958 | -2.094 |
| w24 | 21 | -0.102718 | 2.238 |
| w25 | 12 | 0.086765 | 5.096 |
| w26 | 14 | 0.091464 | 31.241 |
| w27 | 23 | 0.119419 | 19.024 |
| w28 | 12 | 0.116613 | 0.657 |
| w29 | 20 | 0.011153 | -0.05 |
| w30 | 9 | 0.020103 | -6.344 |
| w31 | 21 | -0.054578 | -13.559 |
| w32 | 29 | -0.020755 | -7.254 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.014203 | -3.928 |
| w22 | 18 | 0.069755 | -2.488 |
| w23 | 12 | 0.001697 | -5.593 |
| w24 | 18 | -0.020833 | 32.239 |
| w25 | 12 | -0.012577 | 6.784 |
| w26 | 0 | 0.005678 | 0.0 |
| w27 | 28 | 0.095388 | 14.242 |
| w28 | 5 | -0.039898 | -3.848 |
| w29 | 28 | -0.024275 | 0.82 |
| w30 | 6 | -0.110494 | -3.753 |
| w31 | 14 | -0.057115 | -12.431 |
| w32 | 13 | -0.04587 | -16.952 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 35 | -0.104119 | 13.077 |
| w17 | 14 | -0.073601 | -3.389 |
| w18 | 20 | 0.110367 | 119.296 |
| w19 | 7 | 0.04549 | 2.292 |
| w20 | 11 | -0.024122 | -0.96 |
| w21 | 1 | -0.022719 | -7.287 |
| w22 | 20 | 0.018221 | 25.083 |
| w23 | 4 | 0.10917 | -1.102 |
| w24 | 30 | -0.023306 | -7.116 |
| w25 | 15 | -0.070994 | 7.318 |
| w26 | 5 | -0.039492 | -2.092 |
| w27 | 30 | 0.025184 | -4.657 |
| w28 | 8 | -0.009485 | -4.14 |
| w29 | 17 | -0.100319 | -5.053 |
| w30 | 12 | 0.026357 | 4.036 |
| w31 | 9 | -0.001359 | -9.384 |
| w32 | 14 | -0.002604 | 3.517 |

