# Backtest of 103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | 0.109656 | 7.269 |
| w15 | 18 | 0.160804 | 6.566 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | -0.016375 | -23.446 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | 0.112919 | 35.304 |
| w23 | 9 | 0.311658 | 73.207 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.085251 | 1.82 |
| w27 | 4 | 0.10916 | 16.762 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.035051 | 8.939 |
| w30 | 12 | -0.025112 | 4.47 |
| w31 | 3 | 0.037758 | -13.851 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | 0.129882 | -12.188 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.028838 | -17.269 |
| w22 | 21 | 0.073879 | -12.171 |
| w23 | 5 | 0.034066 | -1.007 |
| w24 | 6 | 0.060948 | 17.875 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.066177 | -16.296 |
| w30 | 13 | 0.059035 | -27.02 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.166513 | -20.541 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.080555 | -0.847 |
| w16 | 2 | -0.0042 | 8.093 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.077261 | 25.053 |
| w19 | 15 | -0.072968 | -29.326 |
| w20 | 1 | -0.0303 | -13.155 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.253605 | -5.177 |
| w25 | 4 | 0.086102 | -8.284 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.017968 | 0.547 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.150027 | 13.508 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.059376 | -3.66 |
| w30 | 5 | -0.056442 | -16.133 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.132084 | 21.105 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | 0.089875 | 36.238 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.041923 | 26.432 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.028832 | -23.446 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.054605 | 5.176 |
| w23 | 11 | -0.135098 | -17.912 |
| w24 | 10 | 0.123995 | 27.021 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.031801 | 23.135 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.072097 | -28.087 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.001202 | -8.544 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 13 | 0.111248 | -6.369 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.035625 | 4.03 |
| w11 | 5 | -0.006126 | 6.922 |
| w12 | 7 | -0.111741 | -15.344 |
| w13 | 6 | 0.039973 | 18.004 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | -0.135577 | -22.618 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.05869 | -3.281 |
| w24 | 5 | 0.099212 | 8.373 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.101588 | 3.022 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 7 | 0.029615 | -4.796 |
| w24 | 7 | 0.064553 | 4.002 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.065468 | 32.465 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.011257 | -6.357 |
| w30 | 11 | -0.065528 | -22.474 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.055764 | 7.182 |
| w14 | 4 | 0.129558 | 5.968 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.063804 | 5.403 |
| w18 | 27 | -0.017902 | 0.865 |
| w19 | 4 | 0.042481 | -2.893 |
| w21 | 0 | -0.217041 | 0.0 |
| w22 | 0 | 0.171706 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.018857 | -0.95 |
| w25 | 11 | 0.092658 | 12.134 |
| w26 | 3 | 0.017806 | 8.674 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.003206 | 0.441 |
| w30 | 7 | 0.065174 | -5.252 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.009346 | -5.976 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 9 | -0.149379 | -23.038 |
| w13 | 10 | 0.057912 | 7.21 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.005638 | -6.199 |
| w19 | 7 | -0.131395 | -31.22 |
| w20 | 2 | 0.064869 | 0.903 |
| w21 | 4 | 0.025243 | 4.714 |
| w22 | 19 | 0.106736 | 27.866 |
| w23 | 21 | -0.003225 | -24.127 |
| w24 | 11 | 0.021281 | 13.278 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.055859 | 45.864 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.190295 | -12.171 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.049103 | -35.025 |
| w22 | 1 | -0.121196 | -5.603 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.146594 | 13.116 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.136838 | 50.916 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.062457 | -7.624 |
| w30 | 8 | 0.04438 | -13.445 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.095567 | -34.807 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 9 | 0.119127 | -23.23 |
| w24 | 14 | 0.118909 | -1.396 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.212013 | 56.132 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.054223 | -10.379 |
| w30 | 5 | -0.251889 | -9.456 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.100884 | -17.262 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 2009 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 69 | 0.215 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 1865 | 0.051 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 75 | -0.415 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1953 | 0.032 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 56 | 0.261 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 69 | 0.215 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 1812 | 0.049 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 72 | -0.571 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 56 | 0.261 % |
