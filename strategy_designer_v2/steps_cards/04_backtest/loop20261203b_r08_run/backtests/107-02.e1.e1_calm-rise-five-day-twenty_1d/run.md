# Backtest of 107-02.e1.e1_calm-rise-five-day-twenty_1d

- Plan: `../../../../03_test_plan/loop20261203b_r08_run/plans/107-02.e1.e1_calm-rise-five-day-twenty_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH as XRPUSD, ATOMUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, LTCUSD, FILUSD, CRVUSD, TRXUSD, BCHUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.077725 | -9.062 |
| w15 | 8 | 0.180746 | 178.216 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.041792 | -0.028 |
| w18 | 8 | -0.117238 | -11.384 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.156952 | 0.0 |
| w22 | 0 | -0.126023 | 0.0 |
| w23 | 0 | 0.025373 | 0.0 |
| w24 | 5 | -0.185996 | -2.709 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.086006 | -16.321 |
| w30 | 13 | 0.076759 | -22.579 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | -0.095814 | -9.053 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.131135 | -21.324 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.044023 | -11.145 |
| w14 | 9 | -0.022343 | 61.603 |
| w15 | 5 | -0.147745 | 3.876 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.199171 | -31.854 |
| w23 | 3 | -0.070158 | -9.214 |
| w24 | 5 | -0.177345 | -6.605 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.168759 | 21.009 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | -0.120296 | 1.876 |
| w25 | 7 | 0.025229 | 25.876 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.040404 | 0.932 |
| w30 | 6 | 0.009802 | -17.419 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.196789 | 4.625 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.073478 | -12.537 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.048008 | -0.953 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.066716 | 19.64 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.021166 | -0.145 |
| w30 | 13 | 0.156246 | -20.106 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | -0.044029 | 26.807 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.133608 | -18.142 |
| w14 | 3 | -0.069579 | -3.404 |
| w15 | 1 | -0.164236 | -26.92 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.108316 | -9.258 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.021152 | 0.736 |
| w22 | 15 | -0.053063 | 0.388 |
| w23 | 3 | -0.067705 | -6.618 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.103044 | 1.512 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.118805 | -12.444 |
| w30 | 5 | -0.042843 | -20.033 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | -0.182602 | 45.166 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | -0.147874 | -5.9 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.24138 | -6.778 |
| w30 | 3 | -0.117164 | -12.109 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.036055 | -5.188 |
| w23 | 6 | -0.097745 | 1.79 |
| w24 | 12 | -0.167426 | 84.978 |
| w25 | 10 | -0.050668 | -6.265 |
| w26 | 5 | -0.0385 | -1.234 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.08418 | 50.785 |
| w30 | 13 | -0.026514 | -22.276 |
| w31 | 6 | -0.01611 | 4.12 |
| w32 | 23 | 0.073065 | -5.461 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | -0.058418 | -11.682 |
| w15 | 1 | -0.181294 | -26.546 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.070988 | -28.377 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.028393 | 7.096 |
| w25 | 2 | -0.057994 | -1.913 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.020799 | -15.944 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.161377 | 10.273 |
| w30 | 11 | -0.013016 | -27.319 |
| w31 | 0 | -0.034074 | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | -0.097736 | -1.849 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.006834 | -0.937 |
| w11 | 10 | 0.137118 | 29.609 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.090467 | -17.212 |
| w14 | 9 | 0.179455 | 79.426 |
| w15 | 6 | -0.12368 | -25.803 |
| w16 | 2 | 0.319034 | 17.464 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.111896 | -6.059 |
| w19 | 4 | -0.063719 | -13.224 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.058983 | -2.08 |
| w23 | 8 | -0.060253 | -12.217 |
| w24 | 7 | 0.022462 | 17.147 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.090395 | -8.533 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22889 coin-days, 3047 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 356 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.8 % | 162 | 35.0 | 47.7 | 2585 | 0.033 % |
| choppy | 24.6 % | 214 | 22.0 | 26.3 | 462 | 0.048 % |
| falling | 41.7 % | 168 | 48.5 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 332 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 169 | 65.0 | 63.3 | 2638 | 0.006 % |
| agitated | 35.0 % | 156 | 41.0 | 51.4 | 0 | - |
| unknown | 18.2 % | 195 | 19.0 | 21.4 | 409 | 0.223 % |

**Regime**: false changes 65 of 625 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.3 % | 95 | 19.0 | 27.2 | 2261 | -0.009 % |
| rising agitated | 16.2 % | 98 | 27.5 | 37.9 | 0 | - |
| choppy calm | 12.5 % | 132 | 19.0 | 21.6 | 377 | 0.094 % |
| choppy agitated | 7.6 % | 85 | 19.0 | 20.4 | 0 | - |
| falling calm | 23.0 % | 126 | 29.0 | 41.7 | 0 | - |
| falling agitated | 11.2 % | 82 | 31.0 | 31.4 | 0 | - |
| unknown | 18.2 % | 195 | 19.0 | 21.4 | 409 | 0.223 % |
