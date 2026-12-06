# Backtest of 102-02_pullback-share-toward-mean_1d

- Plan: `../../../../03_test_plan/loop20261203b_r06_run/plans/102-02_pullback-share-toward-mean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 2 | 0.051802 | 1.551 |
| w5 | 26 | 0.019735 | 15.578 |
| w6 | 20 | -0.095662 | -6.781 |
| w7 | 35 | 0.086551 | 8.604 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.051755 | -0.556 |
| w11 | 8 | -0.104994 | -2.558 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 29 | 0.230019 | 40.639 |
| w16 | 40 | 0.015668 | 23.344 |
| w17 | 9 | -0.163085 | -20.466 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.01484 | -2.548 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.049772 | -1.964 |
| w26 | 5 | 0.042936 | -1.223 |
| w27 | 5 | -0.026497 | -1.247 |
| w28 | 35 | 0.04403 | 2.699 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.053947 | -2.22 |
| w25 | 20 | -0.153265 | -23.002 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.139793 | -9.58 |
| w28 | 7 | -0.045237 | -17.966 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | 0.099799 | 0.689 |
| w15 | 20 | 0.055014 | 14.044 |
| w16 | 37 | -0.045794 | 32.16 |
| w17 | 17 | -0.197408 | -26.234 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.06946 | 11.399 |
| w27 | 5 | 0.008808 | 1.099 |
| w28 | 38 | 0.053213 | 11.415 |
| w29 | 21 | -0.117045 | -29.733 |
| w30 | 12 | 0.098471 | 8.373 |
| w31 | 6 | -0.261176 | -12.341 |
| w32 | 0 | -0.01748 | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.119418 | -1.614 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.02117 | 2.975 |
| w28 | 6 | -0.148645 | -23.257 |
| w29 | 1 | 0.090391 | 1.4 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.07065 | 2.862 |
| w25 | 46 | -0.090756 | 12.093 |
| w26 | 21 | 0.086861 | 0.194 |
| w27 | 2 | -0.087841 | -2.557 |
| w28 | 17 | 0.078878 | 1.193 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.134604 | -13.851 |
| w22 | 6 | 0.130117 | 1.372 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 27 | -0.066559 | 1.595 |
| w26 | 21 | 0.039487 | -4.505 |
| w27 | 3 | -0.138468 | -2.871 |
| w28 | 8 | -0.014712 | -9.002 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 15 | 0.017393 | 3.876 |
| w23 | 9 | 0.034036 | 2.822 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.208196 | -13.392 |
| w26 | 13 | -0.157122 | -15.108 |
| w27 | 13 | -0.089449 | -0.545 |
| w28 | 63 | 0.353587 | 37.76 |
| w29 | 10 | 0.068215 | 7.009 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | -0.06618 | -31.282 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.200163 | -18.938 |
| w28 | 12 | -0.034253 | -14.401 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | -0.212248 | -20.225 |
| w16 | 20 | -0.051007 | 15.252 |
| w17 | 19 | -0.056312 | -7.442 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.070127 | -0.011 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.088867 | -0.651 |
| w26 | 2 | -0.034358 | -0.366 |
| w27 | 6 | -0.156072 | -5.499 |
| w28 | 26 | 0.013703 | 3.71 |
| w29 | 15 | 0.016358 | 3.521 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 9 | -0.151522 | -18.891 |
| w14 | 8 | 0.103901 | 2.752 |
| w15 | 5 | -0.051951 | -1.556 |
| w16 | 30 | -0.035241 | 17.247 |
| w17 | 10 | -0.141286 | -6.493 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.219519 | -0.534 |
| w26 | 3 | -0.142176 | -3.109 |
| w27 | 9 | -0.072361 | -3.746 |
| w28 | 7 | -0.049055 | -9.646 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.09814 | 6.058 |
| w31 | 15 | -0.135056 | -15.14 |
| w32 | 8 | -0.136529 | -1.392 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.079907 | -10.097 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 16 | -0.163211 | -18.481 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.132197 | 13.139 |
| w28 | 23 | 0.011986 | -9.898 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21427 coin-days, 2980 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 356 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.4 % | 157 | 31.0 | 42.8 | 2909 | -0.057 % |
| choppy | 26.3 % | 216 | 22.0 | 26.0 | 71 | 0.506 % |
| falling | 42.4 % | 159 | 49.0 | 57.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 322 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 165 | 64.0 | 61.3 | 0 | - |
| agitated | 34.4 % | 141 | 40.0 | 52.2 | 2950 | -0.042 % |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 30 | -0.165 % |

**Regime**: false changes 69 of 605 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 87 | 19.0 | 24.7 | 0 | - |
| rising agitated | 15.7 % | 95 | 26.0 | 35.4 | 2879 | -0.056 % |
| choppy calm | 12.1 % | 123 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.8 % | 89 | 20.0 | 21.2 | 71 | 0.506 % |
| falling calm | 25.1 % | 121 | 31.0 | 44.4 | 0 | - |
| falling agitated | 9.9 % | 74 | 24.0 | 28.5 | 0 | - |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 30 | -0.165 % |
