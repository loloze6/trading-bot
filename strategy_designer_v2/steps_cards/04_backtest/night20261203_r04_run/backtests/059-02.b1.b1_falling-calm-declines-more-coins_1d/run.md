# Backtest of 059-02.b1.b1_falling-calm-declines-more-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/059-02.b1.b1_falling-calm-declines-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 38 | 0.028231 | 9.314 |
| w9 | 37 | 0.093089 | 95.106 |
| w10 | 8 | -0.051433 | -7.295 |
| w11 | 0 | None | 0.0 |
| w12 | 23 | -0.230008 | -31.431 |
| w13 | 14 | -0.065097 | -20.631 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 44 | -0.07717 | -6.446 |
| w20 | 9 | 0.105979 | 28.366 |
| w21 | 32 | 0.047244 | 22.86 |
| w22 | 2 | 0.004135 | -0.702 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.032234 | -7.735 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.224534 | -14.808 |
| w31 | 5 | 0.147223 | 36.628 |
| w32 | 26 | -0.113514 | -12.582 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.13682 | -7.506 |
| w19 | 56 | 0.060859 | 30.714 |
| w20 | 5 | 0.024524 | 10.546 |
| w21 | 43 | -0.064465 | 19.208 |
| w22 | 14 | -0.317318 | -22.026 |
| w23 | 11 | -0.010515 | -0.848 |
| w24 | 22 | 0.058079 | -22.617 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.065911 | 9.294 |
| w27 | 19 | 0.006946 | -34.083 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.009268 | -3.338 |
| w30 | 16 | -0.002795 | 13.576 |
| w31 | 21 | 0.027458 | 12.068 |
| w32 | 46 | 0.136008 | 49.837 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 32 | -0.049231 | 3.703 |
| w13 | 4 | -0.14516 | -10.353 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.010467 | 0.875 |
| w19 | 21 | -0.050165 | -4.127 |
| w20 | 0 | None | 0.0 |
| w21 | 32 | 0.011236 | 1.122 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.14977 | -17.57 |
| w24 | 19 | -0.114792 | -10.793 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.012889 | -12.582 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | -0.106006 | -3.113 |
| w31 | 31 | 0.057782 | 25.922 |
| w32 | 32 | 0.073029 | -12.11 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 26 | 0.057564 | -26.045 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.01684 | 2.762 |
| w27 | 34 | 0.009906 | -20.039 |
| w28 | 0 | None | 0.0 |
| w29 | 51 | -0.028065 | -0.116 |
| w30 | 17 | -0.000541 | 7.555 |
| w31 | 7 | -0.145181 | -3.463 |
| w32 | 41 | 0.008885 | -6.902 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 13 | 0.002222 | -21.372 |
| w22 | 5 | -0.074733 | -1.843 |
| w23 | 34 | -0.164583 | -15.686 |
| w24 | 33 | 0.068057 | -8.853 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.041205 | -9.45 |
| w30 | 16 | -0.031837 | 2.601 |
| w31 | 54 | 0.007582 | -1.575 |
| w32 | 41 | 0.050415 | 31.373 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 30 | 0.074631 | -16.524 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.090389 | 14.67 |
| w27 | 39 | -0.007409 | -16.688 |
| w28 | 2 | -0.124731 | -7.968 |
| w29 | 30 | -0.124905 | -18.951 |
| w30 | 43 | -0.063058 | 22.253 |
| w31 | 55 | -0.020109 | 3.042 |
| w32 | 54 | 0.045954 | 17.35 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | -0.091182 | -9.805 |
| w14 | 14 | -0.110262 | -19.462 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 46 | 0.063556 | 30.036 |
| w21 | 0 | -0.200511 | 0.0 |
| w22 | 0 | -0.217228 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.100292 | -8.705 |
| w26 | 9 | -0.052295 | -3.289 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.02464 | -6.973 |
| w30 | 16 | -0.032306 | 1.044 |
| w31 | 7 | 0.350382 | 38.881 |
| w32 | 45 | 0.05146 | 2.686 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 28 | -0.090406 | -22.562 |
| w22 | 16 | -0.055094 | -7.87 |
| w23 | 45 | -0.043664 | 31.612 |
| w24 | 38 | 0.082748 | -21.628 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.071854 | 13.979 |
| w27 | 34 | 0.08015 | -16.58 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.086058 | -10.804 |
| w30 | 37 | -0.050184 | 6.283 |
| w31 | 45 | -0.001598 | -10.459 |
| w32 | 20 | -0.097663 | -14.331 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | 0.046299 | 6.533 |
| w27 | 20 | -0.048102 | -22.483 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.115201 | -4.478 |
| w30 | 0 | None | 0.0 |
| w31 | 47 | 0.130689 | 19.57 |
| w32 | 5 | -0.125876 | -7.098 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.112923 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 39 | -0.017263 | 28.521 |
| w9 | 42 | 0.043211 | 41.145 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 48 | 0.094481 | 27.654 |
| w13 | 16 | -0.115176 | -15.681 |
| w14 | 19 | -0.090707 | -19.766 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.069366 | -8.103 |
| w19 | 53 | 0.016253 | 21.608 |
| w20 | 8 | 0.043852 | 23.619 |
| w21 | 33 | -0.039028 | -20.447 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 32 | -0.092413 | -17.739 |
| w25 | 11 | -0.011257 | -1.687 |
| w26 | 21 | 0.100421 | 3.923 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.058408 | -11.318 |
| w30 | 0 | None | 0.0 |
| w31 | 43 | -0.001833 | 11.007 |
| w32 | 48 | 0.062823 | 22.832 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | 0.097759 | 16.783 |
| w20 | 34 | 0.03882 | 17.54 |
| w21 | 32 | -0.065407 | -23.69 |
| w22 | 2 | -0.072547 | -2.469 |
| w23 | 51 | 0.001618 | 35.412 |
| w24 | 29 | 0.049689 | -19.756 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.028561 | 14.567 |
| w27 | 12 | 0.042406 | 0.477 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.054781 | -6.643 |
| w30 | 1 | 0.500668 | 9.266 |
| w31 | 44 | 0.126732 | 11.233 |
| w32 | 42 | -0.095766 | -18.088 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 5452 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 71 | -0.636 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 5381 | 0.034 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 5378 | 0.026 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 74 | -0.017 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 71 | -0.636 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 5307 | 0.035 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 74 | -0.017 % |
