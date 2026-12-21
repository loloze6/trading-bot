# Backtest of 136-01_choppy-market-fall-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/136-01_choppy-market-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 20 | 0.05339 | 11.542 |
| w8 | 12 | -0.07794 | -15.017 |
| w9 | 32 | -0.092598 | -12.81 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | 0.049843 | -2.922 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | -0.084509 | -17.948 |
| w14 | 7 | 0.102848 | 4.596 |
| w15 | 7 | 0.025152 | -0.231 |
| w16 | 24 | -0.056533 | 13.399 |
| w17 | 22 | 0.141376 | 34.704 |
| w18 | 51 | 0.092721 | 12.809 |
| w19 | 6 | 0.000503 | -3.691 |
| w21 | 9 | -0.019857 | 3.53 |
| w22 | 50 | 0.1195 | 31.827 |
| w23 | 0 | None | 0.0 |
| w24 | 34 | -0.003821 | 11.735 |
| w25 | 44 | 0.050025 | -12.192 |
| w26 | 23 | -0.064519 | -11.707 |
| w27 | 52 | -0.024354 | 31.922 |
| w28 | 14 | 0.172853 | 11.644 |
| w29 | 13 | -0.092527 | 3.307 |
| w30 | 19 | 4.8e-05 | -1.742 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.009281 | -3.97 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | 0.010299 | -11.105 |
| w14 | 9 | -0.062932 | -4.667 |
| w15 | 7 | 0.301091 | 30.239 |
| w16 | 5 | -0.041919 | 2.86 |
| w17 | 27 | -0.007187 | 1.186 |
| w18 | 11 | 0.020915 | 16.745 |
| w19 | 55 | 0.133467 | 1.382 |
| w20 | 0 | None | 0.0 |
| w21 | 33 | -0.034051 | -15.296 |
| w22 | 41 | 0.040549 | -15.94 |
| w23 | 11 | 0.112937 | -2.235 |
| w24 | 16 | -0.008429 | 18.514 |
| w25 | 12 | -0.123025 | -11.298 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.223516 | 21.585 |
| w28 | 9 | -0.048953 | -0.821 |
| w29 | 26 | -0.053179 | -12.941 |
| w30 | 20 | 0.045932 | -6.16 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | -0.177556 | -36.966 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 24 | 0.064634 | 25.45 |
| w7 | 27 | 0.191011 | 0.543 |
| w8 | 14 | 0.044094 | -6.045 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 28 | 0.089111 | 3.349 |
| w12 | 0 | None | 0.0 |
| w13 | 28 | -0.00285 | -3.842 |
| w14 | 15 | 0.129093 | 23.441 |
| w15 | 45 | 0.177885 | 32.405 |
| w16 | 17 | -0.00342 | 14.671 |
| w17 | 30 | 0.148709 | 10.598 |
| w18 | 31 | -0.033763 | -2.078 |
| w19 | 39 | -0.0385 | -7.255 |
| w20 | 8 | 0.087387 | -8.91 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.210977 | 29.032 |
| w25 | 46 | 0.046118 | -4.193 |
| w26 | 28 | -0.019442 | -3.582 |
| w27 | 24 | -0.053063 | 1.732 |
| w28 | 11 | 0.012032 | 2.342 |
| w29 | 51 | 0.009487 | 27.778 |
| w30 | 2 | -0.014205 | 8.717 |
| w31 | 28 | -0.021625 | -6.115 |
| w32 | 31 | 0.181176 | 32.372 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 11 | 0.179734 | 7.946 |
| w23 | 46 | 0.123103 | 20.548 |
| w24 | 18 | 0.236078 | 62.978 |
| w25 | 22 | 0.027539 | 15.821 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.058607 | 0.655 |
| w28 | 12 | -0.0169 | -4.078 |
| w29 | 19 | -0.078459 | -2.805 |
| w30 | 14 | 0.058845 | 2.828 |
| w31 | 0 | None | 0.0 |
| w32 | 24 | 0.010525 | 1.544 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 20 | 0.139185 | 11.355 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.211504 | 24.129 |
| w23 | 28 | -0.058415 | -19.669 |
| w24 | 7 | 0.062668 | 18.529 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.065529 | -4.214 |
| w27 | 7 | 0.064455 | 22.833 |
| w28 | 10 | -0.14157 | -14.944 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.064647 | -6.441 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | 0.00305 | 40.958 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.068804 | 6.979 |
| w18 | 25 | -0.024282 | -5.989 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 27 | 0.017104 | 1.772 |
| w22 | 33 | 0.054946 | 7.235 |
| w23 | 27 | -0.100937 | -26.413 |
| w24 | 8 | 0.040179 | 7.448 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | -0.093533 | -26.796 |
| w27 | 8 | -0.014872 | 17.667 |
| w28 | 13 | 0.002397 | 4.033 |
| w29 | 20 | 0.008201 | 5.502 |
| w30 | 12 | 0.013214 | -0.433 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.014258 | -7.733 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.098052 | 12.811 |
| w18 | 33 | 0.039768 | 8.67 |
| w19 | 1 | -0.033018 | -3.224 |
| w20 | 61 | 0.228835 | 11.853 |
| w21 | 4 | -0.075691 | -0.795 |
| w22 | 26 | 0.174286 | 20.629 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.063732 | 0.927 |
| w26 | 35 | 0.072917 | 46.3 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.20171 | 12.605 |
| w31 | 23 | -0.120507 | -10.848 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.039416 | -7.428 |
| w24 | 9 | 0.08117 | 30.77 |
| w25 | 0 | None | 0.0 |
| w26 | 34 | -0.052892 | -8.887 |
| w27 | 19 | 0.01679 | 11.508 |
| w28 | 21 | -0.059435 | -17.936 |
| w29 | 20 | 0.007413 | 4.397 |
| w30 | 30 | -0.10925 | -20.691 |
| w31 | 0 | None | 0.0 |
| w32 | 26 | 0.035664 | 25.238 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.253161 | 35.673 |
| w2 | 26 | 0.072832 | 10.114 |
| w3 | 39 | 0.081803 | 6.612 |
| w4 | 46 | -0.066194 | 8.262 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 16 | 0.044911 | 1.754 |
| w8 | 14 | -0.090261 | -18.97 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.123564 | 20.052 |
| w11 | 9 | -0.042013 | -5.682 |
| w12 | 0 | None | 0.0 |
| w13 | 28 | 0.030016 | -5.136 |
| w14 | 11 | 0.125913 | 10.569 |
| w15 | 34 | 0.050586 | 21.866 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.052502 | 7.401 |
| w18 | 32 | -0.081127 | -8.082 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 15 | 0.018014 | -1.416 |
| w22 | 11 | 0.237062 | 47.425 |
| w23 | 46 | -0.030045 | 12.621 |
| w24 | 16 | 0.024945 | -5.342 |
| w25 | 21 | 0.044687 | -6.425 |
| w26 | 11 | -0.01038 | -6.177 |
| w27 | 20 | -0.036652 | 2.796 |
| w28 | 14 | 0.085105 | 2.36 |
| w29 | 26 | 0.001026 | 0.421 |
| w30 | 24 | -0.049557 | -7.547 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.041982 | -6.513 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | -0.102506 | -13.78 |
| w19 | 15 | -0.043704 | -8.501 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.064331 | -24.534 |
| w22 | 39 | 0.113582 | 31.024 |
| w23 | 39 | -0.093499 | -16.409 |
| w24 | 21 | 0.023861 | 0.488 |
| w25 | 15 | 0.11811 | -0.07 |
| w26 | 41 | -0.099349 | -13.493 |
| w27 | 2 | 0.157501 | -1.277 |
| w28 | 19 | 0.130569 | 25.945 |
| w29 | 26 | 0.088291 | 43.38 |
| w30 | 13 | -0.003126 | -7.527 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.004903 | -2.221 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 27 | 0.030876 | 2.181 |
| w14 | 8 | -0.032488 | 1.103 |
| w15 | 27 | 0.086565 | 41.886 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.044766 | 19.743 |
| w18 | 14 | -0.067439 | -1.341 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 39 | 0.043477 | 13.276 |
| w23 | 20 | -0.050196 | -26.884 |
| w24 | 8 | -0.019514 | 20.81 |
| w25 | 14 | 0.043594 | -0.976 |
| w26 | 4 | -0.015525 | -0.387 |
| w27 | 8 | -0.012014 | 2.994 |
| w28 | 35 | 0.053317 | 31.317 |
| w29 | 28 | -0.014698 | 7.903 |
| w30 | 7 | -0.0011 | -3.78 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.025642 | -7.647 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 29 | 0.219061 | 22.065 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.133805 | 3.806 |
| w11 | 0 | None | 0.0 |
| w12 | 31 | 0.08748 | 6.292 |
| w13 | 28 | 0.124028 | 6.525 |
| w14 | 5 | -0.180298 | -2.285 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 26 | 0.179356 | 12.181 |
| w18 | 33 | 0.031553 | 11.582 |
| w19 | 8 | -0.055497 | -6.281 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.072159 | 27.321 |
| w23 | 6 | -0.161824 | -14.669 |
| w24 | 15 | -0.004892 | 8.068 |
| w25 | 0 | None | 0.0 |
| w26 | 35 | 0.00012 | -1.363 |
| w27 | 23 | -0.0504 | -5.369 |
| w28 | 28 | 0.21763 | 18.385 |
| w29 | 3 | -0.039502 | -1.528 |
| w30 | 19 | -0.143124 | -23.205 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.063752 | 6.99 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 4421 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 37 | -0.738 % |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 4352 | 0.229 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 32 | 0.154 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 2025 | 0.240 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 1296 | 0.234 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 1100 | 0.170 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 17 | -0.652 % |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 7 | 0.139 % |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 1994 | 0.249 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 1277 | 0.242 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 14 | 0.046 % |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 12 | -0.624 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 1100 | 0.170 % |
