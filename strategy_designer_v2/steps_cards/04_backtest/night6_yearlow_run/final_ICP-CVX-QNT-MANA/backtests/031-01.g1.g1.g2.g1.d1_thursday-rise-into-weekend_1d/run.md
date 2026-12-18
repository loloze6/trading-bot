# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.163811 | 2.964 |
| w22 | 15 | 0.020415 | 11.542 |
| w23 | 3 | -0.070875 | -1.771 |
| w24 | 22 | 0.032116 | 111.758 |
| w25 | 10 | -0.199908 | -18.232 |
| w26 | 8 | 0.061189 | 2.462 |
| w27 | 17 | 0.319089 | 30.428 |
| w28 | 6 | -0.025543 | -3.45 |
| w29 | 9 | -0.186853 | -14.526 |
| w30 | 5 | 0.002549 | -9.145 |
| w31 | 12 | -0.05983 | -13.026 |
| w32 | 10 | 0.130117 | 1.022 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | 0.014414 | -0.734 |
| w21 | 10 | 0.082211 | 1.758 |
| w22 | 17 | 0.175557 | 20.74 |
| w23 | 8 | 0.002747 | -4.586 |
| w24 | 12 | 0.178383 | 20.031 |
| w25 | 8 | 0.026886 | 4.286 |
| w26 | 8 | -0.105261 | -4.841 |
| w27 | 15 | 0.0867 | 39.269 |
| w28 | 10 | -0.029052 | -4.132 |
| w29 | 10 | 0.00849 | 14.784 |
| w30 | 3 | -0.38497 | -12.641 |
| w31 | 16 | 0.016363 | 13.093 |
| w32 | 12 | -0.122785 | -10.1 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | 0.188843 | 23.162 |
| w22 | 12 | 0.145369 | 0.566 |
| w23 | 8 | 0.013108 | -9.276 |
| w24 | 10 | -0.095049 | 0.069 |
| w25 | 9 | -0.079186 | -23.043 |
| w26 | 7 | 0.129856 | 1.281 |
| w27 | 15 | 0.171798 | 28.791 |
| w28 | 4 | -0.059105 | -2.414 |
| w29 | 13 | -0.096039 | -1.191 |
| w30 | 5 | -0.307229 | -25.948 |
| w31 | 12 | 0.04056 | -4.553 |
| w32 | 11 | 0.080863 | 0.593 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 22 | 0.084511 | 43.288 |
| w17 | 14 | 0.044258 | 4.533 |
| w18 | 13 | 0.160259 | 131.025 |
| w19 | 5 | -0.121623 | -7.379 |
| w20 | 8 | -0.038453 | 0.812 |
| w21 | 2 | 0.218846 | 7.702 |
| w22 | 10 | 0.3336 | 59.69 |
| w23 | 6 | -0.074493 | 0.32 |
| w24 | 15 | -0.054474 | 14.314 |
| w25 | 10 | -0.00975 | 0.646 |
| w26 | 10 | 0.125417 | 3.006 |
| w27 | 15 | 0.142235 | 54.404 |
| w28 | 6 | 0.036866 | 0.42 |
| w29 | 12 | -0.0213 | -2.515 |
| w30 | 6 | -0.352118 | -20.14 |
| w31 | 12 | 0.041774 | -1.462 |
| w32 | 8 | 0.050816 | -8.297 |

