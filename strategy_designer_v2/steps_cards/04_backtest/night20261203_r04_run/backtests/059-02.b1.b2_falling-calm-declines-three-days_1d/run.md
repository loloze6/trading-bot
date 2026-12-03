# Backtest of 059-02.b1.b2_falling-calm-declines-three-days_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/059-02.b1.b2_falling-calm-declines-three-days_1d.md`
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
| w8 | 37 | 0.028231 | 10.23 |
| w9 | 35 | 0.093089 | 94.544 |
| w10 | 7 | -0.051433 | -6.025 |
| w11 | 0 | None | 0.0 |
| w12 | 21 | -0.230008 | -33.25 |
| w13 | 13 | -0.065097 | -10.934 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 45 | -0.07717 | -7.249 |
| w20 | 8 | 0.105979 | 17.895 |
| w21 | 34 | 0.047244 | 14.471 |
| w22 | 2 | 0.004135 | -0.557 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.032234 | -7.856 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.224534 | -15.184 |
| w31 | 5 | 0.147223 | 36.628 |
| w32 | 28 | -0.113514 | -12.051 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.13682 | -7.678 |
| w19 | 55 | 0.060859 | 30.093 |
| w20 | 5 | 0.024524 | -0.951 |
| w21 | 43 | -0.064465 | 10.941 |
| w22 | 15 | -0.317318 | -20.483 |
| w23 | 12 | -0.010515 | -0.786 |
| w24 | 20 | 0.058079 | -17.031 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.065911 | 9.294 |
| w27 | 15 | 0.006946 | -17.976 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.009268 | -2.72 |
| w30 | 16 | -0.002795 | 13.487 |
| w31 | 21 | 0.027458 | 11.745 |
| w32 | 44 | 0.136008 | 48.448 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 37 | -0.049231 | 2.75 |
| w13 | 5 | -0.14516 | -5.104 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.010467 | -1.129 |
| w19 | 20 | -0.050165 | -7.783 |
| w20 | 0 | None | 0.0 |
| w21 | 34 | 0.011236 | -0.047 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.14977 | -8.624 |
| w24 | 18 | -0.114792 | -10.596 |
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
| w24 | 12 | 0.012889 | -7.683 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | -0.106006 | -4.871 |
| w31 | 32 | 0.057782 | 24.816 |
| w32 | 35 | 0.073029 | -8.714 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 24 | 0.057564 | -18.207 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.01684 | 2.762 |
| w27 | 33 | 0.009906 | -17.269 |
| w28 | 0 | None | 0.0 |
| w29 | 50 | -0.028065 | -2.437 |
| w30 | 19 | -0.000541 | 5.54 |
| w31 | 4 | -0.145181 | -3.307 |
| w32 | 40 | 0.008885 | -6.786 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 15 | 0.002222 | -8.053 |
| w22 | 5 | -0.074733 | -1.17 |
| w23 | 33 | -0.164583 | -22.304 |
| w24 | 29 | 0.068057 | -4.886 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.041205 | -6.599 |
| w30 | 16 | -0.031837 | 1.815 |
| w31 | 55 | 0.007582 | -0.889 |
| w32 | 41 | 0.050415 | 28.038 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 29 | 0.074631 | -13.829 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.090389 | 14.67 |
| w27 | 37 | -0.007409 | -15.747 |
| w28 | 2 | -0.124731 | -2.384 |
| w29 | 29 | -0.124905 | -23.603 |
| w30 | 43 | -0.063058 | 19.081 |
| w31 | 55 | -0.020109 | 1.997 |
| w32 | 56 | 0.045954 | 23.037 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 15 | -0.091182 | -7.621 |
| w14 | 17 | -0.110262 | -17.091 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 47 | 0.063556 | 26.419 |
| w21 | 0 | -0.200511 | 0.0 |
| w22 | 0 | -0.217228 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.100292 | -11.864 |
| w26 | 9 | -0.052295 | -8.36 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.02464 | -5.159 |
| w30 | 17 | -0.032306 | 3.128 |
| w31 | 6 | 0.350382 | 45.082 |
| w32 | 46 | 0.05146 | 2.845 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | -0.090406 | -18.257 |
| w22 | 23 | -0.055094 | -7.034 |
| w23 | 47 | -0.043664 | 28.93 |
| w24 | 34 | 0.082748 | -19.624 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.071854 | 13.979 |
| w27 | 33 | 0.08015 | -16.572 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.086058 | -9.935 |
| w30 | 37 | -0.050184 | 5.904 |
| w31 | 43 | -0.001598 | -8.646 |
| w32 | 21 | -0.097663 | -14.234 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | 0.046299 | 5.406 |
| w27 | 20 | -0.048102 | -23.418 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.115201 | -8.063 |
| w30 | 0 | None | 0.0 |
| w31 | 46 | 0.130689 | 20.884 |
| w32 | 7 | -0.125876 | -3.828 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.112923 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 40 | -0.017263 | 27.036 |
| w9 | 40 | 0.043211 | 43.364 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 49 | 0.094481 | 24.933 |
| w13 | 15 | -0.115176 | -11.458 |
| w14 | 18 | -0.090707 | -18.845 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.069366 | -7.088 |
| w19 | 53 | 0.016253 | 20.043 |
| w20 | 8 | 0.043852 | 13.641 |
| w21 | 31 | -0.039028 | -16.015 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 33 | -0.092413 | -15.522 |
| w25 | 12 | -0.011257 | -4.072 |
| w26 | 18 | 0.100421 | 6.563 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.058408 | -10.01 |
| w30 | 0 | None | 0.0 |
| w31 | 43 | -0.001833 | 12.317 |
| w32 | 48 | 0.062823 | 20.901 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | 0.097759 | 12.805 |
| w20 | 34 | 0.03882 | 8.512 |
| w21 | 29 | -0.065407 | -20.377 |
| w22 | 3 | -0.072547 | -1.698 |
| w23 | 51 | 0.001618 | 29.627 |
| w24 | 29 | 0.049689 | -14.29 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.028561 | 14.567 |
| w27 | 12 | 0.042406 | 1.16 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.054781 | -5.256 |
| w30 | 1 | 0.500668 | 9.095 |
| w31 | 45 | 0.126732 | 14.068 |
| w32 | 42 | -0.095766 | -18.127 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 5151 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 18 | -0.820 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 5133 | 0.040 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 5124 | 0.038 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 27 | -0.237 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 18 | -0.820 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 5106 | 0.041 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 27 | -0.237 % |
