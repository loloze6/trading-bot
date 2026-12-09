# Backtest of 114-03.g1.b2_aged-calm-downtrend-slides_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03.g1.b2_aged-calm-downtrend-slides_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 7 | -0.113611 | -7.216 |
| w9 | 10 | -0.02597 | 75.288 |
| w10 | 1 | -0.15204 | -24.994 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.107982 | -4.891 |
| w13 | 4 | -0.070368 | -19.169 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | -0.05995 | -2.017 |
| w20 | 4 | 0.133581 | 38.934 |
| w21 | 2 | 0.020251 | 11.78 |
| w22 | 4 | -0.1243 | -21.191 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.03144 | -2.307 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.133519 | -1.856 |
| w31 | 4 | 0.159036 | 34.694 |
| w32 | 4 | -0.098656 | -19.715 |

- DOTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | -0.052291 | 25.022 |
| w22 | 2 | -0.202429 | -25.827 |
| w23 | 12 | 0.036996 | 23.427 |
| w24 | 12 | 0.099761 | -34.636 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.058242 | 16.089 |
| w27 | 12 | 0.010746 | -40.309 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.061376 | -15.878 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.234345 | -11.87 |
| w32 | 7 | 0.108074 | 37.99 |

- ZECUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 10 | -0.047599 | 65.291 |
| w10 | 6 | -0.083414 | -16.419 |
| w11 | 1 | -0.07601 | -7.668 |
| w12 | 7 | 0.028358 | 16.457 |
| w13 | 4 | -0.237569 | -45.404 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.105594 | -12.578 |
| w19 | 4 | -0.216927 | -23.383 |
| w20 | 1 | 0.041549 | 13.523 |
| w21 | 6 | -0.017348 | 39.325 |
| w22 | 4 | -0.072702 | -6.419 |
| w23 | 4 | 0.040553 | 23.094 |
| w24 | 2 | -0.07564 | -17.782 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.140975 | -19.635 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.066858 | 2.969 |
| w27 | 3 | -0.006125 | -8.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.077391 | -14.911 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.03063 | 10.821 |
| w32 | 2 | -0.124383 | -25.31 |

- GRTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.073271 | -20.298 |
| w23 | 5 | -0.022998 | 2.974 |
| w24 | 9 | 0.022451 | -37.336 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.013322 | 4.525 |
| w27 | 7 | -0.035823 | -28.492 |
| w28 | 2 | -0.119402 | -1.175 |
| w29 | 7 | -0.110562 | -15.24 |
| w30 | 8 | -0.036006 | 11.235 |
| w31 | 6 | 0.0243 | 17.661 |
| w32 | 14 | 0.135094 | 12.511 |

- DOGEUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 13 | -0.047348 | -11.139 |
| w20 | 1 | 0.191932 | 24.826 |
| w21 | 2 | -0.071715 | -19.759 |
| w22 | 1 | -0.080898 | -1.582 |
| w23 | 11 | -0.20136 | -25.139 |
| w24 | 11 | -0.003775 | -30.597 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.120596 | -31.163 |
| w30 | 4 | 0.043802 | 13.381 |
| w31 | 11 | 0.156087 | 0.776 |
| w32 | 11 | -0.009202 | 16.381 |

- ADAUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.084889 | -0.425 |
| w19 | 9 | -0.039817 | 14.132 |
| w20 | 2 | 0.116348 | 18.456 |
| w21 | 2 | -0.037748 | 37.333 |
| w22 | 4 | -0.216148 | -28.286 |
| w23 | 6 | -0.137861 | -4.485 |
| w24 | 10 | 0.026612 | -38.78 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.032566 | 8.793 |
| w27 | 3 | 0.02527 | -17.905 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.151985 | -17.969 |
| w30 | 7 | 0.041101 | 18.14 |
| w31 | 6 | 0.055729 | 20.932 |
| w32 | 8 | -0.028701 | 8.168 |

- BCHUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 7 | -9.1e-05 | 1.949 |
| w13 | 3 | -0.186596 | -44.446 |
| w14 | 5 | -0.131451 | -31.657 |
| w15 | 2 | -0.054873 | -4.471 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.204965 | -11.434 |
| w19 | 15 | -0.126285 | 10.361 |
| w20 | 1 | 0.119766 | 30.492 |
| w21 | 1 | 0.066357 | 7.3 |
| w22 | 2 | -0.196426 | -15.779 |
| w23 | 3 | -0.05995 | -9.413 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.044253 | -14.247 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.216479 | 109.876 |

- LTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.152174 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.080036 | -0.408 |
| w8 | 7 | -0.049975 | 14.034 |
| w9 | 6 | -0.001565 | 47.288 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.060483 | 23.641 |
| w13 | 4 | -0.128702 | -37.24 |
| w14 | 4 | -0.094939 | -28.812 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.054025 | -2.101 |
| w19 | 12 | -0.054885 | 20.731 |
| w20 | 3 | 0.101803 | 32.373 |
| w21 | 3 | -0.003869 | -12.106 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.132443 | -40.669 |
| w25 | 4 | -0.004053 | -2.848 |
| w26 | 5 | 0.128045 | 11.344 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.071433 | -11.964 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | -0.038888 | 31.275 |
| w32 | 14 | -0.036167 | 3.035 |

- XMRUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | -0.148362 | -21.087 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.021225 | 16.848 |
| w13 | 4 | -0.143841 | -38.988 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.132771 | -5.556 |
| w19 | 8 | -0.127136 | -20.45 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.029307 | -7.48 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.300975 | -9.141 |
| w24 | 10 | -0.076323 | -15.945 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.001134 | 1.939 |
| w27 | 6 | 0.010109 | -24.303 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.154225 | -25.362 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | -0.027324 | 15.799 |
| w32 | 12 | 0.134958 | 24.227 |

- TRXUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 16 | -0.093083 | -13.186 |
| w20 | 2 | -0.243335 | -12.671 |
| w21 | 15 | -0.002716 | 14.962 |
| w22 | 3 | -0.095805 | -23.777 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.060148 | -0.036 |
| w31 | 6 | -0.20146 | -16.679 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26416 coin-days, 6437 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 394 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.0 % | 185 | 36.0 | 50.0 | 0 | - |
| choppy | 23.2 % | 242 | 21.0 | 25.3 | 116 | -0.081 % |
| falling | 41.8 % | 184 | 58.0 | 60.1 | 6321 | -0.033 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 35 of 389 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 201 | 64.0 | 61.4 | 6346 | -0.035 % |
| agitated | 34.6 % | 173 | 45.0 | 52.9 | 0 | - |
| unknown | 18.7 % | 232 | 19.0 | 21.2 | 91 | 0.035 % |

**Regime**: false changes 70 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 103 | 20.0 | 29.8 | 0 | - |
| rising agitated | 17.1 % | 113 | 28.0 | 39.9 | 0 | - |
| choppy calm | 11.1 % | 140 | 19.0 | 21.0 | 111 | 0.068 % |
| choppy agitated | 7.4 % | 99 | 19.0 | 19.7 | 0 | - |
| falling calm | 24.0 % | 142 | 28.0 | 44.6 | 6235 | -0.037 % |
| falling agitated | 10.2 % | 89 | 29.0 | 30.2 | 0 | - |
| unknown | 18.7 % | 232 | 19.0 | 21.2 | 91 | 0.035 % |
