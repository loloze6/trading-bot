# Backtest of 114-01.b1.e2_agitated-smooth-rise-continues_1d

- Plan: `../../../../03_test_plan/night20261208_r02_run/plans/114-01.b1.e2_agitated-smooth-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | -0.049832 | -3.49 |
| w2 | 1 | -0.038803 | -0.516 |
| w3 | 4 | -0.033224 | -4.078 |
| w4 | 17 | -0.024858 | 11.191 |
| w5 | 17 | 0.064489 | 115.091 |
| w6 | 27 | 0.027363 | 81.193 |
| w7 | 8 | -0.113752 | -16.07 |
| w8 | 4 | 0.080426 | -7.024 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.008263 | -6.338 |
| w11 | 11 | -0.132978 | -8.104 |
| w12 | 0 | 0.007263 | 0.0 |
| w13 | 4 | -0.030136 | 8.48 |
| w14 | 10 | -0.125808 | 1.815 |
| w15 | 0 | None | 0.0 |
| w16 | 17 | -0.23007 | -18.363 |
| w17 | 4 | 0.110597 | 20.216 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | 0.041148 | -1.779 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.140818 | 50.683 |
| w26 | 9 | -0.048012 | -4.069 |
| w27 | 11 | -0.105691 | 65.802 |
| w28 | 5 | -0.005521 | -0.341 |
| w29 | 10 | 0.084079 | 12.383 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.025598 | -2.735 |
| w32 | 5 | 0.034666 | -0.97 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 8 | -0.09661 | -15.216 |
| w16 | 7 | -0.159486 | -6.761 |
| w17 | 9 | 0.040218 | -7.689 |
| w18 | 2 | -0.184989 | -1.403 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.051612 | -0.284 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.050522 | 0.0 |
| w25 | 9 | 0.075773 | 15.93 |
| w26 | 0 | 0.034553 | 0.0 |
| w27 | 5 | -0.049032 | -6.705 |
| w28 | 5 | -0.176456 | -4.6 |
| w29 | 4 | -0.042137 | -9.033 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.006385 | -1.157 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.081982 | -1.928 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.050342 | -4.114 |
| w11 | 1 | -0.050229 | -1.366 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.061557 | 2.572 |
| w14 | 6 | -0.116023 | -0.267 |
| w15 | 5 | -0.086435 | -2.831 |
| w16 | 18 | -0.000671 | 44.363 |
| w17 | 14 | 0.026095 | -21.546 |
| w18 | 2 | 0.004006 | -4.61 |
| w19 | 2 | -0.004387 | 2.405 |
| w20 | 10 | -0.009807 | -13.866 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.250767 | -46.146 |
| w26 | 19 | 0.052749 | 21.435 |
| w27 | 4 | 0.002955 | 0.512 |
| w28 | 10 | -0.241307 | -0.387 |
| w29 | 1 | -0.109514 | -1.079 |
| w30 | 21 | -0.060976 | 11.769 |
| w31 | 14 | -0.038427 | -15.737 |
| w32 | 14 | 0.056342 | 52.485 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.037237 | -1.51 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.042459 | 0.264 |
| w26 | 8 | -0.097462 | -12.339 |
| w27 | 23 | 0.042887 | 61.041 |
| w28 | 1 | -0.020499 | -0.496 |
| w29 | 9 | 0.059655 | 32.265 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | 0.059782 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.103227 | -1.688 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.144007 | 25.569 |
| w26 | 1 | -0.091616 | -2.492 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | -0.158135 | 0.0 |
| w29 | 0 | -0.039415 | 0.0 |
| w30 | 2 | -0.202734 | -16.55 |
| w31 | 4 | -0.045081 | -11.572 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.075887 | 6.142 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.015233 | -0.29 |
| w21 | 4 | -0.054094 | -0.516 |
| w22 | 7 | 0.032047 | 1.111 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.056436 | 24.91 |
| w26 | 8 | -0.118804 | -23.766 |
| w27 | 8 | -0.026553 | 2.808 |
| w28 | 1 | -0.08815 | -2.276 |
| w29 | 3 | -0.123744 | -3.049 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | 0.026487 | 2.957 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.204653 | -7.588 |
| w26 | 10 | -0.101442 | -11.59 |
| w27 | 7 | -0.150566 | -3.744 |
| w28 | 5 | -0.011506 | 13.258 |
| w29 | 3 | -0.032992 | -3.905 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.069184 | 1.602 |
| w14 | 5 | -0.188241 | 4.473 |
| w15 | 6 | -0.075451 | -9.935 |
| w16 | 21 | -0.159246 | 51.607 |
| w17 | 9 | 0.058647 | -11.808 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.040899 | 2.896 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.049141 | 8.517 |
| w26 | 10 | -0.039292 | -10.344 |
| w27 | 8 | -0.197797 | -7.703 |
| w28 | 7 | -0.11037 | -19.294 |
| w29 | 9 | 0.056336 | 8.858 |
| w30 | 10 | -0.006209 | 19.558 |
| w31 | 10 | 0.058549 | 9.395 |
| w32 | 7 | -0.130892 | -0.536 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.06055 | -9.203 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.122049 | -5.449 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.076482 | 4.194 |
| w25 | 9 | 0.201368 | 66.396 |
| w26 | 6 | -0.078208 | -13.734 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | -0.201903 | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.071968 | 2.084 |
| w14 | 5 | -0.144665 | -1.604 |
| w15 | 2 | -0.055668 | -18.986 |
| w16 | 20 | -0.035817 | 55.885 |
| w17 | 2 | -0.084636 | -5.303 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.044676 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.075397 | 0.0 |
| w24 | 0 | -0.16394 | 0.0 |
| w25 | 0 | -0.068592 | 0.0 |
| w26 | 1 | -0.073972 | -0.637 |
| w27 | 13 | -0.145958 | -16.388 |
| w28 | 5 | -0.194363 | -4.397 |
| w29 | 6 | -0.043025 | 2.996 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.057408 | -7.156 |
| w32 | 5 | 0.027754 | 3.063 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.040948 | -10.615 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.01781 | 2.101 |
| w23 | 8 | -0.015221 | 17.701 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.023001 | 0.0 |
| w26 | 8 | -0.123871 | -18.325 |
| w27 | 16 | 0.115472 | 52.384 |
| w28 | 8 | -0.037549 | 2.03 |
| w29 | 9 | 0.02054 | 20.56 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 9 | 0.211745 | 205.533 |
| w5 | 21 | -0.031398 | 32.707 |
| w6 | 5 | -0.203332 | -25.985 |
| w7 | 11 | -0.084332 | -12.302 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 23 | -0.077416 | 16.74 |
| w11 | 2 | -0.128367 | -3.749 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.132473 | -1.195 |
| w14 | 8 | -0.074879 | -4.812 |
| w15 | 17 | 0.011573 | 75.221 |
| w16 | 28 | -0.12278 | 9.447 |
| w17 | 9 | 0.049287 | 10.08 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | -0.033265 | -6.507 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.008899 | -1.206 |
| w24 | 0 | -0.187348 | 0.0 |
| w25 | 2 | 0.016851 | -2.086 |
| w26 | 4 | -0.037782 | -2.393 |
| w27 | 13 | -0.225743 | -25.858 |
| w28 | 7 | -0.272591 | -16.94 |
| w29 | 6 | -0.004753 | 10.323 |
| w30 | 0 | 0.021672 | 0.0 |
| w31 | 0 | 0.03357 | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28858 coin-days, 5587 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 77 of 451 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.8 % | 201 | 34.0 | 47.1 | 3206 | 0.146 % |
| choppy | 24.3 % | 278 | 22.0 | 25.2 | 1109 | 0.227 % |
| falling | 42.9 % | 209 | 48.0 | 59.2 | 1272 | 0.030 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 37 of 422 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 230 | 63.5 | 61.2 | 0 | - |
| agitated | 33.3 % | 182 | 44.0 | 52.8 | 5000 | 0.155 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 587 | -0.031 % |

**Regime**: false changes 89 of 783 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.1 % | 113 | 20.0 | 28.4 | 0 | - |
| rising agitated | 16.0 % | 122 | 27.0 | 37.9 | 2965 | 0.149 % |
| choppy calm | 12.1 % | 164 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 7.5 % | 111 | 19.0 | 19.6 | 985 | 0.262 % |
| falling calm | 25.6 % | 172 | 28.0 | 42.9 | 0 | - |
| falling agitated | 9.8 % | 91 | 26.0 | 30.9 | 1050 | 0.073 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 587 | -0.031 % |
