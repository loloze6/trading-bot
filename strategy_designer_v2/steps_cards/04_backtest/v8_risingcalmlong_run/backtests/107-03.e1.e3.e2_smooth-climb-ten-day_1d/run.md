# Backtest of 107-03.e1.e3.e2_smooth-climb-ten-day_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/107-03.e1.e3.e2_smooth-climb-ten-day_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.042417 | -4.375 |
| w15 | 9 | 0.306068 | 153.489 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.011312 | 0.981 |
| w18 | 4 | -0.208089 | -2.678 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.10517 | 0.0 |
| w22 | 0 | -0.003606 | 0.0 |
| w23 | 0 | -0.022571 | 0.0 |
| w24 | 9 | -0.199503 | -22.875 |
| w25 | 0 | -0.017001 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.113716 | 1.572 |
| w30 | 1 | -0.118801 | -1.03 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.001845 | 29.78 |
| w19 | 4 | -0.022463 | -2.088 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.130556 | -5.449 |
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

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | 0.018313 | 7.202 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 17 | 0.004341 | 19.095 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.2294 | -6.216 |
| w19 | 1 | -0.055619 | -5.416 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.119786 | -0.253 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.098571 | 140.026 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.028546 | 5.961 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.125917 | -6.64 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.019532 | -0.894 |
| w30 | 1 | -0.157158 | -1.17 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.070789 | 9.058 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.209212 | 6.209 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.048008 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.028288 | 14.115 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.001365 | -0.219 |
| w30 | 5 | -0.060632 | -2.492 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 8 | -0.063062 | 1.677 |
| w8 | 2 | -0.026391 | -2.133 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.046307 | -3.374 |
| w11 | 18 | 0.013328 | 4.419 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.119837 | -19.979 |
| w14 | 13 | 0.123351 | 64.096 |
| w15 | 4 | -0.056574 | -9.757 |
| w16 | 2 | 0.34187 | 27.355 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | 0.044555 | 1.584 |
| w19 | 0 | -0.037432 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.154366 | -11.205 |
| w23 | 13 | -0.155661 | -8.42 |
| w24 | 12 | -0.067046 | 11.845 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.13343 | -2.317 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 13 | 0.000238 | 2.236 |
| w2 | 13 | 0.068291 | 50.194 |
| w3 | 28 | 0.028191 | 67.858 |
| w4 | 3 | -0.16276 | -36.982 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.055269 | -0.7 |
| w11 | 6 | 0.174276 | 60.165 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.099967 | -6.906 |
| w14 | 12 | 0.032251 | 19.256 |
| w15 | 27 | 0.079966 | 153.032 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.120457 | -7.697 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.188744 | -15.715 |
| w23 | 9 | 0.023875 | 4.252 |
| w24 | 12 | -0.047525 | 13.78 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | -0.063645 | 4.138 |
| w28 | 3 | 0.053943 | 0.939 |
| w29 | 22 | 0.007096 | -1.757 |
| w30 | 18 | -0.113696 | -14.856 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.002558 | 5.971 |
| w14 | 2 | -0.044215 | -6.365 |
| w15 | 0 | -0.181294 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.140705 | -21.06 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.19932 | -2.857 |
| w25 | 1 | -0.111196 | 1.785 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.024826 | 5.646 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.101457 | 0.144 |
| w30 | 10 | -0.102071 | -7.892 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.042927 | 9.798 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.020562 | -0.899 |
| w30 | 7 | 0.059829 | 3.724 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.0287 | -1.247 |
| w30 | 2 | -0.167584 | -4.724 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.045685 | -4.01 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.084334 | -6.723 |
| w30 | 4 | -0.096854 | -4.54 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.187613 | -15.35 |


## The regime (common/regime.md, A regime's measures)

23373 coin-days, 2159 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 360 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.1 % | 163 | 34.0 | 46.1 | 2089 | 0.233 % |
| choppy | 23.1 % | 218 | 21.0 | 24.8 | 70 | 0.209 % |
| falling | 44.7 % | 171 | 62.0 | 61.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 353 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.8 % | 175 | 59.0 | 61.2 | 2019 | 0.193 % |
| agitated | 34.8 % | 160 | 41.5 | 50.9 | 0 | - |
| unknown | 19.4 % | 210 | 19.0 | 21.6 | 140 | 0.805 % |

**Regime**: false changes 64 of 632 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.7 % | 92 | 21.0 | 29.7 | 1962 | 0.192 % |
| rising agitated | 14.7 % | 95 | 27.0 | 36.3 | 0 | - |
| choppy calm | 11.0 % | 121 | 19.0 | 21.3 | 57 | 0.237 % |
| choppy agitated | 7.4 % | 88 | 19.0 | 19.8 | 0 | - |
| falling calm | 23.1 % | 127 | 28.0 | 42.5 | 0 | - |
| falling agitated | 12.6 % | 91 | 31.0 | 32.5 | 0 | - |
| unknown | 19.4 % | 210 | 19.0 | 21.6 | 140 | 0.805 % |
