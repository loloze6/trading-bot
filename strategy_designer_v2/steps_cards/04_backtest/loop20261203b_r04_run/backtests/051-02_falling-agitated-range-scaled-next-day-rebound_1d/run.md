# Backtest of 051-02_falling-agitated-range-scaled-next-day-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r04_run/plans/051-02_falling-agitated-range-scaled-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 15 | 0.133913 | 14.355 |
| w14 | 18 | 0.033702 | 10.39 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.016623 | 1.122 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.028463 | 4.198 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 32 | 0.028435 | -1.109 |
| w32 | 1 | 0.007528 | 0.167 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | -0.043287 | -8.372 |
| w22 | 7 | -0.028101 | -5.383 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.078284 | -20.111 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.10019 | 6.786 |
| w29 | 14 | -0.10664 | -14.8 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.123315 | 7.561 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.086624 | 14.128 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | 0.020162 | -1.633 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.087306 | 6.975 |
| w26 | 10 | 0.054812 | 5.789 |
| w27 | 0 | None | 0.0 |
| w28 | 27 | -0.013932 | -10.794 |
| w29 | 2 | -0.004392 | -0.292 |
| w30 | 0 | None | 0.0 |
| w31 | 15 | -0.063134 | -7.784 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 13 | 0.029809 | 1.967 |
| w27 | 5 | 0.094804 | 6.259 |
| w28 | 35 | 0.142026 | 9.897 |
| w29 | 14 | -0.061267 | -8.62 |
| w30 | 36 | 0.01648 | -13.884 |
| w31 | 1 | -0.02806 | -1.402 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.061916 | -7.196 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | 0.072904 | -0.081 |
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
| w26 | 10 | -0.002784 | -1.405 |
| w27 | 8 | -0.009838 | 5.638 |
| w28 | 19 | 0.022302 | -2.337 |
| w29 | 3 | -0.138056 | -7.172 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.064927 | 3.042 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.032816 | 4.377 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 21 | 0.186404 | 24.365 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 30 | 0.052536 | 0.064 |
| w26 | 9 | 0.177182 | 16.468 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 15 | 0.091359 | 13.438 |
| w32 | 16 | 0.048162 | 7.044 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 15 | 0.121332 | 9.435 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.066047 | 15.994 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 43 | -0.009966 | -22.617 |
| w21 | 19 | 0.057951 | -1.056 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.01296 | -1.115 |
| w27 | 14 | -0.059782 | -8.18 |
| w28 | 13 | 0.119131 | 10.692 |
| w29 | 4 | 0.017469 | 1.054 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | 0.025875 | -7.111 |
| w32 | 29 | 0.049107 | -4.635 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.054046 | -6.319 |
| w27 | 0 | None | 0.0 |
| w28 | 31 | 0.036179 | -8.05 |
| w29 | 0 | None | 0.0 |
| w30 | 36 | -0.067509 | -21.767 |
| w31 | 26 | -0.035009 | -12.4 |
| w32 | 1 | 0.059858 | 1.161 |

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
| w20 | 32 | 0.123362 | 14.662 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.041988 | -0.179 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.017764 | -0.506 |
| w29 | 4 | 0.102767 | 5.828 |
| w30 | 3 | -0.018218 | -1.514 |
| w31 | 3 | -0.013241 | -1.204 |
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
| w10 | 16 | -0.020985 | 2.325 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 13 | 0.062131 | 5.494 |
| w14 | 19 | 0.032859 | 10.675 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 21 | 0.090116 | 19.396 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 29 | -0.037605 | -14.747 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.031226 | -3.722 |
| w24 | 12 | 0.043889 | 3.098 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.072296 | -5.128 |
| w27 | 14 | -0.093857 | -12.102 |
| w28 | 13 | 0.016985 | -2.167 |
| w29 | 4 | 0.150544 | 12.348 |
| w30 | 16 | 0.032808 | -0.601 |
| w31 | 1 | -0.00635 | -0.779 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22645 coin-days, 1132 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 365 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.3 % | 163 | 32.0 | 43.5 | 0 | - |
| choppy | 25.8 % | 221 | 22.0 | 26.4 | 0 | - |
| falling | 42.9 % | 167 | 50.0 | 58.2 | 1132 | 0.071 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 341 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 173 | 64.0 | 60.7 | 0 | - |
| agitated | 35.0 % | 154 | 40.0 | 51.5 | 1132 | 0.071 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |

**Regime**: false changes 63 of 631 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 90 | 18.5 | 24.5 | 0 | - |
| rising agitated | 15.9 % | 100 | 27.0 | 35.9 | 0 | - |
| choppy calm | 12.2 % | 131 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.4 % | 89 | 20.0 | 21.3 | 0 | - |
| falling calm | 24.4 % | 127 | 29.0 | 43.5 | 0 | - |
| falling agitated | 10.7 % | 80 | 31.0 | 30.4 | 1132 | 0.071 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |
