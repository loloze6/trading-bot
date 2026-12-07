# Backtest of 107-02.e2.e1_steady-up-closes-twenty-days_1d

- Plan: `../../../../03_test_plan/loop20261206_r02_run/plans/107-02.e2.e1_steady-up-closes-twenty-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.015011 | 14.647 |
| w2 | 9 | 0.119096 | 102.95 |
| w3 | 16 | 0.015326 | 99.826 |
| w4 | 4 | -0.113631 | -9.596 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.061465 | -0.415 |
| w11 | 3 | 0.161027 | 45.836 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.097753 | -21.412 |
| w14 | 8 | 0.074894 | 36.388 |
| w15 | 20 | -0.016698 | 166.328 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.109682 | -24.784 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.130456 | 16.302 |
| w23 | 11 | -0.069467 | -14.889 |
| w24 | 3 | 0.012658 | 29.436 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.048451 | -0.322 |
| w28 | 6 | -0.045708 | -1.74 |
| w29 | 8 | 0.009466 | 0.516 |
| w30 | 6 | 0.022186 | -15.128 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.064659 | 2.964 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.206913 | 53.046 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.177901 | -8.356 |
| w30 | 4 | 0.030923 | -10.455 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.037327 | -10.319 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | 0.098795 | 47.392 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.207296 | -8.982 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.077263 | 355.783 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.113631 | 35.278 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.022822 | 1.774 |
| w23 | 1 | -0.072898 | -9.178 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.052211 | -15.458 |
| w30 | 1 | 0.001258 | -3.788 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.074807 | 6.195 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.007147 | 38.882 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.042575 | -5.932 |
| w18 | 1 | -0.099057 | -15.831 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.095776 | -17.468 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.00353 | 18.939 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.054089 | -2.314 |
| w30 | 8 | -0.021227 | -13.496 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.003105 | 0.0 |
| w2 | 0 | -0.015313 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.036209 | 31.113 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.121848 | -17.411 |
| w14 | 2 | -0.051216 | 1.911 |
| w15 | 1 | -0.133768 | -18.815 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.124328 | -15.723 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.007178 | 0.154 |
| w22 | 10 | 0.04252 | 4.491 |
| w23 | 5 | -0.029982 | -8.85 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.103044 | 2.24 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.050049 | -10.406 |
| w30 | 6 | -0.045831 | -24.691 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.115104 | 1.806 |
| w25 | 2 | 0.174317 | 0.111 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.016752 | -20.402 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.089376 | -14.934 |
| w24 | 2 | -0.196789 | 13.696 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.220375 | -28.209 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.059712 | -3.3 |
| w11 | 7 | -0.006215 | 5.097 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.037402 | -3.028 |
| w14 | 2 | -0.018122 | -12.312 |
| w15 | 1 | -0.181294 | -17.01 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.13606 | -18.986 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.025088 | 25.087 |
| w25 | 2 | -0.124879 | -12.829 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.045701 | -6.519 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.081987 | 10.491 |
| w30 | 8 | -0.119762 | -26.425 |
| w31 | 1 | -0.034074 | -4.494 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 2 | -0.02334 | -9.537 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.082601 | -8.822 |
| w15 | 6 | 0.124573 | 167.326 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.10624 | -7.89 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.002983 | 0.0 |
| w22 | 0 | -0.127491 | 0.0 |
| w23 | 0 | -0.025378 | 0.0 |
| w24 | 5 | -0.161978 | -9.455 |
| w25 | 1 | -0.130056 | -10.017 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.084591 | -7.649 |
| w30 | 7 | -0.018348 | -30.273 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 7 | 0.150595 | 177.949 |
| w5 | 0 | None | 0.0 |
| w6 | 9 | 0.068662 | 118.723 |
| w7 | 6 | 0.037679 | 7.181 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.042156 | -4.674 |
| w11 | 15 | 0.144568 | 30.112 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.088031 | -35.204 |
| w14 | 8 | 0.129116 | 94.194 |
| w15 | 4 | -0.198919 | -10.053 |
| w16 | 2 | 0.344848 | 32.496 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | 0.085742 | 12.322 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.101065 | 11.363 |
| w23 | 14 | -0.012924 | -26.329 |
| w24 | 6 | 0.00952 | 10.382 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.11776 | -15.875 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29463 coin-days, 3472 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 433 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 200 | 35.0 | 47.5 | 3101 | 0.243 % |
| choppy | 22.0 % | 258 | 21.0 | 25.1 | 371 | 0.139 % |
| falling | 45.8 % | 217 | 60.0 | 62.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 432 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.3 % | 231 | 59.0 | 60.3 | 2955 | 0.202 % |
| agitated | 34.4 % | 191 | 45.0 | 53.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 517 | 0.400 % |

**Regime**: false changes 71 of 766 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 115 | 18.0 | 27.6 | 2673 | 0.213 % |
| rising agitated | 15.7 % | 120 | 28.0 | 38.6 | 0 | - |
| choppy calm | 10.7 % | 150 | 19.0 | 21.0 | 282 | 0.104 % |
| choppy agitated | 6.9 % | 98 | 19.0 | 20.7 | 0 | - |
| falling calm | 25.8 % | 171 | 29.0 | 44.5 | 0 | - |
| falling agitated | 11.8 % | 102 | 32.0 | 34.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 517 | 0.400 % |
