# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | -0.008359 | 10.952 |
| w22 | 9 | -0.113441 | -9.214 |
| w23 | 2 | -0.041039 | -0.945 |
| w24 | 13 | 0.198955 | 20.738 |
| w25 | 5 | -0.004328 | -3.023 |
| w26 | 6 | 0.133988 | -2.094 |
| w27 | 5 | -0.039732 | -3.397 |
| w28 | 2 | 0.262905 | 9.133 |
| w29 | 2 | 0.092489 | 6.526 |
| w30 | 7 | 0.081921 | -28.653 |
| w31 | 8 | 0.096045 | 2.843 |
| w32 | 5 | 0.149458 | 19.262 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.007464 | -6.572 |
| w21 | 0 | 0.059884 | 0.0 |
| w22 | 8 | 0.067236 | -8.713 |
| w23 | 2 | 0.009199 | -2.69 |
| w24 | 8 | 0.028296 | -0.243 |
| w25 | 4 | -0.109562 | 11.599 |
| w26 | 5 | -0.076999 | -5.218 |
| w27 | 12 | 0.051639 | 32.859 |
| w28 | 2 | -0.012012 | -2.809 |
| w29 | 7 | -0.046937 | 6.765 |
| w30 | 3 | 0.042318 | 0.424 |
| w31 | 6 | -0.048857 | -2.774 |
| w32 | 8 | 0.090749 | -5.511 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | 0.097621 | -9.496 |
| w22 | 7 | -0.011628 | 10.117 |
| w23 | 10 | -0.131876 | -18.765 |
| w24 | 8 | 0.079602 | 22.773 |
| w25 | 8 | 0.059119 | -6.561 |
| w26 | 5 | 0.006117 | 6.39 |
| w27 | 9 | -0.00111 | -8.546 |
| w28 | 6 | 0.049265 | 1.348 |
| w29 | 8 | -0.05146 | 8.602 |
| w30 | 7 | 0.042288 | -1.606 |
| w31 | 10 | -0.164051 | -22.667 |
| w32 | 5 | -0.24096 | -14.791 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 14 | 0.240002 | 21.178 |
| w17 | 5 | -0.043151 | 1.504 |
| w18 | 6 | 0.495996 | 154.422 |
| w19 | 2 | 0.080964 | -3.856 |
| w20 | 6 | 0.071753 | 31.992 |
| w21 | 1 | 0.116908 | 3.059 |
| w22 | 10 | -0.021045 | -15.958 |
| w23 | 2 | -0.117711 | -3.292 |
| w24 | 10 | -0.02955 | -1.868 |
| w25 | 4 | 0.027569 | -5.544 |
| w26 | 2 | -0.002883 | -0.436 |
| w27 | 5 | 0.044134 | 1.277 |
| w28 | 3 | 0.24356 | 2.669 |
| w29 | 6 | 0.022469 | 3.362 |
| w30 | 5 | -0.03595 | -5.494 |
| w31 | 4 | -0.03641 | 4.029 |
| w32 | 7 | -0.052592 | -4.199 |

