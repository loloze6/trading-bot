# Backtest of 133-03.e2.e2.e1_twenty-day-volume-lean_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e2.e1_twenty-day-volume-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.028757 | -1.169 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | 0.01487 | 1.274 |
| w15 | 16 | 0.118244 | 74.38 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.060101 | 2.074 |
| w18 | 9 | -0.183324 | -12.624 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.001737 | 0.0 |
| w23 | 0 | 0.190381 | 0.0 |
| w24 | 11 | -0.036189 | 1.427 |
| w25 | 3 | -0.123182 | -11.809 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.102959 | -4.17 |
| w30 | 16 | 0.055341 | -2.645 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.140032 | -3.445 |
| w16 | 6 | -0.105738 | -2.451 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | 0.024664 | 19.475 |
| w19 | 4 | -0.100198 | -1.831 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.122705 | -4.422 |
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

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 18 | -0.02634 | -3.764 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 18 | 0.065467 | 21.653 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.208686 | -0.971 |
| w19 | 0 | 0.070986 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.080794 | 103.915 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.150216 | 42.963 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.156856 | -7.141 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.031144 | 1.585 |
| w30 | 2 | -0.118974 | -9.868 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.015306 | 3.85 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.011452 | 0.175 |
| w18 | 1 | -0.294777 | -6.404 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | 0.001638 | 7.309 |
| w25 | 3 | -0.10666 | -13.538 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.012212 | -0.532 |
| w30 | 1 | -0.060878 | -2.235 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 16 | 0.212659 | 105.235 |
| w5 | 0 | None | 0.0 |
| w6 | 17 | -0.038951 | 3.212 |
| w7 | 0 | -0.041138 | 0.0 |
| w8 | 2 | 0.016129 | 0.131 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 27 | 0.007789 | 8.455 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.077273 | 0.0 |
| w14 | 16 | 0.169406 | 62.111 |
| w15 | 6 | 0.095452 | 13.292 |
| w16 | 2 | 0.332887 | 58.835 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | 0.006546 | 0.507 |
| w19 | 3 | 0.005652 | -10.553 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.003583 | 11.462 |
| w23 | 25 | 0.013191 | -2.333 |
| w24 | 3 | -0.022584 | -1.676 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.106731 | 2.38 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | 0.036938 | 6.497 |
| w2 | 9 | -0.03995 | -1.088 |
| w3 | 33 | 0.074908 | 38.743 |
| w4 | 3 | -0.242354 | -11.636 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.043143 | -2.0 |
| w11 | 11 | 0.036914 | 29.312 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 27 | 0.018206 | 14.14 |
| w15 | 26 | 0.064625 | 79.323 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.053274 | -3.39 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.106149 | 23.784 |
| w23 | 28 | -0.007329 | -9.655 |
| w24 | 8 | -0.08834 | -1.021 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.037282 | 6.173 |
| w28 | 4 | 0.101714 | 2.184 |
| w29 | 12 | -0.033734 | -0.738 |
| w30 | 17 | -0.002584 | -4.883 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.051012 | -0.998 |
| w11 | 21 | 0.010931 | -2.656 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.109194 | -5.922 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.060443 | -1.414 |
| w25 | 1 | -0.12842 | -4.032 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.011913 | 3.691 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.019024 | 3.642 |
| w30 | 22 | -0.14878 | -21.85 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | 0.053034 | -0.013 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.121769 | -0.011 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.027862 | -2.459 |
| w30 | 5 | -0.071341 | -2.095 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | 0.031918 | 4.797 |
| w25 | 3 | 0.193241 | 1.295 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.028766 | -0.841 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.088718 | 2.197 |
| w23 | 28 | -0.043261 | -5.665 |
| w24 | 22 | 0.189091 | 82.912 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.080321 | -6.461 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.142157 | -4.69 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.080247 | -11.313 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 1639 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 1603 | 0.325 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 36 | 0.149 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 1580 | 0.300 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 59 | 0.886 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 1548 | 0.304 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 32 | 0.119 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 59 | 0.886 % |
