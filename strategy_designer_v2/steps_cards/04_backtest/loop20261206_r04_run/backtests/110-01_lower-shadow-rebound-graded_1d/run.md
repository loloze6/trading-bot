# Backtest of 110-01_lower-shadow-rebound-graded_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/110-01_lower-shadow-rebound-graded_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 30 | -0.060581 | 22.993 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 27 | -0.004428 | 3.717 |
| w14 | 29 | -0.071698 | -1.344 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 49 | 0.104309 | 24.343 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 48 | 0.135814 | 4.756 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | 0.008762 | -1.969 |
| w24 | 22 | 0.003031 | 2.044 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.067236 | 2.899 |
| w27 | 29 | -0.041378 | 0.804 |
| w28 | 27 | -0.016899 | -2.274 |
| w29 | 4 | 0.110927 | 10.206 |
| w30 | 27 | 0.036386 | -1.259 |
| w31 | 7 | -0.017407 | -2.487 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.10439 | -4.549 |
| w27 | 0 | None | 0.0 |
| w28 | 54 | 0.104949 | -9.884 |
| w29 | 24 | 0.05135 | 6.811 |
| w30 | 40 | -0.050104 | -15.087 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.033483 | -1.059 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.059636 | 4.21 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 40 | 0.100349 | 20.383 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 25 | 0.066645 | 2.222 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | 0.068865 | 9.714 |
| w26 | 17 | 0.110624 | 23.681 |
| w27 | 0 | None | 0.0 |
| w28 | 56 | 0.106671 | -0.93 |
| w29 | 6 | 0.099392 | 12.177 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | 0.040375 | 23.915 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 91 | 0.053617 | -13.399 |
| w27 | 20 | 0.014313 | 10.048 |
| w28 | 36 | 0.033488 | -6.202 |
| w29 | 0 | 0.006991 | 0.0 |
| w30 | 15 | -0.053066 | -7.661 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 52 | 0.082313 | 8.817 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.115119 | 2.075 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | 0.06258 | -11.945 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 50 | 0.104703 | -5.91 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.08078 | 7.972 |
| w27 | 21 | -0.024764 | 8.883 |
| w28 | 32 | -0.00681 | -5.312 |
| w29 | 5 | -0.073992 | -7.262 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 31 | 0.070287 | 1.549 |
| w21 | 21 | 0.019279 | -7.058 |
| w22 | 26 | 0.168184 | 36.3 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 33 | -0.020088 | -14.808 |
| w27 | 0 | None | 0.0 |
| w28 | 30 | 0.030196 | -1.248 |
| w29 | 22 | 0.022462 | 2.111 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 69 | 0.130401 | 8.192 |
| w21 | 11 | -0.047266 | -4.186 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | 0.027827 | 18.868 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | -0.007145 | -10.48 |
| w29 | 9 | 0.150033 | 16.198 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.046964 | -3.115 |
| w32 | 0 | 0.010713 | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 61 | 0.154716 | 12.709 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | -0.064788 | -9.012 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | -0.002503 | -0.364 |
| w29 | 7 | 0.235747 | 15.909 |
| w30 | 2 | -0.104503 | -5.677 |
| w31 | 7 | -0.0143 | -0.944 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 45 | 0.125384 | 20.32 |
| w21 | 6 | 0.003281 | -1.021 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.069546 | 6.959 |
| w26 | 94 | -0.032985 | -9.305 |
| w27 | 33 | -0.115941 | -6.768 |
| w28 | 9 | 0.107711 | 7.882 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 28 | 0.033386 | 21.967 |
| w8 | 7 | 0.056937 | 2.58 |
| w9 | 0 | None | 0.0 |
| w10 | 39 | -0.022655 | 1.541 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | 0.048603 | 6.439 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 44 | 0.096998 | 17.187 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 49 | 0.146769 | 9.678 |
| w21 | 9 | 0.132815 | 3.554 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.055641 | 5.331 |
| w28 | 4 | 0.095025 | 6.221 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 54 | 0.153531 | 7.698 |
| w32 | 12 | 0.009381 | 3.468 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 10 | -0.02327 | -3.415 |
| w12 | 0 | None | 0.0 |
| w13 | 31 | 0.047053 | 12.982 |
| w14 | 30 | -0.13396 | -6.847 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.060205 | 7.718 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 34 | -0.048101 | -2.376 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 55 | -0.013833 | -10.004 |
| w32 | 3 | 0.029685 | 1.333 |


## The regime (common/regime.md, A regime's measures)

26667 coin-days, 2743 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 399 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.7 % | 180 | 36.0 | 45.5 | 0 | - |
| choppy | 22.5 % | 239 | 21.0 | 25.2 | 23 | -0.453 % |
| falling | 46.8 % | 199 | 60.0 | 62.7 | 2720 | 0.113 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 380 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 207 | 65.0 | 63.1 | 0 | - |
| agitated | 33.3 % | 165 | 41.0 | 53.8 | 2693 | 0.111 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 50 | -0.037 % |

**Regime**: false changes 70 of 692 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 99 | 19.0 | 26.1 | 0 | - |
| rising agitated | 15.9 % | 106 | 30.0 | 40.0 | 0 | - |
| choppy calm | 11.1 % | 137 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 7.1 % | 91 | 20.0 | 20.9 | 23 | -0.453 % |
| falling calm | 28.2 % | 164 | 31.0 | 45.9 | 0 | - |
| falling agitated | 10.2 % | 87 | 29.0 | 31.4 | 2670 | 0.116 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 50 | -0.037 % |
