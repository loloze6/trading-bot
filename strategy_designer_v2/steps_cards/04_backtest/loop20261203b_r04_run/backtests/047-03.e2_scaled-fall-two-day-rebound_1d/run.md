# Backtest of 047-03.e2_scaled-fall-two-day-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r04_run/plans/047-03.e2_scaled-fall-two-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 27 | 0.133913 | 9.765 |
| w14 | 25 | 0.033702 | -5.461 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.016623 | 0.62 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.028463 | 3.661 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 41 | 0.028435 | 0.739 |
| w32 | 2 | 0.007528 | 1.379 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 19 | -0.043287 | -9.895 |
| w22 | 11 | -0.028101 | 3.884 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.078284 | -13.981 |
| w27 | 0 | None | 0.0 |
| w28 | 21 | 0.10019 | 2.878 |
| w29 | 16 | -0.10664 | -13.006 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.123315 | 10.04 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.086624 | 13.85 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 19 | 0.020162 | 6.207 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | 0.087306 | 0.241 |
| w26 | 12 | 0.054812 | 6.915 |
| w27 | 0 | None | 0.0 |
| w28 | 36 | -0.013932 | -5.129 |
| w29 | 2 | -0.004392 | -0.674 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.063134 | 5.435 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 14 | 0.029809 | 0.784 |
| w27 | 7 | 0.094804 | 0.63 |
| w28 | 48 | 0.142026 | -2.169 |
| w29 | 21 | -0.061267 | -1.299 |
| w30 | 38 | 0.01648 | -11.088 |
| w31 | 1 | -0.02806 | -1.465 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.061916 | -3.097 |
| w27 | 0 | None | 0.0 |
| w28 | 26 | 0.072904 | 3.533 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.002784 | 2.253 |
| w27 | 12 | -0.009838 | 6.722 |
| w28 | 22 | 0.022302 | 0.764 |
| w29 | 3 | -0.138056 | -7.11 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.064927 | 1.428 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.032816 | 4.758 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 34 | 0.186404 | 35.807 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 38 | 0.052536 | 1.894 |
| w26 | 14 | 0.177182 | 16.469 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.091359 | 14.482 |
| w32 | 23 | 0.048162 | 11.439 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 25 | 0.121332 | 7.411 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 23 | 0.066047 | 22.654 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 60 | -0.009966 | -34.433 |
| w21 | 25 | 0.057951 | 4.004 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.01296 | -1.064 |
| w27 | 19 | -0.059782 | -15.029 |
| w28 | 16 | 0.119131 | 16.834 |
| w29 | 4 | 0.017469 | -0.882 |
| w30 | 0 | None | 0.0 |
| w31 | 27 | 0.025875 | -0.1 |
| w32 | 37 | 0.049107 | 0.224 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.054046 | -4.01 |
| w27 | 0 | None | 0.0 |
| w28 | 42 | 0.036179 | 4.292 |
| w29 | 0 | None | 0.0 |
| w30 | 39 | -0.067509 | -12.704 |
| w31 | 35 | -0.035009 | -5.702 |
| w32 | 2 | 0.059858 | 4.769 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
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

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 47 | 0.123362 | 8.519 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.041988 | -3.916 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | -0.017764 | 0.549 |
| w29 | 5 | 0.102767 | 5.769 |
| w30 | 3 | -0.018218 | -5.524 |
| w31 | 5 | -0.013241 | -0.161 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 23 | -0.020985 | 23.216 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | 0.062131 | 2.879 |
| w14 | 24 | 0.032859 | 0.882 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 30 | 0.090116 | 18.216 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 36 | -0.037605 | -4.003 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | -0.031226 | -4.603 |
| w24 | 15 | 0.043889 | -1.237 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.072296 | -5.128 |
| w27 | 18 | -0.093857 | -13.036 |
| w28 | 20 | 0.016985 | -5.233 |
| w29 | 5 | 0.150544 | 18.873 |
| w30 | 20 | 0.032808 | 3.044 |
| w31 | 2 | -0.00635 | -0.631 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22645 coin-days, 1561 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 365 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.3 % | 163 | 32.0 | 43.5 | 0 | - |
| choppy | 25.8 % | 221 | 22.0 | 26.4 | 4 | 1.583 % |
| falling | 42.9 % | 167 | 50.0 | 58.2 | 1557 | 0.100 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 341 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 173 | 64.0 | 60.7 | 0 | - |
| agitated | 35.0 % | 154 | 40.0 | 51.5 | 1551 | 0.107 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 10 | -0.412 % |

**Regime**: false changes 63 of 631 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 90 | 18.5 | 24.5 | 0 | - |
| rising agitated | 15.9 % | 100 | 27.0 | 35.9 | 0 | - |
| choppy calm | 12.2 % | 131 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.4 % | 89 | 20.0 | 21.3 | 4 | 1.583 % |
| falling calm | 24.4 % | 127 | 29.0 | 43.5 | 0 | - |
| falling agitated | 10.7 % | 80 | 31.0 | 30.4 | 1547 | 0.103 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 10 | -0.412 % |
