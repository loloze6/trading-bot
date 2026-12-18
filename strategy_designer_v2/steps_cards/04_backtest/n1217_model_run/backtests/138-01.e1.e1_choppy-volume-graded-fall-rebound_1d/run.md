# Backtest of 138-01.e1.e1_choppy-volume-graded-fall-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/138-01.e1.e1_choppy-volume-graded-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | 0.031879 | -1.301 |
| w8 | 15 | -0.032179 | -3.474 |
| w9 | 36 | -0.055847 | -3.288 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | -0.039452 | -10.976 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | -0.053106 | -12.1 |
| w14 | 8 | 0.195478 | 7.331 |
| w15 | 6 | 0.089548 | 2.508 |
| w16 | 18 | -0.058883 | 3.913 |
| w17 | 26 | 0.137833 | 33.384 |
| w18 | 54 | 0.086945 | 10.359 |
| w19 | 6 | 0.018622 | 2.048 |
| w21 | 9 | -0.006014 | 1.675 |
| w22 | 53 | 0.130832 | 30.437 |
| w23 | 0 | None | 0.0 |
| w24 | 35 | 0.023126 | 0.178 |
| w25 | 46 | 0.037936 | 1.086 |
| w26 | 22 | -0.026522 | 11.768 |
| w27 | 52 | 0.003568 | 49.265 |
| w28 | 13 | 0.149026 | 7.587 |
| w29 | 17 | -0.104797 | 6.059 |
| w30 | 20 | -0.00148 | -0.533 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.008016 | -3.367 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 16 | 0.077607 | -0.213 |
| w14 | 7 | -0.001025 | 0.511 |
| w15 | 5 | 0.321748 | 21.034 |
| w16 | 3 | -0.072808 | -3.348 |
| w17 | 27 | 0.094447 | 12.195 |
| w18 | 15 | 0.043135 | 10.245 |
| w19 | 49 | 0.180051 | 6.671 |
| w20 | 0 | None | 0.0 |
| w21 | 32 | -0.068752 | -12.17 |
| w22 | 44 | 0.108637 | 3.42 |
| w23 | 12 | 0.09032 | 0.424 |
| w24 | 16 | 0.023211 | 18.433 |
| w25 | 12 | -0.081597 | -9.295 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.2048 | 16.318 |
| w28 | 15 | 0.016076 | -2.217 |
| w29 | 22 | 0.007249 | -3.237 |
| w30 | 22 | 0.027284 | -4.173 |
| w31 | 0 | None | 0.0 |
| w32 | 24 | -0.138149 | -23.946 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 28 | 0.080176 | 16.76 |
| w7 | 25 | 0.125218 | 7.019 |
| w8 | 13 | 0.065087 | -2.657 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 28 | 0.11352 | 5.537 |
| w12 | 0 | None | 0.0 |
| w13 | 27 | -0.021532 | 3.761 |
| w14 | 10 | 0.008939 | 4.287 |
| w15 | 49 | 0.138457 | 24.418 |
| w16 | 14 | 0.065341 | 19.645 |
| w17 | 30 | 0.171218 | 6.562 |
| w18 | 28 | -0.048512 | -3.739 |
| w19 | 42 | -0.06732 | -11.931 |
| w20 | 8 | 0.068329 | -1.037 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | 0.222187 | 10.133 |
| w25 | 43 | -0.020676 | -2.507 |
| w26 | 26 | -0.060105 | -7.493 |
| w27 | 20 | -0.080716 | -5.01 |
| w28 | 13 | 0.022392 | -5.24 |
| w29 | 54 | -0.068049 | 2.211 |
| w30 | 0 | -0.014205 | 0.0 |
| w31 | 36 | 0.071691 | 6.761 |
| w32 | 28 | 0.164013 | 17.573 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | 0.13005 | 6.557 |
| w23 | 51 | 0.162833 | 6.009 |
| w24 | 15 | 0.155338 | 31.929 |
| w25 | 20 | 0.028438 | 12.225 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.100433 | 5.879 |
| w28 | 12 | 0.021344 | -1.617 |
| w29 | 16 | -0.081209 | -3.153 |
| w30 | 12 | 0.054164 | 0.695 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.038606 | 1.237 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 20 | 0.046302 | 2.929 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.240627 | 25.426 |
| w23 | 29 | -0.021072 | -10.693 |
| w24 | 11 | 0.035106 | 4.291 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.125021 | 1.521 |
| w27 | 9 | 0.011874 | 8.838 |
| w28 | 9 | -0.120266 | -12.806 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | 0.106222 | -0.47 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 28 | 0.001843 | 31.981 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.098998 | 13.226 |
| w18 | 28 | -0.005349 | -0.944 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | 0.070942 | 12.174 |
| w22 | 37 | 0.070594 | 10.546 |
| w23 | 23 | -0.038639 | -10.271 |
| w24 | 12 | 0.056879 | 8.175 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | -0.041997 | -12.672 |
| w27 | 9 | -0.01212 | 9.13 |
| w28 | 15 | 0.035351 | 13.116 |
| w29 | 16 | -0.088099 | -10.724 |
| w30 | 7 | 0.061159 | 0.591 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.004235 | -3.047 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.087133 | 6.321 |
| w18 | 29 | 0.009271 | -0.393 |
| w19 | 1 | -0.033018 | -3.184 |
| w20 | 58 | 0.204264 | -1.281 |
| w21 | 4 | -0.075861 | -0.722 |
| w22 | 34 | 0.237814 | 27.1 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.104705 | 3.771 |
| w26 | 34 | 0.087661 | 32.559 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.146242 | 6.139 |
| w31 | 28 | -0.105435 | -7.867 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.044206 | -1.141 |
| w24 | 9 | 0.028271 | 15.324 |
| w25 | 0 | None | 0.0 |
| w26 | 37 | 0.01286 | -5.92 |
| w27 | 14 | 0.011829 | 4.268 |
| w28 | 24 | -0.030022 | -11.647 |
| w29 | 22 | -0.051915 | -8.697 |
| w30 | 27 | -0.043006 | -5.153 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | 0.052882 | 19.494 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.19735 | 23.565 |
| w2 | 24 | 0.003655 | 1.331 |
| w3 | 38 | -0.022364 | 1.411 |
| w4 | 45 | -0.108964 | -6.247 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 17 | 0.05333 | 1.766 |
| w8 | 15 | -0.013456 | -3.046 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.136308 | 8.648 |
| w11 | 10 | -0.059329 | -4.903 |
| w12 | 0 | None | 0.0 |
| w13 | 28 | 0.118339 | -3.148 |
| w14 | 12 | 0.146409 | 18.454 |
| w15 | 35 | 0.016294 | 9.237 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.113963 | 6.68 |
| w18 | 34 | 0.003816 | 2.683 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 19 | 0.06702 | 6.021 |
| w22 | 11 | 0.259857 | 38.692 |
| w23 | 50 | -0.060461 | 1.844 |
| w24 | 13 | 0.008872 | 0.636 |
| w25 | 22 | -0.019873 | -5.633 |
| w26 | 14 | 0.073744 | 4.885 |
| w27 | 13 | 0.05419 | 11.177 |
| w28 | 10 | 0.052762 | -0.907 |
| w29 | 25 | 0.065376 | 1.742 |
| w30 | 23 | 0.018534 | -0.355 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.084319 | -7.948 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | -0.008056 | 6.108 |
| w19 | 17 | 0.03823 | -2.915 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.051718 | -11.978 |
| w22 | 39 | 0.130571 | 16.499 |
| w23 | 33 | -0.078606 | -9.167 |
| w24 | 13 | -0.002212 | -2.741 |
| w25 | 11 | 0.112842 | 0.618 |
| w26 | 38 | -0.112798 | -10.541 |
| w27 | 2 | 0.157501 | -0.223 |
| w28 | 15 | 0.087763 | 21.132 |
| w29 | 29 | 0.130419 | 25.118 |
| w30 | 12 | 0.011032 | 0.856 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.026417 | -1.701 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 30 | 0.025013 | -7.372 |
| w14 | 9 | -0.042622 | 1.415 |
| w15 | 25 | 0.084894 | 19.318 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.068914 | 18.068 |
| w18 | 14 | 0.005153 | -1.674 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 41 | -0.005278 | 8.243 |
| w23 | 17 | -0.058481 | -25.194 |
| w24 | 9 | -0.045776 | 4.908 |
| w25 | 11 | -0.001397 | -4.155 |
| w26 | 7 | -0.022196 | -2.109 |
| w27 | 7 | 0.108925 | 11.75 |
| w28 | 28 | 0.062007 | 10.111 |
| w29 | 40 | -0.010251 | 7.506 |
| w30 | 7 | 0.067522 | 2.637 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.009296 | -4.538 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 27 | 0.242466 | 21.006 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.120416 | 3.409 |
| w11 | 0 | None | 0.0 |
| w12 | 34 | 0.036177 | -1.671 |
| w13 | 30 | 0.14177 | 3.352 |
| w14 | 6 | -0.081692 | -0.073 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 27 | 0.259551 | 5.303 |
| w18 | 36 | 0.134223 | 20.311 |
| w19 | 8 | -0.059019 | -3.32 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.027617 | 10.903 |
| w23 | 7 | -0.127462 | -11.989 |
| w24 | 17 | -0.002485 | 10.443 |
| w25 | 0 | None | 0.0 |
| w26 | 33 | 0.100157 | 0.444 |
| w27 | 31 | -0.054491 | -0.435 |
| w28 | 31 | 0.18458 | 7.97 |
| w29 | 3 | 0.046592 | 0.404 |
| w30 | 20 | -0.133298 | -19.06 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.060498 | 8.333 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 4455 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 33 | -0.332 % |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 4389 | 0.184 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 33 | 0.164 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 2042 | 0.164 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 1297 | 0.154 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 1116 | 0.240 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 15 | 0.095 % |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 8 | -0.652 % |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 2012 | 0.165 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 1277 | 0.161 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 15 | 0.090 % |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 12 | -0.001 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 1116 | 0.240 % |
