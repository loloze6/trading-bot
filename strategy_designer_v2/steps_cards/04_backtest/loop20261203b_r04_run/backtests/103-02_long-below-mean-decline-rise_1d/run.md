# Backtest of 103-02_long-below-mean-decline-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r04_run/plans/103-02_long-below-mean-decline-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 1370 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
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

- ZECUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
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

- INJUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 5 | -0.034763 | -13.905 |
| w31 | 1 | 0.124244 | 6.213 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 4 | -0.023847 | -4.407 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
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

- DOTUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.06371 | -2.741 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.045796 | -11.49 |
| w31 | 3 | -0.036437 | -17.712 |
| w32 | 1 | 0.151933 | 11.338 |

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

- ADAUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1370 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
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


## The regime (common/regime.md, A regime's measures)

17284 coin-days, 1878 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 49 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.6 % | 129 | 31.0 | 41.0 | 0 | - |
| choppy | 26.2 % | 171 | 22.0 | 26.5 | 9 | 0.113 % |
| falling | 43.2 % | 129 | 48.0 | 57.9 | 1869 | 0.055 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 263 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.5 % | 131 | 64.0 | 60.1 | 0 | - |
| agitated | 35.3 % | 120 | 40.0 | 50.9 | 1864 | 0.056 % |
| unknown | 19.2 % | 154 | 19.0 | 21.5 | 14 | -0.134 % |

**Regime**: false changes 53 of 485 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.0 % | 68 | 18.0 | 23.0 | 0 | - |
| rising agitated | 15.9 % | 78 | 28.0 | 35.2 | 0 | - |
| choppy calm | 12.6 % | 101 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 8.2 % | 68 | 20.0 | 20.9 | 9 | 0.113 % |
| falling calm | 23.8 % | 94 | 28.0 | 43.9 | 0 | - |
| falling agitated | 11.2 % | 64 | 30.5 | 30.2 | 1855 | 0.056 % |
| unknown | 19.2 % | 154 | 19.0 | 21.5 | 14 | -0.134 % |
