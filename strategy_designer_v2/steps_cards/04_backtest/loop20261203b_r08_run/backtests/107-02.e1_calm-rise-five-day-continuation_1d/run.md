# Backtest of 107-02.e1_calm-rise-five-day-continuation_1d

- Plan: `../../../../03_test_plan/loop20261203b_r08_run/plans/107-02.e1_calm-rise-five-day-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH as XRPUSD, ATOMUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, LTCUSD, FILUSD, CRVUSD, TRXUSD, BCHUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.077725 | -11.817 |
| w15 | 11 | 0.180746 | 186.253 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.041792 | -0.028 |
| w18 | 10 | -0.117238 | -11.053 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.156952 | 0.0 |
| w22 | 0 | -0.126023 | 0.0 |
| w23 | 0 | 0.025373 | 0.0 |
| w24 | 11 | -0.185996 | -5.294 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.086006 | -10.948 |
| w30 | 14 | 0.076759 | -21.324 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 5 | -0.095814 | -6.018 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.131135 | -10.584 |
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
| w13 | 2 | -0.044023 | -5.492 |
| w14 | 16 | -0.022343 | 56.103 |
| w15 | 5 | -0.147745 | -8.571 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.199171 | -25.607 |
| w23 | 4 | -0.070158 | -4.124 |
| w24 | 17 | -0.177345 | -10.2 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.168759 | 16.442 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | -0.120296 | -10.477 |
| w25 | 7 | 0.025229 | 40.398 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.040404 | -2.356 |
| w30 | 8 | 0.009802 | -12.798 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.196789 | 0.586 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.073478 | -6.957 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.048008 | -2.833 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.066716 | 25.922 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.021166 | -0.145 |
| w30 | 14 | 0.156246 | -5.616 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | -0.044029 | 8.223 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.133608 | -6.367 |
| w14 | 5 | -0.069579 | -10.306 |
| w15 | 1 | -0.164236 | -18.938 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.108316 | -8.784 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.021152 | 0.736 |
| w22 | 20 | -0.053063 | -20.603 |
| w23 | 3 | -0.067705 | -13.908 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.103044 | -1.682 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.118805 | -5.518 |
| w30 | 8 | -0.042843 | -20.699 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | -0.182602 | 13.608 |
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
| w23 | 1 | -0.147874 | -5.7 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.24138 | -6.778 |
| w30 | 4 | -0.117164 | -7.232 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.036055 | -5.358 |
| w23 | 13 | -0.097745 | 2.834 |
| w24 | 38 | -0.167426 | 28.809 |
| w25 | 12 | -0.050668 | -5.824 |
| w26 | 9 | -0.0385 | -20.308 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.08418 | 48.215 |
| w30 | 18 | -0.026514 | -19.645 |
| w31 | 8 | -0.01611 | 3.253 |
| w32 | 39 | 0.073065 | -3.385 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | -0.058418 | -11.345 |
| w15 | 1 | -0.181294 | -22.358 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.070988 | -15.674 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.028393 | 6.994 |
| w25 | 1 | -0.057994 | 0.553 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.020799 | -2.728 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.161377 | -2.154 |
| w30 | 19 | -0.013016 | -19.164 |
| w31 | 0 | -0.034074 | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | -0.097736 | -2.288 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.006834 | -0.937 |
| w11 | 23 | 0.137118 | 42.13 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.090467 | -18.751 |
| w14 | 15 | 0.179455 | 57.073 |
| w15 | 6 | -0.12368 | -17.945 |
| w16 | 2 | 0.319034 | 16.535 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.111896 | -6.741 |
| w19 | 4 | -0.063719 | -5.446 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.058983 | -5.382 |
| w23 | 17 | -0.060253 | -9.783 |
| w24 | 8 | 0.022462 | 9.004 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.090395 | -6.457 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22889 coin-days, 2370 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 356 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.8 % | 162 | 35.0 | 47.7 | 2216 | 0.005 % |
| choppy | 24.6 % | 214 | 22.0 | 26.3 | 154 | 0.090 % |
| falling | 41.7 % | 168 | 48.5 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 332 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 169 | 65.0 | 63.3 | 2217 | -0.021 % |
| agitated | 35.0 % | 156 | 41.0 | 51.4 | 0 | - |
| unknown | 18.2 % | 195 | 19.0 | 21.4 | 153 | 0.468 % |

**Regime**: false changes 65 of 625 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.3 % | 95 | 19.0 | 27.2 | 2088 | -0.027 % |
| rising agitated | 16.2 % | 98 | 27.5 | 37.9 | 0 | - |
| choppy calm | 12.5 % | 132 | 19.0 | 21.6 | 129 | 0.081 % |
| choppy agitated | 7.6 % | 85 | 19.0 | 20.4 | 0 | - |
| falling calm | 23.0 % | 126 | 29.0 | 41.7 | 0 | - |
| falling agitated | 11.2 % | 82 | 31.0 | 31.4 | 0 | - |
| unknown | 18.2 % | 195 | 19.0 | 21.4 | 153 | 0.468 % |
