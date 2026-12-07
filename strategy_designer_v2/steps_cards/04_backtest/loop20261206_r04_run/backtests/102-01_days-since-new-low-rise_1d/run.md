# Backtest of 102-01_days-since-new-low-rise_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/102-01_days-since-new-low-rise_1d.md`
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
| w10 | 12 | -0.070586 | 2.234 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.024419 | 7.363 |
| w14 | 14 | -0.062465 | -1.078 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.017185 | 7.229 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | 0.051375 | -1.323 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.021431 | -1.896 |
| w24 | 10 | 0.013449 | 3.838 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.00622 | -1.605 |
| w27 | 11 | -0.054966 | 0.979 |
| w28 | 7 | 0.019327 | 1.347 |
| w29 | 3 | 0.117644 | 15.044 |
| w30 | 11 | -0.104725 | -6.259 |
| w31 | 4 | 0.03763 | -0.462 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.10439 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.004222 | -12.927 |
| w29 | 10 | -0.014791 | -1.275 |
| w30 | 14 | -0.018045 | -13.456 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.047737 | -0.527 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.103954 | 11.229 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.021715 | 8.431 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.098409 | 6.342 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.041143 | 1.918 |
| w26 | 8 | 0.059349 | 15.739 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | -0.025773 | -13.437 |
| w29 | 4 | 0.126305 | 9.164 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.218464 | 31.798 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | -0.039671 | -20.418 |
| w27 | 9 | 0.040929 | 1.563 |
| w28 | 11 | 0.026803 | -4.573 |
| w29 | 2 | 0.006991 | -4.969 |
| w30 | 6 | -0.030843 | -6.837 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 17 | 0.101209 | 9.122 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.151402 | -4.658 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.059994 | -16.328 |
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
| w20 | 19 | 0.055512 | -4.483 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.098519 | 9.289 |
| w27 | 9 | -0.026019 | 0.452 |
| w28 | 10 | 0.034906 | -3.667 |
| w29 | 4 | -0.127334 | -9.391 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.10406 | 8.597 |
| w21 | 5 | -0.087162 | -8.088 |
| w22 | 6 | 0.128953 | 26.53 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.060116 | -5.735 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.047432 | 1.175 |
| w29 | 6 | -0.020623 | -0.678 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 23 | 0.084116 | 2.013 |
| w21 | 3 | -0.132366 | -2.272 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.008477 | 2.299 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.031185 | -1.659 |
| w29 | 3 | 0.169777 | 23.508 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.038604 | -1.249 |
| w32 | 2 | 0.010713 | 8.54 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 20 | 0.092103 | 8.171 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.017992 | 1.268 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.023694 | 1.398 |
| w29 | 2 | 0.146254 | 15.144 |
| w30 | 1 | -0.08957 | -3.28 |
| w31 | 3 | 0.087692 | 2.973 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.107259 | 13.531 |
| w21 | 5 | 0.107518 | 1.562 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.114551 | 8.258 |
| w26 | 38 | -0.094208 | -25.026 |
| w27 | 11 | -0.11417 | -3.838 |
| w28 | 5 | 0.137555 | 8.447 |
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
| w7 | 7 | 0.110395 | 13.0 |
| w8 | 3 | 0.080973 | 3.162 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | -0.130228 | -3.243 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.081894 | 15.707 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.025132 | 2.933 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | 0.189456 | 6.828 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.036642 | 4.32 |
| w28 | 3 | 0.161553 | 7.868 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.033462 | -2.021 |
| w32 | 5 | 0.039716 | 4.947 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.032484 | -7.115 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.054975 | 10.912 |
| w14 | 16 | -0.106266 | -5.522 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.020357 | 2.548 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.056886 | -5.571 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | 0.019809 | -5.162 |
| w32 | 3 | 0.036892 | 4.651 |


## The regime (common/regime.md, A regime's measures)

26667 coin-days, 2727 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 399 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.7 % | 180 | 36.0 | 45.5 | 0 | - |
| choppy | 22.5 % | 239 | 21.0 | 25.2 | 39 | -0.057 % |
| falling | 46.8 % | 199 | 60.0 | 62.7 | 2688 | 0.062 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 380 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 207 | 65.0 | 63.1 | 0 | - |
| agitated | 33.3 % | 165 | 41.0 | 53.8 | 2627 | 0.062 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 100 | 0.023 % |

**Regime**: false changes 70 of 692 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 99 | 19.0 | 26.1 | 0 | - |
| rising agitated | 15.9 % | 106 | 30.0 | 40.0 | 0 | - |
| choppy calm | 11.1 % | 137 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 7.1 % | 91 | 20.0 | 20.9 | 37 | -0.039 % |
| falling calm | 28.2 % | 164 | 31.0 | 45.9 | 0 | - |
| falling agitated | 10.2 % | 87 | 29.0 | 31.4 | 2590 | 0.063 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 100 | 0.023 % |
