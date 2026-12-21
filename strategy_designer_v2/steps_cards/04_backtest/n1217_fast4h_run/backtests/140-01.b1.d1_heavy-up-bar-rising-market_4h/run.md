# Backtest of 140-01.b1.d1_heavy-up-bar-rising-market_4h

- Plan: `../../../../03_test_plan/n1217_fast4h_run/plans/140-01.b1.d1_heavy-up-bar-rising-market_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.068018 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | 0.011493 | 0.0 |
| w5 | 64 | -0.01045 | 10.921 |
| w6 | 80 | 0.051419 | 41.117 |
| w7 | 8 | -0.065713 | -0.09 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 30 | 0.019085 | 8.031 |
| w11 | 64 | -0.002503 | -5.737 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.002624 | -3.338 |
| w14 | 10 | 0.03404 | -6.157 |
| w15 | 36 | 0.005698 | 29.134 |
| w16 | 79 | 0.027929 | 11.294 |
| w17 | 10 | -0.034571 | -0.836 |
| w18 | 7 | 0.033643 | 1.857 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 17 | -0.022547 | 3.132 |
| w22 | 74 | -0.013214 | -9.778 |
| w23 | 11 | 0.009948 | -7.561 |
| w24 | 0 | None | 0.0 |
| w25 | 38 | -0.009806 | -19.764 |
| w26 | 25 | -0.010202 | -5.288 |
| w27 | 20 | -0.013084 | -3.105 |
| w28 | 56 | 0.032448 | 0.725 |
| w29 | 14 | 0.057435 | -1.196 |
| w30 | 32 | 0.049133 | -30.188 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 15 | -0.032473 | -8.241 |
| w14 | 75 | 0.096379 | 42.002 |
| w15 | 54 | 0.021177 | -11.643 |
| w16 | 82 | -0.040968 | 90.933 |
| w17 | 56 | -0.024251 | 27.095 |
| w18 | 28 | -0.00315 | -5.58 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.052894 | 2.424 |
| w23 | 26 | 0.006665 | -6.723 |
| w24 | 25 | 0.036864 | 25.901 |
| w25 | 67 | -0.045501 | -12.422 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.026424 | 1.244 |
| w28 | 43 | 0.005936 | 8.17 |
| w29 | 2 | -0.013615 | -0.239 |
| w30 | 27 | -0.001217 | -4.738 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 40 | -0.064528 | 16.073 |
| w7 | 8 | 0.001562 | 4.037 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 35 | 0.029301 | 8.015 |
| w12 | 0 | None | 0.0 |
| w13 | 22 | -0.022902 | 2.026 |
| w14 | 77 | 0.090194 | 5.957 |
| w15 | 18 | -0.085507 | -12.478 |
| w16 | 71 | -0.012454 | 36.021 |
| w17 | 14 | -0.069955 | 4.851 |
| w18 | 34 | 0.038934 | -0.845 |
| w19 | 4 | 0.022439 | 2.475 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.000981 | -4.443 |
| w26 | 20 | 0.033953 | 7.087 |
| w27 | 49 | -0.018008 | -10.931 |
| w28 | 10 | -0.045694 | -5.58 |
| w29 | 2 | -0.06462 | -2.422 |
| w30 | 71 | -0.024436 | 127.901 |
| w31 | 28 | 0.019901 | -10.151 |
| w32 | 44 | 0.020299 | 7.705 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.103733 | -5.438 |
| w23 | 0 | None | 0.0 |
| w24 | 38 | 0.030546 | 2.269 |
| w25 | 69 | 0.019661 | 8.309 |
| w26 | 0 | None | 0.0 |
| w27 | 93 | 0.035188 | 47.625 |
| w28 | 30 | -0.030448 | -1.99 |
| w29 | 58 | 0.011024 | -0.854 |
| w30 | 28 | 0.031468 | -5.327 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | -0.109283 | -7.334 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 44 | -0.067084 | -8.282 |
| w23 | 23 | 0.00532 | -0.728 |
| w24 | 18 | -0.011906 | 13.153 |
| w25 | 96 | -0.006567 | 28.626 |
| w26 | 36 | 0.041833 | -1.077 |
| w27 | 8 | -0.021975 | -4.298 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 35 | 0.014515 | 18.488 |
| w16 | 72 | 0.222803 | 472.6 |
| w17 | 55 | 0.026095 | 13.436 |
| w18 | 6 | 0.011394 | 2.11 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.034105 | -1.036 |
| w22 | 21 | 0.003762 | 0.056 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | -0.071538 | -0.633 |
| w25 | 85 | 0.027098 | 10.319 |
| w26 | 28 | 0.000432 | 3.492 |
| w27 | 30 | 0.089909 | 18.362 |
| w28 | 35 | 0.026994 | 0.5 |
| w29 | 0 | None | 0.0 |
| w30 | 38 | 0.039037 | -12.77 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.004424 | 0.437 |
| w18 | 24 | -0.005356 | -9.848 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.024006 | -2.055 |
| w23 | 0 | None | 0.0 |
| w24 | 32 | -0.017081 | -2.174 |
| w25 | 75 | -0.006986 | -11.947 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.054775 | -0.111 |
| w28 | 18 | 0.03738 | -5.642 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 32 | 0.027769 | -6.178 |
| w14 | 26 | 0.091111 | 20.614 |
| w15 | 63 | -0.002477 | -13.85 |
| w16 | 74 | -0.08704 | -16.341 |
| w17 | 13 | 0.01198 | -4.129 |
| w18 | 67 | -0.033299 | 2.224 |
| w19 | 10 | 0.016809 | 5.382 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | 0.052727 | 4.512 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.115632 | 6.704 |
| w25 | 75 | -0.014421 | -7.87 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.047271 | 2.593 |
| w28 | 15 | -0.046652 | -6.66 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.027087 | -3.684 |
| w11 | 85 | 0.003009 | 1.358 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | -0.041012 | -11.218 |
| w14 | 5 | 0.002693 | -5.162 |
| w15 | 24 | 0.027002 | 6.281 |
| w16 | 73 | -0.040656 | -2.633 |
| w17 | 16 | 0.060102 | 0.743 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 47 | -0.02583 | -7.916 |
| w23 | 34 | -0.079224 | -12.812 |
| w24 | 105 | -0.060116 | -22.236 |
| w25 | 56 | -0.03373 | 11.937 |
| w26 | 45 | -0.012338 | -7.621 |
| w27 | 20 | -0.001158 | 1.897 |
| w28 | 31 | 0.027537 | -4.735 |
| w29 | 63 | -0.007341 | -8.804 |
| w30 | 41 | 0.03409 | -7.418 |
| w31 | 16 | 0.009261 | -6.008 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 5 | -0.007284 | -5.433 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | -0.009234 | -9.897 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.005611 | -4.084 |
| w15 | 78 | 0.059832 | 134.321 |
| w16 | 52 | 0.023489 | 14.81 |
| w17 | 22 | -0.041873 | -0.523 |
| w18 | 11 | -0.022413 | -11.547 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.03414 | -6.062 |
| w23 | 81 | 0.143059 | 18.148 |
| w24 | 32 | -0.083377 | -14.593 |
| w25 | 8 | -0.101455 | -10.335 |
| w26 | 2 | -0.013433 | -0.861 |
| w27 | 22 | 0.059399 | 29.49 |
| w28 | 59 | 0.028954 | 15.54 |
| w29 | 36 | 0.038299 | -4.422 |
| w30 | 27 | -0.014452 | -3.939 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 112 | -0.059088 | 2.031 |
| w2 | 83 | -0.030434 | 31.376 |
| w3 | 101 | 0.027874 | 41.501 |
| w4 | 68 | -0.003029 | -1.292 |
| w5 | 64 | 0.009815 | 26.435 |
| w6 | 60 | -0.018261 | 34.007 |
| w7 | 22 | -0.069284 | 4.862 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.107534 | -7.256 |
| w11 | 82 | 0.007532 | 36.57 |
| w12 | 19 | 0.017984 | -2.305 |
| w13 | 6 | -0.017688 | -1.914 |
| w14 | 61 | 0.006949 | -14.607 |
| w15 | 94 | 0.03869 | 73.803 |
| w16 | 61 | -0.053436 | 8.899 |
| w17 | 13 | -0.115143 | -8.743 |
| w18 | 28 | -0.041973 | -11.233 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 65 | 0.063677 | 31.949 |
| w23 | 78 | 0.126006 | 0.644 |
| w24 | 41 | -0.000634 | 5.825 |
| w25 | 84 | 0.072302 | 38.637 |
| w26 | 45 | 0.012761 | -7.426 |
| w27 | 50 | -0.007794 | 13.595 |
| w28 | 47 | -0.017913 | -14.922 |
| w29 | 83 | 0.029487 | -6.56 |
| w30 | 46 | -0.001775 | -5.14 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 62 | -0.025688 | 12.909 |
| w23 | 104 | -0.016583 | -6.864 |
| w24 | 83 | -0.025924 | 40.318 |
| w25 | 67 | 0.001904 | -16.18 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.050277 | -4.406 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.006156 | -6.541 |
| w30 | 20 | -0.02111 | -4.467 |
| w31 | 0 | None | 0.0 |
| w32 | 25 | -0.081862 | -19.617 |


## The regime (common/regime.md, A regime's measures)

31530 coin-days, 3506 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 78 of 492 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.1 % | 203 | 35.0 | 46.7 | 3498 | 0.175 % |
| choppy | 26.6 % | 309 | 23.0 | 27.1 | 8 | -0.151 % |
| falling | 43.3 % | 239 | 48.0 | 57.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 440 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 221 | 70.0 | 65.7 | 1132 | 0.176 % |
| agitated | 29.1 % | 192 | 36.5 | 47.8 | 1585 | 0.063 % |
| unknown | 24.8 % | 286 | 20.0 | 27.4 | 789 | 0.396 % |

**Regime**: false changes 91 of 811 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.9 % | 108 | 16.5 | 25.9 | 1128 | 0.179 % |
| rising agitated | 14.1 % | 115 | 26.0 | 38.8 | 1582 | 0.062 % |
| choppy calm | 13.1 % | 171 | 21.0 | 24.1 | 4 | -0.546 % |
| choppy agitated | 6.9 % | 115 | 19.0 | 18.9 | 3 | 0.293 % |
| falling calm | 24.1 % | 174 | 27.0 | 43.6 | 0 | - |
| falling agitated | 8.1 % | 101 | 16.0 | 25.3 | 0 | - |
| unknown | 24.8 % | 286 | 20.0 | 27.4 | 789 | 0.396 % |
