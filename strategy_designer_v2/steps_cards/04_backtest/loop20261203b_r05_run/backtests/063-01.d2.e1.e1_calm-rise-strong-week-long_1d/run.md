# Backtest of 063-01.d2.e1.e1_calm-rise-strong-week-long_1d

- Plan: `../../../../03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1_calm-rise-strong-week-long_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 26 | 0.027437 | 97.255 |
| w4 | 5 | -0.073042 | -45.577 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.090618 | -1.238 |
| w11 | 5 | 0.14417 | 63.524 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.066992 | 0.0 |
| w14 | 18 | 0.09708 | 20.718 |
| w15 | 36 | 0.040501 | 110.541 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.136257 | -23.662 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.009731 | 1.802 |
| w23 | 24 | 0.012718 | -12.473 |
| w24 | 10 | 0.04857 | 18.356 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.14557 | -1.477 |
| w28 | 15 | -0.075096 | -8.939 |
| w29 | 17 | 0.005631 | 12.538 |
| w30 | 11 | 0.140623 | 3.399 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.143296 | 27.807 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.040781 | -4.832 |
| w14 | 22 | -0.010117 | 48.825 |
| w15 | 5 | -0.156216 | -7.305 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.204166 | -21.873 |
| w23 | 4 | -0.077473 | -4.842 |
| w24 | 18 | -0.178141 | -10.176 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.168182 | 15.593 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.122892 | -9.055 |
| w25 | 8 | 0.028168 | 36.165 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.030168 | -1.294 |
| w30 | 8 | 0.021461 | -14.385 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.196789 | 0.332 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.073395 | -5.95 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.048008 | -2.688 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.039547 | 14.322 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.021315 | -0.125 |
| w30 | 14 | 0.155613 | -7.55 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.076988 | -10.216 |
| w15 | 12 | 0.170726 | 175.479 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.041792 | -0.021 |
| w18 | 11 | -0.153751 | -9.504 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.163134 | 0.0 |
| w22 | 0 | -0.099179 | 0.0 |
| w23 | 0 | 0.035101 | 0.0 |
| w24 | 7 | -0.189442 | -6.666 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.088559 | -9.809 |
| w30 | 13 | 0.082052 | -20.451 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | -0.094706 | -5.782 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.13356 | -6.88 |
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

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 16 | 0.091002 | 45.759 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.187435 | -1.896 |
| w19 | 0 | None | 0.0 |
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
| w30 | 6 | 0.153743 | 163.925 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.131346 | 36.825 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.021335 | -3.161 |
| w23 | 11 | -0.111878 | -0.058 |
| w24 | 40 | -0.150175 | 37.699 |
| w25 | 7 | -0.0232 | -4.88 |
| w26 | 10 | -0.034609 | -19.261 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.057191 | 48.497 |
| w30 | 19 | -0.034991 | -21.479 |
| w31 | 10 | -0.016462 | 3.411 |
| w32 | 35 | 0.101663 | 4.289 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.112254 | 28.579 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.170678 | -8.475 |
| w30 | 8 | -0.003017 | -5.295 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | -0.097736 | -2.189 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.006835 | -0.918 |
| w11 | 23 | 0.141108 | 42.477 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.10017 | -18.276 |
| w14 | 14 | 0.192175 | 66.925 |
| w15 | 6 | -0.11103 | -18.412 |
| w16 | 2 | 0.316713 | 15.847 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | -0.108746 | -6.107 |
| w19 | 4 | -0.064034 | -6.413 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.058788 | -5.489 |
| w23 | 18 | -0.067515 | -18.077 |
| w24 | 8 | 0.008275 | 6.77 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.095973 | -7.069 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23498 coin-days, 2744 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 362 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.7 % | 166 | 36.0 | 50.6 | 2630 | 0.220 % |
| choppy | 23.9 % | 225 | 21.0 | 24.9 | 114 | 0.098 % |
| falling | 40.4 % | 164 | 56.0 | 57.9 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 334 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 174 | 65.0 | 63.1 | 2589 | 0.197 % |
| agitated | 35.2 % | 154 | 45.0 | 53.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 155 | 0.516 % |

**Regime**: false changes 72 of 627 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.8 % | 93 | 20.0 | 32.3 | 2496 | 0.205 % |
| rising agitated | 17.0 % | 102 | 27.0 | 39.1 | 0 | - |
| choppy calm | 11.3 % | 124 | 19.0 | 21.5 | 93 | -0.032 % |
| choppy agitated | 8.3 % | 98 | 20.0 | 20.0 | 0 | - |
| falling calm | 22.6 % | 123 | 33.0 | 43.2 | 0 | - |
| falling agitated | 9.9 % | 81 | 26.0 | 28.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 155 | 0.516 % |
