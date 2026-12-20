# Backtest of 138-01.e1_choppy-heavy-volume-fall-size-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/138-01.e1_choppy-heavy-volume-fall-size-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | 0.056723 | 0.496 |
| w8 | 4 | 0.111435 | 6.065 |
| w9 | 9 | 0.063605 | 3.416 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.080014 | -7.553 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.119518 | 3.871 |
| w14 | 3 | 0.125368 | 4.55 |
| w15 | 4 | 0.150508 | 6.061 |
| w16 | 2 | -0.015232 | 2.216 |
| w17 | 7 | 0.130361 | 35.164 |
| w18 | 13 | -0.003946 | 13.392 |
| w19 | 0 | None | 0.0 |
| w21 | 2 | -0.010195 | 1.287 |
| w22 | 10 | 0.123116 | 24.885 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.022835 | -5.556 |
| w25 | 9 | 0.027199 | 10.251 |
| w26 | 3 | 0.055827 | 27.382 |
| w27 | 13 | 0.02539 | 20.069 |
| w28 | 2 | 0.228857 | 5.826 |
| w29 | 7 | 0.012234 | 21.524 |
| w30 | 5 | 0.027005 | -3.853 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.076562 | -3.932 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.176152 | 6.883 |
| w14 | 4 | 0.030865 | 2.573 |
| w15 | 4 | 0.331412 | 25.255 |
| w16 | 5 | -0.087681 | 2.86 |
| w17 | 8 | 0.082726 | 5.261 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.056941 | -5.895 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.115036 | 7.375 |
| w22 | 11 | 0.054465 | 0.336 |
| w23 | 2 | -0.056282 | 4.161 |
| w24 | 4 | -0.008519 | 12.765 |
| w25 | 3 | -0.163267 | -10.264 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.187248 | 10.116 |
| w28 | 4 | 0.009161 | -7.91 |
| w29 | 4 | -0.001984 | -6.969 |
| w30 | 4 | -0.037658 | -3.38 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.150031 | -14.65 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | -0.016015 | 0.913 |
| w7 | 6 | 0.344644 | 15.881 |
| w8 | 2 | 0.059401 | -0.948 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | 0.174411 | 8.664 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.039654 | -10.612 |
| w14 | 1 | -0.104194 | -0.572 |
| w15 | 13 | 0.106347 | 14.537 |
| w16 | 4 | 0.093669 | 21.235 |
| w17 | 10 | 0.111964 | 3.414 |
| w18 | 8 | 0.041414 | 17.102 |
| w19 | 11 | -0.037637 | -13.404 |
| w20 | 4 | 0.057833 | 0.867 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.060781 | -7.201 |
| w25 | 10 | -0.059748 | -9.058 |
| w26 | 9 | -0.138722 | -9.127 |
| w27 | 3 | -0.099897 | -10.89 |
| w28 | 4 | 0.087691 | -6.345 |
| w29 | 18 | 0.207204 | 42.383 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.236476 | 10.011 |
| w32 | 1 | -0.088081 | -0.405 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.061101 | -1.52 |
| w23 | 7 | 0.145526 | 10.468 |
| w24 | 10 | 0.115746 | 24.675 |
| w25 | 4 | 0.104935 | 16.25 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.003911 | 2.173 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.029538 | -3.246 |
| w30 | 4 | 0.087638 | 3.741 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.043097 | 1.828 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.030485 | -1.693 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.028345 | 3.74 |
| w23 | 9 | -0.025613 | -5.258 |
| w24 | 3 | 0.042564 | 2.595 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.122096 | 6.709 |
| w27 | 3 | -0.114051 | -4.25 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.10065 | -1.949 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.044801 | 19.837 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.108271 | 6.725 |
| w18 | 1 | -0.108569 | -1.492 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.060359 | 7.965 |
| w22 | 16 | 0.072542 | 9.875 |
| w23 | 4 | 0.072455 | 3.666 |
| w24 | 4 | 0.090725 | 8.775 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.033412 | 9.373 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.109535 | 22.649 |
| w29 | 4 | -0.026497 | -1.994 |
| w30 | 1 | 0.098269 | 5.315 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.008246 | -5.035 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.029353 | -0.934 |
| w18 | 2 | 0.031985 | 1.311 |
| w19 | 0 | None | 0.0 |
| w20 | 20 | 0.255482 | 20.49 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.165013 | 24.501 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.091473 | 1.889 |
| w26 | 12 | 0.049894 | 9.369 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.117697 | 5.627 |
| w31 | 8 | -0.028717 | 1.478 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.006635 | 27.087 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.072101 | 1.503 |
| w27 | 6 | 0.007735 | 6.348 |
| w28 | 7 | 0.054886 | 2.352 |
| w29 | 4 | -0.016505 | -2.171 |
| w30 | 9 | -0.006947 | 4.198 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.065922 | -4.738 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.225977 | 36.114 |
| w2 | 3 | 0.054143 | 2.783 |
| w3 | 2 | -0.019786 | 0.953 |
| w4 | 19 | -0.107212 | -2.259 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.082764 | 3.526 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.050643 | 1.56 |
| w11 | 1 | -0.048623 | -3.32 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.165752 | 4.217 |
| w14 | 3 | 0.08782 | 4.445 |
| w15 | 11 | 0.016159 | -5.371 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.1013 | 4.218 |
| w18 | 13 | -0.098697 | -1.436 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.001072 | -2.105 |
| w22 | 2 | 0.229504 | 34.294 |
| w23 | 16 | -0.052106 | -6.682 |
| w24 | 3 | 0.016521 | 7.732 |
| w25 | 5 | -0.052675 | -8.547 |
| w26 | 4 | 0.127608 | 13.892 |
| w27 | 5 | 0.079948 | 9.829 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.122239 | 1.417 |
| w30 | 3 | -0.008064 | -2.738 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.107111 | -5.299 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.060924 | 4.702 |
| w19 | 2 | 0.028884 | -0.215 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.028923 | -5.299 |
| w22 | 6 | 0.043874 | 8.835 |
| w23 | 7 | 0.001973 | -2.175 |
| w24 | 3 | -0.044507 | -8.015 |
| w25 | 2 | 0.12263 | 1.71 |
| w26 | 9 | -0.145069 | -14.78 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.080363 | 20.661 |
| w29 | 2 | 0.241804 | 13.371 |
| w30 | 4 | 0.094623 | 14.238 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.065321 | -3.085 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.218844 | 2.863 |
| w14 | 2 | -0.006137 | 2.769 |
| w15 | 4 | 0.051878 | 6.588 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.119414 | 7.79 |
| w18 | 4 | -0.002454 | -5.777 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.106973 | 12.271 |
| w23 | 7 | -0.090914 | -25.476 |
| w24 | 4 | -0.01552 | 7.88 |
| w25 | 3 | 0.098323 | 1.63 |
| w26 | 2 | 0.066077 | 4.484 |
| w27 | 2 | 0.005238 | 0.905 |
| w28 | 5 | 0.061591 | 0.098 |
| w29 | 12 | 0.198168 | 18.14 |
| w30 | 3 | 0.107472 | 8.147 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.013339 | -1.041 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | 0.108422 | 6.762 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.077358 | 2.658 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | -0.026295 | -2.159 |
| w13 | 9 | 0.151414 | 3.883 |
| w14 | 1 | -0.003779 | 0.65 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.268587 | 3.997 |
| w18 | 1 | 0.030775 | 1.429 |
| w19 | 4 | -0.016924 | -4.479 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.048159 | 19.251 |
| w23 | 1 | -0.065578 | -4.255 |
| w24 | 1 | 0.09751 | 8.38 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.059526 | 0.22 |
| w27 | 1 | -0.002471 | 2.102 |
| w28 | 2 | 0.039515 | -1.704 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.084077 | -13.928 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.049171 | 5.809 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 1112 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 7 | -0.597 % |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 1098 | 0.678 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 7 | 0.308 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 559 | 0.622 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 297 | 0.521 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 256 | 0.939 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 3 | 3.577 % |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 1 | -10.430 % |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 551 | 0.613 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 294 | 0.551 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 5 | -0.232 % |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 2 | 1.659 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 256 | 0.939 % |
