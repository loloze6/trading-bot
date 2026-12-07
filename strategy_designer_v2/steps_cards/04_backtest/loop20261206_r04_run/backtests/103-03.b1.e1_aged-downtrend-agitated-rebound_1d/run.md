# Backtest of 103-03.b1.e1_aged-downtrend-agitated-rebound_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/103-03.b1.e1_aged-downtrend-agitated-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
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

- AVAXUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 5 | 0.094309 | 0.757 |
| w29 | 2 | -0.023011 | -2.184 |
| w30 | 4 | -0.038206 | -8.129 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | 0.101025 | 1.282 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.103466 | 19.616 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.115566 | 9.103 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.121342 | 0.0 |
| w26 | 2 | 0.091356 | 0.672 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.099333 | 6.075 |
| w29 | 1 | 0.10523 | 13.424 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.219992 | 12.422 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 2 | 0.006991 | -2.466 |
| w30 | 3 | -0.066212 | -3.004 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.032304 | -1.374 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.023847 | -4.407 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.137009 | 4.252 |
| w27 | 2 | -0.042794 | 4.238 |
| w28 | 3 | 0.077093 | 1.632 |
| w29 | 2 | -0.138756 | -7.58 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.140074 | 11.346 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.054012 | -2.358 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.090199 | 1.969 |
| w29 | 2 | -0.063918 | -4.595 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.08587 | 10.375 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.059545 | 0.027 |
| w29 | 1 | 0.173967 | 8.334 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.03408 | -2.298 |
| w32 | 2 | 0.010713 | 8.999 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.153562 | 15.532 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.054606 | -7.427 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.027592 | 0.526 |
| w29 | 1 | 0.153163 | 3.036 |
| w30 | 1 | -0.086076 | -6.756 |
| w31 | 1 | 0.109981 | 7.639 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.113427 | 2.033 |
| w26 | 8 | -0.005545 | -21.531 |
| w27 | 2 | -0.13694 | -1.493 |
| w28 | 3 | 0.134395 | 2.755 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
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

- XRPUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1065 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 5 | -0.134932 | -5.974 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.077173 | 3.631 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.050237 | -2.511 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.067668 | 0.351 |
| w32 | 1 | 0.035669 | 5.071 |


## The regime (common/regime.md, A regime's measures)

20208 coin-days, 1971 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 48 of 310 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.2 % | 141 | 35.0 | 44.7 | 0 | - |
| choppy | 23.2 % | 187 | 22.0 | 25.1 | 7 | -0.166 % |
| falling | 45.6 % | 148 | 61.0 | 62.3 | 1964 | 0.085 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 288 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.4 % | 152 | 67.0 | 63.1 | 0 | - |
| agitated | 34.9 % | 129 | 41.0 | 54.6 | 1946 | 0.084 % |
| unknown | 17.7 % | 173 | 19.0 | 20.7 | 25 | 0.134 % |

**Regime**: false changes 57 of 532 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 77 | 19.0 | 25.6 | 0 | - |
| rising agitated | 16.6 % | 84 | 29.0 | 40.0 | 0 | - |
| choppy calm | 10.8 % | 100 | 19.0 | 21.7 | 0 | - |
| choppy agitated | 8.1 % | 78 | 20.5 | 20.9 | 7 | -0.166 % |
| falling calm | 26.9 % | 114 | 31.0 | 47.7 | 0 | - |
| falling agitated | 10.2 % | 72 | 24.0 | 28.6 | 1939 | 0.085 % |
| unknown | 17.7 % | 173 | 19.0 | 20.7 | 25 | 0.134 % |
