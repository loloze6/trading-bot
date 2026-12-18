# Backtest of 133-01.c2_laggard-rises-in-agitated-uptrend_1d

- Plan: `../../../../03_test_plan/n1218_mkttrend_run/plans/133-01.c2_laggard-rises-in-agitated-uptrend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 25 | 0.182978 | 92.574 |
| w17 | 2 | -0.059442 | 5.283 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.06492 | -4.683 |
| w24 | 10 | -0.116663 | 7.698 |
| w25 | 11 | 0.264576 | 69.85 |
| w26 | 4 | -0.014273 | -5.51 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.006084 | -22.836 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.033329 | -2.911 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.030928 | -2.001 |
| w25 | 25 | -0.105532 | -19.321 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.04817 | -5.962 |
| w28 | 6 | -0.07019 | -15.764 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.124271 | -5.398 |
| w15 | 16 | -0.070735 | 5.298 |
| w16 | 17 | 0.053098 | 132.365 |
| w17 | 4 | 0.017042 | -7.099 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.07187 | 0.528 |
| w27 | 7 | -0.013393 | 0.483 |
| w28 | 14 | 0.02007 | 5.693 |
| w29 | 10 | -0.078785 | -26.68 |
| w30 | 7 | -0.020432 | 14.158 |
| w31 | 9 | -0.011162 | 25.476 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.083852 | -19.245 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.042886 | 96.354 |
| w28 | 12 | 0.044964 | -3.28 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.024268 | -1.651 |
| w23 | 1 | -0.093952 | -2.586 |
| w24 | 0 | None | 0.0 |
| w25 | 23 | 0.211363 | 11.24 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.073906 | -12.252 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.066224 | -6.508 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.087932 | -5.079 |
| w22 | 2 | 0.081674 | -7.161 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.02763 | 3.377 |
| w26 | 6 | -0.098172 | -0.227 |
| w27 | 10 | -0.066354 | -7.249 |
| w28 | 7 | 0.071172 | -19.554 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.095072 | -1.336 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.07683 | -0.047 |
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
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.089094 | -21.814 |
| w14 | 4 | 0.03613 | 0.547 |
| w15 | 2 | 0.036301 | -3.475 |
| w16 | 21 | 0.129574 | 70.82 |
| w17 | 2 | -0.038476 | 6.611 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.040027 | -10.502 |
| w26 | 6 | -0.104956 | -19.091 |
| w27 | 7 | -0.1716 | -3.627 |
| w28 | 6 | -0.040462 | -18.967 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.059719 | 1.629 |
| w31 | 4 | -0.029303 | -8.741 |
| w32 | 2 | -0.104345 | -0.759 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.116172 | -0.089 |
| w23 | 1 | -0.137422 | -1.177 |
| w24 | 4 | 0.090911 | 3.318 |
| w25 | 18 | -0.014105 | 68.497 |
| w26 | 4 | -0.063595 | -5.389 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.141344 | -10.595 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | -0.001423 | 0.856 |
| w5 | 15 | 0.022645 | 51.278 |
| w6 | 5 | -0.019677 | 3.065 |
| w7 | 15 | -0.085131 | -11.262 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.124957 | 9.285 |
| w11 | 7 | -0.057995 | -2.116 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.148892 | 4.951 |
| w16 | 23 | 0.075417 | 64.248 |
| w17 | 4 | 0.049854 | -3.644 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.092163 | -0.712 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.081224 | -15.158 |
| w26 | 8 | -0.044706 | -4.754 |
| w27 | 6 | -0.0937 | -13.641 |
| w28 | 10 | -0.076468 | -20.842 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.036276 | 0.104 |
| w23 | 3 | 0.053771 | 10.548 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.081738 | -16.441 |
| w26 | 4 | -0.170791 | -16.655 |
| w27 | 21 | 0.275269 | 53.679 |
| w28 | 29 | -0.026305 | -6.712 |
| w29 | 6 | 0.122816 | 9.59 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | -0.149426 | -1.513 |
| w2 | 4 | -0.02643 | -3.497 |
| w3 | 2 | 0.081085 | 2.971 |
| w4 | 22 | 0.124936 | 9.823 |
| w5 | 20 | -0.021174 | 94.254 |
| w6 | 16 | -0.119588 | 84.138 |
| w7 | 4 | -0.116536 | -22.788 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | 0.078583 | -6.271 |
| w12 | 7 | 0.037109 | -22.602 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.254969 | -4.365 |
| w15 | 0 | None | 0.0 |
| w16 | 19 | -0.087146 | 40.498 |
| w17 | 3 | -0.005585 | -21.068 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 24 | -0.042507 | 28.223 |
| w26 | 8 | -0.034302 | -6.716 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.167424 | -3.404 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28128 coin-days, 3599 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 63 of 424 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.4 % | 191 | 36.0 | 49.1 | 3446 | 0.146 % |
| choppy | 23.1 % | 259 | 22.0 | 25.1 | 153 | 0.040 % |
| falling | 43.5 % | 205 | 50.0 | 59.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 36 of 415 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.9 % | 222 | 61.5 | 60.7 | 0 | - |
| agitated | 33.8 % | 179 | 45.0 | 53.1 | 3437 | 0.157 % |
| unknown | 18.3 % | 245 | 19.0 | 21.0 | 162 | -0.175 % |

**Regime**: false changes 72 of 750 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.2 % | 110 | 19.5 | 28.7 | 0 | - |
| rising agitated | 16.0 % | 116 | 27.0 | 38.7 | 3287 | 0.161 % |
| choppy calm | 11.5 % | 153 | 19.0 | 21.1 | 0 | - |
| choppy agitated | 7.0 % | 104 | 19.0 | 19.0 | 150 | 0.065 % |
| falling calm | 25.2 % | 159 | 30.0 | 44.6 | 0 | - |
| falling agitated | 10.8 % | 94 | 31.0 | 32.3 | 0 | - |
| unknown | 18.3 % | 245 | 19.0 | 21.0 | 162 | -0.175 % |
