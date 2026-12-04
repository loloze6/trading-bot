# Backtest of 103-03.e2_aged-decline-rebound-agitated_1d

- Plan: `../../../../03_test_plan/loop20261203b_r09_run/plans/103-03.e2_aged-decline-rebound-agitated_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | 0.114593 | 0.0 |
| w8 | 0 | 0.08285 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.075027 | 3.834 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.099803 | 2.614 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.155947 | 7.087 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.143877 | -6.563 |
| w21 | 1 | 0.104597 | 11.001 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.034599 | 1.406 |
| w28 | 1 | 0.160902 | 1.519 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.126853 | 20.318 |
| w32 | 2 | 0.045727 | 6.437 |

- TRXUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.06775 | 2.174 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.109362 | 5.758 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.008724 | -10.893 |
| w26 | 1 | 0.06528 | 23.451 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.111843 | 2.879 |
| w32 | 4 | 0.013822 | 4.773 |

- AAVEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 3 | 0.059545 | 0.027 |
| w29 | 1 | 0.173967 | 8.334 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.03408 | -2.298 |
| w32 | 2 | 0.010713 | 8.999 |

- FILUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.069661 | -1.267 |
| w29 | 1 | -0.104976 | -4.78 |
| w30 | 4 | 0.354232 | 65.679 |
| w31 | 3 | -0.189926 | -13.672 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.137009 | 4.252 |
| w27 | 2 | -0.042794 | 4.238 |
| w28 | 3 | 0.077093 | 1.632 |
| w29 | 2 | -0.138756 | -7.58 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 4 | -0.023847 | -4.407 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.050103 | -11.581 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.050115 | -1.456 |
| w29 | 3 | 0.04393 | 3.161 |
| w30 | 3 | -0.005242 | -8.81 |
| w31 | 2 | 0.200579 | 11.318 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.019753 | 8.973 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.02828 | 1.328 |
| w14 | 3 | -0.034383 | 2.683 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.105578 | 10.804 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | 0.079406 | -4.612 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.020242 | -0.126 |
| w24 | 3 | -0.017254 | -0.023 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.012819 | -2.805 |
| w27 | 1 | -0.065898 | -1.195 |
| w28 | 4 | 0.031507 | 2.864 |
| w29 | 1 | 0.117505 | 6.915 |
| w30 | 4 | 0.000567 | -2.737 |
| w31 | 2 | 0.043178 | 0.003 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.06371 | -2.741 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.045796 | -11.49 |
| w31 | 3 | -0.036437 | -17.712 |
| w32 | 1 | 0.151933 | 11.338 |

- BCHUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | 0.089282 | -28.282 |
| w21 | 2 | 0.00269 | -5.41 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.000725 | -0.145 |
| w27 | 2 | -0.051537 | 0.217 |
| w28 | 4 | 0.089296 | 5.362 |
| w29 | 1 | 0.146123 | 6.224 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.01903 | -3.897 |
| w32 | 5 | 0.127681 | 28.662 |

- ALGOUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.054012 | -2.358 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.090199 | 1.969 |
| w29 | 2 | -0.063918 | -4.595 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

17284 coin-days, 2078 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 33 of 243 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 112 | 37.5 | 49.8 | 0 | - |
| choppy | 21.6 % | 146 | 23.0 | 25.6 | 5 | 0.303 % |
| falling | 46.2 % | 127 | 63.0 | 62.8 | 2073 | 0.070 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 254 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.9 % | 129 | 64.0 | 61.5 | 0 | - |
| agitated | 35.1 % | 119 | 40.0 | 51.0 | 2059 | 0.068 % |
| unknown | 19.0 % | 148 | 19.0 | 22.2 | 19 | 0.285 % |

**Regime**: false changes 41 of 448 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.6 % | 62 | 20.0 | 29.5 | 0 | - |
| rising agitated | 16.2 % | 69 | 28.0 | 40.6 | 0 | - |
| choppy calm | 10.8 % | 85 | 19.0 | 22.0 | 0 | - |
| choppy agitated | 6.5 % | 61 | 19.0 | 18.3 | 5 | 0.303 % |
| falling calm | 24.5 % | 96 | 31.0 | 44.1 | 0 | - |
| falling agitated | 12.4 % | 69 | 31.0 | 31.1 | 2054 | 0.068 % |
| unknown | 19.0 % | 148 | 19.0 | 22.2 | 19 | 0.285 % |
