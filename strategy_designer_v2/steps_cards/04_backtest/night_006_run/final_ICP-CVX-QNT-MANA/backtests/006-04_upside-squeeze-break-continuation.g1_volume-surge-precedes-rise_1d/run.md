# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | -0.121994 | -25.612 |
| w22 | 34 | -0.00501 | 15.007 |
| w23 | 21 | -0.060752 | -22.233 |
| w24 | 41 | 0.130534 | 103.251 |
| w25 | 19 | 0.172227 | 31.388 |
| w26 | 20 | 0.117556 | 7.17 |
| w27 | 28 | 0.07919 | 25.745 |
| w28 | 21 | -0.030992 | -9.092 |
| w29 | 28 | -0.062365 | -11.72 |
| w30 | 24 | 0.197172 | 39.095 |
| w31 | 18 | -0.119365 | -10.207 |
| w32 | 31 | -0.105943 | -10.127 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 16 | 0.107798 | 4.596 |
| w21 | 20 | 0.028671 | -2.3 |
| w22 | 26 | 0.137855 | 28.165 |
| w23 | 23 | 0.015964 | -13.511 |
| w24 | 34 | 0.134396 | 25.808 |
| w25 | 30 | 0.063417 | 4.923 |
| w26 | 16 | 0.119238 | 35.293 |
| w27 | 31 | 0.046357 | 19.483 |
| w28 | 31 | 0.050411 | 3.539 |
| w29 | 14 | 0.113484 | 23.008 |
| w30 | 20 | 0.041253 | -0.073 |
| w31 | 14 | 0.045081 | 9.337 |
| w32 | 37 | -0.114965 | -18.857 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 33 | -0.040137 | -2.787 |
| w22 | 17 | 0.064055 | 5.449 |
| w23 | 16 | -0.109973 | -10.317 |
| w24 | 49 | -0.013195 | 17.398 |
| w25 | 24 | 0.075502 | 4.313 |
| w26 | 19 | 0.171899 | 10.033 |
| w27 | 34 | 0.16292 | 63.467 |
| w28 | 22 | -0.089112 | -13.38 |
| w29 | 24 | -0.002799 | 3.26 |
| w30 | 48 | 0.061042 | 3.615 |
| w31 | 27 | 0.035639 | -1.516 |
| w32 | 31 | -0.040884 | -12.889 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 29 | 0.03682 | 54.12 |
| w17 | 21 | -0.028798 | -2.668 |
| w18 | 13 | 0.315963 | 111.556 |
| w19 | 19 | 0.087343 | 0.945 |
| w20 | 22 | 0.044786 | -13.191 |
| w21 | 25 | -0.075621 | -31.949 |
| w22 | 25 | 0.187318 | 59.337 |
| w23 | 20 | -0.267087 | -38.944 |
| w24 | 32 | 0.0419 | 37.018 |
| w25 | 18 | 0.171534 | 29.623 |
| w26 | 26 | 0.035385 | -3.94 |
| w27 | 26 | 0.012815 | 16.125 |
| w28 | 29 | 0.133255 | 10.867 |
| w29 | 25 | -0.043949 | -5.821 |
| w30 | 31 | 0.075655 | -4.671 |
| w31 | 21 | -0.049628 | -18.957 |
| w32 | 17 | -0.141401 | -23.831 |

