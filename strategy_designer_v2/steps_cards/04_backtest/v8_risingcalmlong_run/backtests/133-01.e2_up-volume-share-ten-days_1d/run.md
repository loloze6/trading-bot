# Backtest of 133-01.e2_up-volume-share-ten-days_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-01.e2_up-volume-share-ten-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.034935 | -3.476 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.069151 | -3.183 |
| w15 | 8 | 0.105717 | 75.208 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.023406 | 1.383 |
| w18 | 4 | -0.19137 | -16.19 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.079667 | 0.0 |
| w22 | 0 | -0.067802 | 0.0 |
| w23 | 0 | 0.12945 | 0.0 |
| w24 | 4 | -0.125217 | -9.282 |
| w25 | 1 | -0.107909 | -3.216 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.106308 | -3.311 |
| w30 | 5 | -0.058734 | -18.44 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.135129 | 15.977 |
| w16 | 3 | 0.055008 | 13.212 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.087713 | 18.697 |
| w19 | 3 | -0.058906 | -6.719 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.10784 | -7.516 |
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
| w11 | 6 | -0.027261 | -5.354 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | 0.06568 | 23.533 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.374744 | 12.582 |
| w19 | 1 | -0.104232 | -5.356 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.153429 | -1.896 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.080226 | 74.707 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.056142 | 26.865 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.1504 | -9.171 |
| w23 | 1 | -0.011725 | -3.686 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.063657 | -5.294 |
| w30 | 4 | -0.027841 | -5.893 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.102472 | 5.047 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.030225 | 8.102 |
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
| w17 | 2 | -0.042647 | -3.523 |
| w18 | 2 | -0.108368 | -6.366 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.098753 | -5.428 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.044118 | 11.872 |
| w25 | 1 | -0.120134 | -3.772 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.027029 | -0.961 |
| w30 | 4 | 0.028737 | -0.504 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 3 | 0.175586 | 78.488 |
| w5 | 0 | None | 0.0 |
| w6 | 8 | 0.162343 | 71.408 |
| w7 | 3 | 0.023689 | 7.555 |
| w8 | 2 | -0.056069 | -6.353 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.061509 | -2.441 |
| w11 | 14 | 0.052336 | 15.255 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.104282 | -12.08 |
| w14 | 7 | 0.140795 | 57.781 |
| w15 | 3 | -0.069725 | -2.222 |
| w16 | 2 | 0.333418 | 28.986 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | 0.054476 | 2.411 |
| w19 | 1 | -0.088809 | -7.389 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.066158 | 11.123 |
| w23 | 16 | 0.00695 | -8.434 |
| w24 | 5 | 0.009143 | 5.765 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.030449 | -1.76 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | 0.032821 | 9.687 |
| w2 | 8 | 0.129581 | 49.94 |
| w3 | 16 | 0.073692 | 83.672 |
| w4 | 3 | -0.178285 | -25.043 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.036173 | -0.371 |
| w11 | 4 | 0.160419 | 32.579 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.085354 | -10.352 |
| w14 | 9 | 0.056081 | 25.045 |
| w15 | 14 | -0.036778 | 80.812 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.18938 | -13.674 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.162997 | 5.461 |
| w23 | 11 | 0.032865 | -6.694 |
| w24 | 5 | 0.022811 | 19.589 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.127742 | 1.713 |
| w28 | 7 | 0.042258 | 0.027 |
| w29 | 13 | -0.028862 | 2.327 |
| w30 | 7 | 0.025162 | -5.773 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.075197 | -2.996 |
| w11 | 8 | 0.05926 | 6.592 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.019648 | 2.282 |
| w14 | 2 | -0.101395 | -7.98 |
| w15 | 1 | -0.366983 | -11.844 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.178998 | -15.427 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.036895 | 10.42 |
| w25 | 1 | -0.123692 | 2.365 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.038935 | 4.755 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.049314 | 6.019 |
| w30 | 10 | -0.16505 | -13.604 |
| w31 | 1 | -0.130213 | -5.192 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | -0.026286 | -4.941 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.01733 | 2.198 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.036492 | -1.975 |
| w30 | 5 | 0.052742 | 6.292 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | -0.047273 | 0.135 |
| w25 | 2 | 0.179915 | 8.975 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.047929 | -1.494 |
| w30 | 6 | -0.06679 | -5.635 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.096105 | 2.001 |
| w23 | 7 | 0.056598 | 2.789 |
| w24 | 9 | 0.163297 | 174.879 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.133157 | -11.428 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.10114 | -5.795 |
| w30 | 5 | 0.001066 | -5.864 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.12392 | -10.774 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 3317 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 3209 | 0.184 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 108 | 0.336 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 3156 | 0.181 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 161 | 0.347 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 3060 | 0.178 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 96 | 0.283 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 161 | 0.347 % |
