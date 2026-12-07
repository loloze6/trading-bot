# Backtest of 107-01.e2_unusual-up-close-share_1d

- Plan: `../../../../03_test_plan/loop20261206_r02_run/plans/107-01.e2_unusual-up-close-share_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.021471 | 15.824 |
| w2 | 9 | 0.104279 | 76.824 |
| w3 | 13 | 0.035396 | 87.185 |
| w4 | 3 | -0.18616 | -25.12 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.056208 | -0.388 |
| w11 | 2 | 0.165139 | 40.108 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.055994 | -12.739 |
| w14 | 8 | 0.073535 | 41.645 |
| w15 | 13 | 0.047027 | 104.538 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.051142 | -7.807 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.214661 | -10.699 |
| w23 | 6 | 0.048729 | -20.037 |
| w24 | 3 | 0.032244 | 22.015 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.10743 | -0.205 |
| w28 | 1 | 0.074897 | 6.01 |
| w29 | 15 | -0.003906 | -2.858 |
| w30 | 4 | -0.028882 | -13.207 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.112214 | -6.366 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.155204 | 27.062 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.063209 | -8.883 |
| w30 | 1 | -0.139802 | -14.966 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.089508 | 12.729 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.008256 | 16.936 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.38651 | 21.631 |
| w19 | 1 | -0.034886 | -7.083 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.144487 | -2.821 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.062065 | 73.462 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.067635 | 41.626 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.117173 | -9.931 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.089253 | -9.2 |
| w30 | 1 | -0.143166 | -9.263 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.092504 | 8.452 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.06515 | 3.721 |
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
| w17 | 2 | -0.040817 | -6.704 |
| w18 | 3 | -0.130784 | -11.227 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.048008 | -16.584 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.08347 | 23.277 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.001365 | -1.418 |
| w30 | 3 | 0.047133 | 0.927 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.0548 | 0.0 |
| w2 | 0 | 0.071718 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.055014 | 6.497 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.061537 | -14.24 |
| w14 | 3 | -0.063948 | 0.55 |
| w15 | 1 | -0.309068 | -13.83 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.083061 | -8.807 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.033546 | -12.707 |
| w23 | 2 | -0.096257 | -25.325 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.103044 | -3.696 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.042931 | -2.821 |
| w30 | 7 | -0.18671 | -30.714 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | -0.05816 | -4.889 |
| w25 | 2 | 0.176701 | 11.604 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.037142 | -1.584 |
| w30 | 4 | -0.136758 | -26.343 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.031569 | -10.406 |
| w24 | 2 | 0.046038 | 1.63 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.238309 | -15.718 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.028057 | -3.196 |
| w11 | 8 | -0.037332 | 1.739 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.035716 | 10.719 |
| w14 | 2 | -0.138349 | -12.897 |
| w15 | 1 | -0.181294 | -18.469 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.173344 | -32.86 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.123895 | -17.465 |
| w25 | 2 | -0.123459 | 3.308 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.043234 | 5.585 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.047807 | 7.769 |
| w30 | 11 | -0.150018 | -19.559 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 2 | -0.069487 | -5.842 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.060587 | -4.375 |
| w15 | 5 | 0.158685 | 202.379 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.019225 | 2.172 |
| w18 | 9 | -0.15164 | -21.369 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.211263 | 0.0 |
| w22 | 0 | -0.014675 | 0.0 |
| w23 | 0 | -0.021814 | 0.0 |
| w24 | 11 | -0.206582 | -22.377 |
| w25 | 1 | -0.017001 | -4.278 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.204075 | -5.86 |
| w30 | 7 | -0.11128 | -1.721 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 6 | 0.175332 | 79.722 |
| w5 | 0 | None | 0.0 |
| w6 | 9 | 0.14666 | 94.683 |
| w7 | 3 | 0.08998 | 19.617 |
| w8 | 2 | -0.056848 | -10.064 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.122481 | -3.068 |
| w11 | 9 | 0.081915 | 23.833 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.129364 | -19.713 |
| w14 | 11 | 0.141691 | 79.294 |
| w15 | 3 | -0.062513 | -4.428 |
| w16 | 2 | 0.332028 | 27.695 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.073564 | -5.775 |
| w19 | 2 | -0.037432 | -12.543 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.122777 | -6.96 |
| w23 | 17 | -0.199051 | -26.652 |
| w24 | 6 | 0.009016 | 8.59 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.13343 | -15.427 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29463 coin-days, 2593 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 433 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 200 | 35.0 | 47.5 | 2468 | 0.155 % |
| choppy | 22.0 % | 258 | 21.0 | 25.1 | 125 | 0.166 % |
| falling | 45.8 % | 217 | 60.0 | 62.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 432 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.3 % | 231 | 59.0 | 60.3 | 2431 | 0.126 % |
| agitated | 34.4 % | 191 | 45.0 | 53.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 162 | 0.596 % |

**Regime**: false changes 71 of 766 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 115 | 18.0 | 27.6 | 2334 | 0.122 % |
| rising agitated | 15.7 % | 120 | 28.0 | 38.6 | 0 | - |
| choppy calm | 10.7 % | 150 | 19.0 | 21.0 | 97 | 0.218 % |
| choppy agitated | 6.9 % | 98 | 19.0 | 20.7 | 0 | - |
| falling calm | 25.8 % | 171 | 29.0 | 44.5 | 0 | - |
| falling agitated | 11.8 % | 102 | 32.0 | 34.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 162 | 0.596 % |
