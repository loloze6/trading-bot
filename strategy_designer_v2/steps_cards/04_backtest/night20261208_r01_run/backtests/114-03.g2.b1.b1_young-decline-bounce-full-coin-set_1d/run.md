# Backtest of 114-03.g2.b1.b1_young-decline-bounce-full-coin-set_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03.g2.b1.b1_young-decline-bounce-full-coin-set_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.032455 | -5.574 |
| w8 | 0 | -0.004347 | 0.0 |
| w9 | 0 | -0.015502 | 0.0 |
| w10 | 0 | -0.030299 | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.05356 | -4.162 |
| w13 | 4 | -0.099403 | 9.422 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.14134 | -3.887 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | -0.039491 | -1.118 |
| w20 | 0 | -0.021528 | 0.0 |
| w21 | 0 | -0.110436 | 0.0 |
| w22 | 0 | 0.23671 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.047375 | 1.282 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.027415 | 2.825 |
| w28 | 3 | 0.065329 | 8.879 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.177217 | -13.248 |
| w31 | 0 | -0.035327 | 0.0 |
| w32 | 0 | 0.030375 | 0.0 |

- DOTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | 0.081474 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.098844 | 6.38 |
| w27 | 0 | 0.04871 | 0.0 |
| w28 | 3 | -0.055429 | -2.745 |
| w29 | 0 | -0.00414 | 0.0 |
| w30 | 3 | -0.194793 | -0.706 |
| w31 | 0 | -0.068226 | 0.0 |
| w32 | 0 | -0.101673 | 0.0 |

- ZECUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | -0.012384 | 1.657 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.000798 | -0.732 |
| w18 | 3 | 0.061016 | -5.69 |
| w19 | 4 | 0.050486 | -4.475 |
| w20 | 2 | -0.046447 | 9.738 |
| w21 | 0 | -0.131201 | 0.0 |
| w22 | 0 | -0.095172 | 0.0 |
| w23 | 0 | -0.009071 | 0.0 |
| w24 | 10 | 0.024232 | -1.052 |
| w25 | 13 | 0.053804 | -0.201 |
| w26 | 9 | -0.105762 | -8.907 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.096866 | 3.048 |
| w29 | 2 | 0.081576 | -0.88 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.076407 | -2.289 |
| w32 | 0 | None | 0.0 |

- INJUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | 0.012773 | 0.0 |
| w28 | 4 | -0.018853 | -6.073 |
| w29 | 0 | -0.111078 | 0.0 |
| w30 | 3 | -0.095231 | 7.422 |
| w31 | 0 | 0.006303 | 0.0 |
| w32 | 0 | 0.115866 | 0.0 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.029352 | -4.312 |
| w27 | 0 | 0.0405 | 0.0 |
| w28 | 3 | -0.105358 | 1.476 |
| w29 | 0 | -0.097282 | 0.0 |
| w30 | 6 | -0.127538 | 0.311 |
| w31 | 0 | -0.04016 | 0.0 |
| w32 | 0 | -0.054199 | 0.0 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.034898 | 6.933 |
| w23 | 3 | 0.010318 | -0.462 |
| w24 | 3 | 0.028391 | -2.088 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.070559 | -12.171 |
| w27 | 0 | -0.008272 | 0.0 |
| w28 | 3 | 0.005325 | -3.533 |
| w29 | 0 | 0.012084 | 0.0 |
| w30 | 4 | 0.021653 | 2.421 |
| w31 | 0 | -0.122121 | 0.0 |
| w32 | 0 | 0.09204 | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.21032 | -2.893 |
| w19 | 0 | -0.069853 | 0.0 |
| w20 | 0 | -0.092617 | 0.0 |
| w21 | 0 | -0.081144 | 0.0 |
| w22 | 3 | -0.043437 | -9.672 |
| w23 | 8 | 0.002563 | 2.256 |
| w24 | 0 | 0.039203 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.088741 | -2.709 |
| w27 | 0 | -0.010836 | 0.0 |
| w28 | 3 | 0.01102 | 1.343 |
| w29 | 3 | 0.072424 | 1.752 |
| w30 | 4 | -0.019752 | 7.022 |
| w31 | 0 | -0.116942 | 0.0 |
| w32 | 0 | -0.062136 | 0.0 |

- BCHUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.020384 | -0.081 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.013342 | -1.143 |
| w18 | 11 | -0.124871 | -19.891 |
| w19 | 0 | 0.00835 | 0.0 |
| w20 | 0 | 0.006904 | 0.0 |
| w21 | 0 | -0.181625 | 0.0 |
| w22 | 0 | 0.215104 | 0.0 |
| w23 | 7 | 0.034602 | 4.897 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.072737 | -1.659 |
| w27 | 0 | -0.013727 | 0.0 |
| w28 | 6 | -0.03741 | -7.44 |
| w29 | 0 | 0.132128 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.064872 | -0.45 |
| w32 | 0 | 0.119945 | 0.0 |

- LTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | 0.056477 | 1.978 |
| w8 | 4 | -0.174229 | -3.917 |
| w9 | 0 | -0.077278 | 0.0 |
| w10 | 0 | -0.023481 | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | -0.065413 | -4.135 |
| w13 | 5 | -0.028596 | 6.197 |
| w14 | 0 | -0.062606 | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.032742 | -3.266 |
| w18 | 5 | 0.015168 | -13.828 |
| w19 | 0 | -0.058241 | 0.0 |
| w20 | 0 | -0.109019 | 0.0 |
| w21 | 0 | 0.023454 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.022741 | 3.189 |
| w24 | 0 | -0.055896 | 0.0 |
| w25 | 4 | -0.034373 | -2.077 |
| w26 | 2 | -0.126613 | -1.593 |
| w27 | 0 | -0.02942 | 0.0 |
| w28 | 4 | 0.014222 | 8.271 |
| w29 | 3 | -0.005154 | 1.924 |
| w30 | 3 | 0.011145 | -0.92 |
| w31 | 0 | -0.058218 | 0.0 |
| w32 | 0 | -0.017961 | 0.0 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | -0.045595 | 11.587 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.002228 | 0.381 |
| w18 | 6 | 0.022412 | -4.523 |
| w19 | 3 | 0.107495 | 6.564 |
| w20 | 4 | -0.191979 | -3.319 |
| w21 | 0 | -0.231533 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.061089 | -17.906 |
| w24 | 4 | -0.140269 | 0.9 |
| w25 | 8 | 0.062561 | 1.131 |
| w26 | 0 | -0.02218 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.142781 | -3.273 |
| w32 | 3 | 0.003073 | 0.133 |

- AVAXUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 4 | -0.099408 | 2.17 |
| w29 | 0 | -0.068664 | 0.0 |
| w30 | 5 | -0.019996 | 2.678 |
| w31 | 0 | -0.041461 | 0.0 |
| w32 | 0 | -0.024871 | 0.0 |

- TRXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1064 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.001922 | -5.674 |
| w31 | 4 | 0.012204 | -2.092 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21791 coin-days, 3383 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 51 of 330 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 156 | 36.0 | 49.4 | 0 | - |
| choppy | 23.2 % | 200 | 21.5 | 25.2 | 80 | -0.069 % |
| falling | 41.4 % | 153 | 49.0 | 59.0 | 3303 | -0.017 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 316 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 160 | 64.0 | 61.1 | 1378 | -0.053 % |
| agitated | 36.8 % | 147 | 45.0 | 54.5 | 1480 | 0.018 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 525 | -0.028 % |

**Regime**: false changes 56 of 577 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 88 | 19.5 | 28.7 | 0 | - |
| rising agitated | 17.7 % | 95 | 30.0 | 40.7 | 0 | - |
| choppy calm | 10.8 % | 108 | 19.0 | 21.9 | 42 | -0.054 % |
| choppy agitated | 7.7 % | 86 | 19.0 | 19.5 | 34 | -0.003 % |
| falling calm | 22.5 % | 111 | 28.0 | 44.1 | 1336 | -0.053 % |
| falling agitated | 11.3 % | 80 | 29.0 | 30.9 | 1446 | 0.019 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 525 | -0.028 % |
