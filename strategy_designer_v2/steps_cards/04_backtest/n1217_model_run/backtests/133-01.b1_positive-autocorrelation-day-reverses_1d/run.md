# Backtest of 133-01.b1_positive-autocorrelation-day-reverses_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/133-01.b1_positive-autocorrelation-day-reverses_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 819 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 23 | 0.051657 | -0.327 |
| w13 | 16 | 0.02017 | -4.921 |
| w14 | 1 | 0.043738 | 0.216 |
| w15 | 29 | 0.116512 | 18.162 |
| w16 | 69 | 0.123509 | 22.332 |
| w17 | 30 | 0.093158 | 8.45 |
| w18 | 2 | 0.110763 | 0.481 |
| w19 | 40 | 0.082325 | 11.593 |
| w21 | 0 | 0.346715 | 0.0 |
| w22 | 0 | 0.036197 | 0.0 |
| w23 | 0 | -0.001412 | 0.0 |
| w24 | 5 | 0.140362 | 2.026 |
| w25 | 0 | None | 0.0 |
| w26 | 40 | -0.017982 | -7.233 |
| w27 | 87 | -0.251703 | -71.492 |
| w28 | 55 | 0.002434 | -2.84 |
| w29 | 34 | 0.017908 | -1.321 |
| w30 | 26 | 0.114503 | 4.735 |
| w31 | 27 | 0.019736 | -10.673 |
| w32 | 91 | -0.140066 | -49.586 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | 0.072793 | 3.295 |
| w19 | 16 | 0.281505 | 9.1 |
| w20 | 9 | 0.000406 | 0.101 |
| w21 | 59 | 0.121277 | 9.968 |
| w22 | 15 | -0.03406 | -5.92 |
| w23 | 3 | 0.171228 | 1.097 |
| w24 | 62 | -0.012007 | -27.311 |
| w25 | 6 | 0.084939 | 2.142 |
| w26 | 43 | 0.134282 | 6.142 |
| w27 | 98 | -0.037635 | -30.238 |
| w28 | 49 | -0.039011 | -10.607 |
| w29 | 108 | -0.096595 | -38.601 |
| w30 | 13 | 0.097184 | 3.627 |
| w31 | 31 | 0.00361 | -7.691 |
| w32 | 47 | 0.157126 | 24.143 |

- ZECUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | None | 0.0 |
| w12 | 39 | -0.037743 | -13.957 |
| w13 | 15 | 0.151194 | 9.616 |
| w14 | 2 | 0.071143 | 0.654 |
| w15 | 3 | 0.092034 | 3.355 |
| w16 | 12 | 0.13536 | 10.21 |
| w17 | 17 | 0.235738 | 26.863 |
| w18 | 25 | 0.199311 | 21.589 |
| w19 | 60 | 0.019827 | -2.336 |
| w20 | 13 | -0.003603 | -1.599 |
| w21 | 49 | 0.223673 | 21.472 |
| w22 | 17 | 0.057732 | 2.263 |
| w23 | 14 | 0.002895 | -0.609 |
| w24 | 42 | -0.007828 | -9.114 |
| w25 | 41 | 0.150788 | 12.141 |
| w26 | 55 | 0.032956 | 4.045 |
| w27 | 84 | -0.076388 | -39.348 |
| w28 | 46 | 0.124389 | 13.548 |
| w29 | 72 | -0.060103 | -14.544 |
| w30 | 95 | 0.018118 | -0.623 |
| w31 | 78 | -0.059684 | -18.87 |
| w32 | 82 | 0.012295 | -2.604 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 29 | 0.044222 | -3.028 |
| w28 | 51 | 0.064817 | 6.466 |
| w29 | 70 | -0.113949 | -35.28 |
| w30 | 61 | 0.117342 | 16.461 |
| w31 | 8 | 0.138692 | 6.771 |
| w32 | 51 | -0.005536 | -12.29 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 58 | 0.011583 | -9.766 |
| w24 | 55 | 0.072428 | -1.842 |
| w25 | 14 | 0.12347 | 11.436 |
| w26 | 6 | 0.006923 | 0.451 |
| w27 | 81 | -0.040363 | -21.556 |
| w28 | 54 | -0.032259 | -11.419 |
| w29 | 86 | 0.082453 | 6.473 |
| w30 | 19 | 0.155029 | 13.672 |
| w31 | 5 | 0.378332 | 12.689 |
| w32 | 50 | -0.003776 | -18.815 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 45 | -0.13543 | -47.986 |
| w22 | 0 | 0.009853 | 0.0 |
| w23 | 3 | 0.158726 | 5.536 |
| w24 | 25 | 0.066888 | 4.819 |
| w25 | 6 | -0.076685 | -14.168 |
| w26 | 41 | 0.084086 | 4.987 |
| w27 | 80 | -0.183295 | -65.424 |
| w28 | 46 | -0.00333 | -0.484 |
| w29 | 44 | -0.007815 | -7.008 |
| w30 | 25 | 0.069055 | 3.795 |
| w31 | 27 | 0.049277 | 1.659 |
| w32 | 82 | -0.107183 | -36.677 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.347639 | 15.649 |
| w22 | 0 | 0.004809 | 0.0 |
| w23 | 29 | 0.19617 | 12.152 |
| w24 | 2 | -0.013588 | -0.539 |
| w25 | 8 | -0.07895 | -9.952 |
| w26 | 75 | -0.016423 | -23.305 |
| w27 | 62 | -0.182457 | -69.709 |
| w28 | 13 | 0.082522 | 1.708 |
| w29 | 0 | -0.093583 | 0.0 |
| w30 | 1 | 0.024315 | 0.19 |
| w31 | 9 | 0.103481 | 3.634 |
| w32 | 56 | -0.133256 | -29.574 |

- NEARUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 42 | 0.168776 | 15.172 |
| w29 | 62 | 0.00412 | -8.409 |
| w30 | 65 | -0.093373 | -37.193 |
| w31 | 20 | 0.020354 | 1.637 |
| w32 | 77 | 0.030033 | -4.176 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 1 | 0.080389 | 2.192 |
| w5 | 35 | 0.09472 | 7.159 |
| w6 | 21 | 0.002893 | 2.161 |
| w7 | 36 | 0.091779 | 13.075 |
| w8 | 0 | None | 0.0 |
| w9 | 3 | 0.153841 | 2.902 |
| w10 | 10 | 0.04067 | 1.918 |
| w11 | 50 | 0.096479 | 9.669 |
| w12 | 38 | 0.087147 | 2.547 |
| w13 | 1 | 0.355445 | 14.096 |
| w14 | 0 | None | 0.0 |
| w15 | 25 | 0.105864 | 7.006 |
| w16 | 67 | 0.071767 | 4.814 |
| w17 | 26 | 0.086906 | 10.081 |
| w18 | 63 | 0.039156 | 1.276 |
| w19 | 43 | 0.097916 | 7.493 |
| w20 | 0 | 0.107498 | 0.0 |
| w21 | 37 | 0.119792 | 12.985 |
| w22 | 81 | 0.154123 | 19.55 |
| w23 | 16 | 0.018131 | 0.137 |
| w24 | 47 | 0.035826 | -1.141 |
| w25 | 9 | 0.067338 | 2.434 |
| w26 | 4 | 0.242802 | 11.523 |
| w27 | 40 | 0.050632 | 1.476 |
| w28 | 70 | -0.036162 | -11.093 |
| w29 | 14 | 0.125899 | 6.143 |
| w30 | 45 | 0.021692 | -0.729 |
| w31 | 15 | 0.077794 | 4.301 |
| w32 | 63 | 0.012328 | -7.192 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.050331 | -3.055 |
| w24 | 78 | 0.044549 | -11.791 |
| w25 | 11 | 0.169458 | 6.761 |
| w26 | 86 | -0.034479 | -22.541 |
| w27 | 50 | 0.020442 | -12.778 |
| w28 | 41 | 0.05459 | 5.667 |
| w29 | 38 | -0.027359 | -3.65 |
| w30 | 21 | 0.112193 | 2.793 |
| w31 | 23 | 0.120776 | 4.533 |
| w32 | 93 | 0.018683 | -6.237 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 16 | 0.095682 | 2.976 |
| w17 | 18 | 0.062477 | 6.325 |
| w18 | 25 | 0.099364 | 3.289 |
| w19 | 46 | 0.124346 | 10.133 |
| w20 | 2 | 0.095039 | 0.746 |
| w21 | 1 | 0.408205 | 16.461 |
| w22 | 32 | 0.097049 | 4.644 |
| w23 | 15 | 0.110832 | 6.445 |
| w24 | 75 | 0.017007 | -29.391 |
| w25 | 8 | 0.178158 | 8.099 |
| w26 | 27 | 0.127253 | 10.213 |
| w27 | 86 | -0.202395 | -65.118 |
| w28 | 55 | -0.105963 | -38.119 |
| w29 | 44 | -0.028323 | -6.714 |
| w30 | 54 | 0.055262 | 0.471 |
| w31 | 26 | 0.107846 | 7.105 |
| w32 | 71 | -0.227191 | -65.318 |

- BTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 819 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 53 | 0.014001 | -11.055 |
| w3 | 9 | 0.198718 | 6.417 |
| w4 | 80 | 0.084945 | 11.121 |
| w5 | 15 | 0.088009 | 9.743 |
| w6 | 40 | -0.184986 | -42.446 |
| w7 | 37 | -0.016046 | -4.442 |
| w8 | 7 | 0.086291 | 2.143 |
| w9 | 33 | 0.140504 | 14.56 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.041526 | 0.104 |
| w12 | 89 | 0.049305 | -0.788 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.129644 | 3.355 |
| w16 | 28 | 0.020906 | -0.191 |
| w17 | 2 | 0.241694 | 5.37 |
| w18 | 56 | 0.085536 | 7.7 |
| w19 | 51 | 0.055194 | 5.599 |
| w20 | 33 | 0.062108 | 9.301 |
| w21 | 9 | 0.32147 | 16.325 |
| w22 | 98 | -0.101262 | -43.818 |
| w23 | 17 | -0.042986 | -6.319 |
| w24 | 52 | 0.106273 | 8.869 |
| w25 | 7 | 0.155796 | 9.232 |
| w26 | 21 | -0.014951 | -4.859 |
| w27 | 71 | -0.056442 | -18.796 |
| w28 | 10 | 0.291278 | 16.287 |
| w29 | 41 | 0.102531 | 8.346 |
| w30 | 58 | 0.001508 | -8.177 |
| w31 | 18 | -0.015586 | -14.875 |
| w32 | 64 | -0.019789 | -14.182 |


## The regime (common/regime.md, A regime's measures)

23254 coin-days, 7945 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 356 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.2 % | 161 | 37.0 | 49.3 | 2843 | -0.091 % |
| choppy | 23.5 % | 217 | 22.0 | 25.2 | 1984 | -0.039 % |
| falling | 42.4 % | 169 | 47.0 | 58.3 | 3118 | -0.099 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 339 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.2 % | 179 | 67.0 | 62.6 | 3727 | -0.114 % |
| agitated | 33.4 % | 150 | 40.0 | 51.7 | 2596 | -0.057 % |
| unknown | 18.4 % | 201 | 19.0 | 21.3 | 1622 | -0.044 % |

**Regime**: false changes 67 of 624 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.7 % | 89 | 20.0 | 30.4 | 807 | 0.006 % |
| rising agitated | 17.0 % | 99 | 27.0 | 40.0 | 1542 | -0.134 % |
| choppy calm | 11.8 % | 127 | 19.0 | 21.6 | 967 | -0.088 % |
| choppy agitated | 7.4 % | 85 | 19.0 | 20.3 | 565 | 0.046 % |
| falling calm | 24.8 % | 138 | 28.0 | 41.8 | 1953 | -0.177 % |
| falling agitated | 8.9 % | 76 | 23.5 | 27.4 | 489 | 0.066 % |
| unknown | 18.4 % | 201 | 19.0 | 21.3 | 1622 | -0.044 % |
