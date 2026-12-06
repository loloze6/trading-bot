# Backtest of 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d

- Plan: `../../../../03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM as BTCUSD, TRXUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, INJUSD, LTCUSD, ADAUSD, GRTUSD, AAVEUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 15 | 0.050899 | 8.683 |
| w11 | 0 | None | 0.0 |
| w12 | 25 | 0.022323 | -2.77 |
| w13 | 29 | -0.043579 | -11.083 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 49 | 0.131898 | 21.771 |
| w19 | 13 | -0.068373 | -7.216 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | 0.002727 | 17.055 |
| w23 | 8 | -0.136211 | -13.445 |
| w24 | 27 | 0.097977 | 35.508 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | -0.174937 | -24.299 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.364402 | 21.559 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 31 | -0.042319 | 5.529 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.161146 | 30.615 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | 0.137673 | 7.71 |
| w31 | 39 | -0.12723 | -13.849 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | 0.055362 | -5.252 |
| w16 | 7 | 0.019586 | 13.738 |
| w17 | 0 | None | 0.0 |
| w18 | 37 | -0.009441 | 1.999 |
| w19 | 53 | 0.013518 | -5.97 |
| w20 | 7 | -0.001126 | -7.684 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 45 | 0.152604 | 16.361 |
| w25 | 9 | -0.02603 | -3.347 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 46 | 0.030718 | 5.516 |
| w30 | 4 | -0.003495 | 5.691 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 32 | 0.051656 | -14.621 |
| w24 | 37 | 0.106572 | 19.599 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.109372 | 30.422 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | 0.069495 | 10.63 |
| w30 | 17 | -0.11777 | -6.838 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.100213 | 29.189 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | 0.033758 | 13.619 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.105829 | 19.014 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | -0.066813 | -6.604 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 42.669 |
| w22 | 39 | -0.00414 | -1.271 |
| w23 | 33 | -0.205749 | -27.808 |
| w24 | 25 | 0.009248 | -6.545 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.046969 | 13.903 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | 0.000892 | -0.237 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.000937 | -6.238 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 23 | 0.144852 | 12.736 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.02238 | 2.323 |
| w30 | 12 | -0.072855 | -14.79 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | 0.144931 | 20.475 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.00344 | 0.0 |
| w4 | 6 | -0.126855 | -12.585 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 10 | 0.070799 | 3.323 |
| w8 | 22 | -0.061601 | -13.149 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.023794 | -0.936 |
| w14 | 19 | 0.119305 | 20.889 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 56 | 0.012241 | 2.671 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | -0.036336 | -13.481 |
| w22 | 19 | 0.137978 | 25.906 |
| w23 | 38 | 0.169087 | 47.434 |
| w24 | 23 | -0.062329 | -6.093 |
| w25 | 34 | 0.100247 | 16.732 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | 0.064414 | 24.983 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.193885 | 36.889 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.074355 | -9.338 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.094832 | -15.847 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 59 | -0.013775 | 18.803 |
| w23 | 29 | -0.193094 | -33.698 |
| w24 | 17 | 0.051127 | 22.953 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.22182 | 27.918 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | 0.078802 | 11.125 |
| w30 | 10 | 0.013565 | -0.63 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | 0.200365 | 27.523 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.116556 | 20.971 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | -0.005672 | -16.049 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 31 | 0.066855 | 23.588 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.059091 | -8.491 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.063952 | 14.845 |
| w30 | 14 | 0.000859 | -1.049 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.28831 | 2.991 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 67 | 0.076644 | -5.539 |
| w20 | 0 | None | 0.0 |
| w21 | 50 | -0.020427 | -13.646 |
| w22 | 58 | 0.005816 | -3.692 |
| w23 | 19 | 0.053881 | -1.436 |
| w24 | 18 | 0.003107 | 8.1 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 40 | -0.021238 | -6.885 |
| w30 | 31 | 0.084062 | -2.911 |
| w31 | 0 | None | 0.0 |
| w32 | 29 | -0.11226 | -21.812 |


## The regime (common/regime.md, A regime's measures)

21548 coin-days, 2279 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 48 of 320 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 142 | 36.0 | 49.1 | 16 | -0.150 % |
| choppy | 22.2 % | 194 | 22.0 | 24.7 | 2252 | 0.184 % |
| falling | 45.4 % | 161 | 61.0 | 60.8 | 11 | 0.486 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 315 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 166 | 64.0 | 62.4 | 2271 | 0.184 % |
| agitated | 33.5 % | 137 | 40.0 | 52.6 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 8 | -0.061 % |

**Regime**: false changes 63 of 572 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 77 | 22.0 | 30.5 | 16 | -0.150 % |
| rising agitated | 16.1 % | 88 | 26.5 | 39.3 | 0 | - |
| choppy calm | 10.8 % | 109 | 19.0 | 21.4 | 2244 | 0.184 % |
| choppy agitated | 7.2 % | 76 | 19.5 | 20.6 | 0 | - |
| falling calm | 26.3 % | 133 | 28.0 | 42.6 | 11 | 0.486 % |
| falling agitated | 10.2 % | 77 | 23.0 | 28.5 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 8 | -0.061 % |
