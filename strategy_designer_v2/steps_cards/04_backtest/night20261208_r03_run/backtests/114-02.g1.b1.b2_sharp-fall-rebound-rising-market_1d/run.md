# Backtest of 114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.039065 | -2.147 |
| w11 | 44 | 0.139306 | 11.359 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.121386 | -16.802 |
| w14 | 8 | -0.000156 | -1.868 |
| w15 | 8 | -0.069137 | -13.091 |
| w16 | 48 | 0.093079 | 43.366 |
| w17 | 11 | 0.294044 | 45.929 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.13792 | -24.622 |
| w23 | 27 | -0.063168 | -0.132 |
| w24 | 52 | 0.116275 | 23.31 |
| w25 | 41 | 0.006778 | 1.896 |
| w26 | 24 | 0.052206 | -6.508 |
| w27 | 13 | -0.097395 | -9.928 |
| w28 | 12 | -0.044348 | -11.535 |
| w29 | 26 | -0.004529 | -0.053 |
| w30 | 29 | -0.069641 | -16.491 |
| w31 | 16 | -0.050929 | -12.433 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | -0.04975 | -18.288 |
| w14 | 16 | 0.253728 | 55.517 |
| w15 | 45 | 0.005958 | -9.78 |
| w16 | 48 | 0.062521 | 33.501 |
| w17 | 10 | 0.216671 | 26.228 |
| w18 | 46 | 0.118803 | 25.772 |
| w19 | 8 | 0.052537 | 0.636 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.104901 | 13.66 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.174374 | 22.527 |
| w25 | 42 | 0.074492 | -2.651 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.140959 | -13.775 |
| w28 | 13 | -0.097981 | -10.614 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 56 | 0.168469 | 71.76 |
| w7 | 33 | 0.088966 | 13.663 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 40 | -0.073464 | -16.368 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | -0.128094 | -20.865 |
| w14 | 36 | 0.320214 | 101.145 |
| w15 | 49 | 0.156556 | 42.838 |
| w16 | 45 | 0.074674 | 45.986 |
| w17 | 10 | 0.043374 | 9.42 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.050166 | -3.211 |
| w20 | 1 | -0.098493 | -1.399 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | 0.001229 | -5.827 |
| w23 | 14 | 0.076492 | 1.89 |
| w24 | 26 | 0.109084 | 10.874 |
| w25 | 1 | -0.144092 | -14.289 |
| w26 | 31 | 0.067587 | 14.391 |
| w27 | 17 | -0.011887 | -5.421 |
| w28 | 38 | 0.030226 | 10.042 |
| w29 | 41 | -0.129758 | -34.141 |
| w30 | 28 | -0.115144 | -11.549 |
| w31 | 13 | -0.038634 | -5.989 |
| w32 | 3 | 0.04696 | 2.195 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | 0.135396 | 12.516 |
| w18 | 27 | 0.041627 | 15.258 |
| w19 | 8 | -0.284522 | -27.28 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | 0.006775 | 5.947 |
| w23 | 4 | 0.035414 | -0.317 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | -0.057635 | -15.707 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.02368 | 1.739 |
| w28 | 16 | -0.1557 | -19.846 |
| w29 | 29 | 0.029161 | 2.103 |
| w30 | 7 | -0.056092 | -12.124 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.139713 | 8.081 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.095833 | -8.604 |
| w23 | 3 | 0.012171 | -0.524 |
| w24 | 14 | 0.158078 | 20.998 |
| w25 | 39 | -0.086911 | -25.757 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.136372 | -11.643 |
| w28 | 11 | -0.065383 | -10.409 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | -0.048693 | -4.65 |
| w16 | 51 | 0.139158 | 187.847 |
| w17 | 48 | 0.014058 | -2.281 |
| w18 | 3 | -0.184656 | -9.927 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.069986 | -6.068 |
| w22 | 15 | -0.041786 | -7.075 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.093039 | 11.715 |
| w25 | 49 | -0.067844 | -4.516 |
| w26 | 24 | 0.035867 | -2.919 |
| w27 | 21 | -0.097049 | -1.786 |
| w28 | 27 | -0.064337 | -17.965 |
| w29 | 2 | 0.013441 | 0.636 |
| w30 | 16 | -0.075867 | -16.56 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.136105 | -14.767 |
| w23 | 4 | 0.007277 | -1.452 |
| w24 | 10 | -0.026758 | 4.015 |
| w25 | 48 | 0.101472 | 12.73 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | -0.060415 | -2.753 |
| w28 | 10 | -0.170167 | -23.063 |
| w29 | 2 | 0.018055 | 0.672 |
| w30 | 17 | -0.108503 | -17.89 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 44 | -0.080837 | -9.524 |
| w3 | 21 | 0.019139 | -10.735 |
| w4 | 24 | -0.044071 | 5.649 |
| w5 | 40 | -0.066302 | 11.365 |
| w6 | 54 | 0.042733 | 29.813 |
| w7 | 27 | -0.1544 | -19.469 |
| w8 | 1 | 0.016129 | 0.093 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.079758 | -6.652 |
| w11 | 38 | 0.006468 | 2.387 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | -0.307247 | -44.321 |
| w14 | 47 | 0.110485 | 47.419 |
| w15 | 42 | 0.031238 | 14.561 |
| w16 | 41 | 0.082435 | 52.736 |
| w17 | 33 | 0.094695 | 30.728 |
| w18 | 51 | 0.082496 | 10.518 |
| w19 | 2 | -0.051735 | -3.483 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 39 | 0.001302 | 10.762 |
| w23 | 52 | 0.118017 | 4.915 |
| w24 | 15 | 0.188455 | 33.172 |
| w25 | 48 | 0.012231 | 6.609 |
| w26 | 28 | 0.082583 | 9.092 |
| w27 | 13 | -0.038978 | -1.686 |
| w28 | 14 | 0.010089 | -6.58 |
| w29 | 14 | 0.042611 | 17.147 |
| w30 | 29 | -0.115594 | -24.598 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.135969 | -21.563 |
| w14 | 47 | 0.231905 | 82.537 |
| w15 | 35 | -0.00142 | -1.853 |
| w16 | 46 | 0.026428 | 39.995 |
| w17 | 45 | 0.152987 | 62.663 |
| w18 | 37 | 0.068194 | -7.617 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.074583 | -5.38 |
| w23 | 20 | 0.094351 | 6.199 |
| w24 | 17 | 0.028797 | 13.107 |
| w25 | 40 | 0.057977 | -5.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.114108 | -7.424 |
| w28 | 23 | -0.059534 | -15.611 |
| w29 | 5 | 0.043576 | 2.527 |
| w30 | 15 | -0.027594 | -17.378 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 51 | -0.041313 | 28.675 |
| w17 | 30 | 0.206012 | 24.636 |
| w18 | 26 | 0.070526 | 1.052 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.031812 | -2.708 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.091783 | -13.985 |
| w23 | 45 | 0.034347 | 9.413 |
| w24 | 38 | 0.033732 | 15.715 |
| w25 | 39 | -0.109844 | -24.355 |
| w26 | 21 | -0.223026 | -29.461 |
| w27 | 46 | -0.076167 | -15.05 |
| w28 | 53 | 0.007454 | 4.965 |
| w29 | 46 | 0.073406 | 25.438 |
| w30 | 25 | -0.010745 | -14.5 |
| w31 | 13 | -0.031025 | -1.733 |
| w32 | 41 | -0.189831 | -27.231 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.016574 | -1.434 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 33 | -0.102626 | -11.96 |
| w23 | 16 | 0.046927 | -3.441 |
| w24 | 19 | 0.09073 | 16.166 |
| w25 | 56 | 0.016814 | 4.288 |
| w26 | 17 | 0.119972 | 6.19 |
| w27 | 12 | -0.186665 | -19.479 |
| w28 | 6 | -0.029147 | -7.223 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 40 | 0.094577 | 28.377 |
| w23 | 4 | 0.024539 | 0.611 |
| w24 | 18 | 0.187934 | 29.64 |
| w25 | 38 | -0.078415 | -26.966 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.094519 | -7.704 |
| w28 | 20 | -0.012204 | -10.932 |
| w29 | 4 | -0.007346 | -0.385 |
| w30 | 18 | 0.022563 | -7.025 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27758 coin-days, 4344 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 406 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 186 | 36.0 | 49.4 | 4344 | 0.170 % |
| choppy | 21.4 % | 241 | 21.0 | 24.7 | 0 | - |
| falling | 45.5 % | 207 | 61.0 | 61.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.1 % | 200 | 58.5 | 61.2 | 1238 | 0.083 % |
| agitated | 30.2 % | 162 | 45.5 | 51.7 | 1891 | 0.155 % |
| unknown | 25.7 % | 237 | 19.0 | 30.1 | 1215 | 0.282 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 98 | 19.0 | 27.9 | 1238 | 0.083 % |
| rising agitated | 14.1 % | 99 | 31.0 | 39.5 | 1891 | 0.155 % |
| choppy calm | 10.4 % | 133 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 5.5 % | 85 | 19.0 | 17.9 | 0 | - |
| falling calm | 23.9 % | 156 | 30.0 | 42.5 | 0 | - |
| falling agitated | 10.6 % | 85 | 32.0 | 34.7 | 0 | - |
| unknown | 25.7 % | 237 | 19.0 | 30.1 | 1215 | 0.282 % |
