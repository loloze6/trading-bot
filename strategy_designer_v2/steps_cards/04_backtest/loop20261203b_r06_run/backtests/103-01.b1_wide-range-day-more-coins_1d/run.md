# Backtest of 103-01.b1_wide-range-day-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261203b_r06_run/plans/103-01.b1_wide-range-day-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 7 | -0.061628 | -0.317 |
| w5 | 46 | 0.056648 | 73.1 |
| w6 | 11 | 0.000773 | -5.399 |
| w7 | 22 | 0.036162 | -4.538 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.052671 | 4.019 |
| w11 | 5 | -0.142537 | -15.895 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 18 | 0.09131 | 46.403 |
| w16 | 32 | -0.145625 | 31.809 |
| w17 | 7 | 0.139484 | -8.874 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.136367 | -3.515 |
| w26 | 14 | -0.015321 | -4.834 |
| w27 | 5 | -0.169624 | -0.513 |
| w28 | 24 | -0.058064 | -8.727 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.074644 | 0.0 |
| w25 | 30 | 0.129508 | 12.362 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -8.2e-05 | 0.272 |
| w28 | 11 | 0.08116 | -7.533 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | 0.006803 | 1.823 |
| w15 | 21 | -0.062195 | -13.371 |
| w16 | 35 | 0.108779 | 68.961 |
| w17 | 5 | 0.062752 | -32.086 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.042813 | 0.521 |
| w27 | 0 | 0.005557 | 0.0 |
| w28 | 25 | -0.00525 | 8.1 |
| w29 | 10 | -0.046393 | -13.966 |
| w30 | 17 | -0.159348 | -3.475 |
| w31 | 6 | -0.020256 | 12.61 |
| w32 | 3 | -0.027473 | 9.409 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.193666 | -9.724 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.018089 | 0.0 |
| w28 | 8 | -0.117042 | -14.241 |
| w29 | 8 | -0.079382 | -3.512 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | -0.062904 | 3.036 |
| w25 | 26 | 0.14534 | 66.299 |
| w26 | 8 | -0.059411 | -0.997 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.003543 | -2.828 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | 0.023267 | -1.308 |
| w22 | 5 | 0.033539 | 3.541 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.085721 | -9.701 |
| w26 | 13 | 0.036331 | -14.628 |
| w27 | 6 | -0.116531 | -2.084 |
| w28 | 10 | -0.054643 | -12.927 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | -0.007377 | 4.752 |
| w23 | 10 | 0.016318 | 3.57 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.104438 | -14.832 |
| w26 | 4 | -0.165722 | -16.185 |
| w27 | 17 | 0.069577 | 50.21 |
| w28 | 33 | -0.036866 | 9.456 |
| w29 | 7 | 0.082537 | 11.426 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 26 | 0.031192 | -13.175 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.0064 | 4.122 |
| w28 | 16 | -0.037071 | -16.497 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | -0.256966 | -12.95 |
| w16 | 17 | -0.042324 | 30.989 |
| w17 | 8 | 0.066876 | -2.883 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.101401 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.002934 | -0.131 |
| w27 | 9 | -0.107078 | -9.962 |
| w28 | 26 | -0.06802 | -7.753 |
| w29 | 11 | 0.055996 | 4.161 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.048337 | -9.762 |
| w14 | 9 | 0.036893 | 2.212 |
| w15 | 4 | 0.025588 | 0.097 |
| w16 | 26 | -0.077283 | 26.342 |
| w17 | 8 | 0.205979 | -12.894 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.161545 | -10.302 |
| w26 | 9 | 0.071905 | 13.809 |
| w27 | 9 | -0.044088 | -1.359 |
| w28 | 7 | 0.031021 | -2.653 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | -0.052099 | 9.502 |
| w31 | 12 | 0.003967 | -24.079 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.063794 | -6.136 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.383458 | -18.464 |
| w26 | 0 | None | 0.0 |
| w27 | 36 | 0.031671 | 67.152 |
| w28 | 13 | 0.113045 | -1.227 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21427 coin-days, 2275 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 356 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.4 % | 157 | 31.0 | 42.8 | 2195 | 0.079 % |
| choppy | 26.3 % | 216 | 22.0 | 26.0 | 80 | 0.498 % |
| falling | 42.4 % | 159 | 49.0 | 57.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 322 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 165 | 64.0 | 61.3 | 0 | - |
| agitated | 34.4 % | 141 | 40.0 | 52.2 | 2238 | 0.090 % |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 37 | 0.345 % |

**Regime**: false changes 69 of 605 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 87 | 19.0 | 24.7 | 0 | - |
| rising agitated | 15.7 % | 95 | 26.0 | 35.4 | 2158 | 0.074 % |
| choppy calm | 12.1 % | 123 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.8 % | 89 | 20.0 | 21.2 | 80 | 0.498 % |
| falling calm | 25.1 % | 121 | 31.0 | 44.4 | 0 | - |
| falling agitated | 9.9 % | 74 | 24.0 | 28.5 | 0 | - |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 37 | 0.345 % |
