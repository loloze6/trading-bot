# Backtest of 138-01_choppy-fall-volume-compound-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/138-01_choppy-fall-volume-compound-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 18 | 0.045819 | 6.16 |
| w8 | 16 | 0.037518 | -3.119 |
| w9 | 30 | 0.00857 | 0.026 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | 0.013701 | -2.913 |
| w12 | 0 | None | 0.0 |
| w13 | 19 | 0.027327 | -3.754 |
| w14 | 9 | 0.155365 | 5.411 |
| w15 | 7 | 0.218991 | 6.219 |
| w16 | 8 | -0.015099 | 5.282 |
| w17 | 21 | 0.126785 | 23.229 |
| w18 | 41 | 0.087501 | 18.552 |
| w19 | 6 | 0.026593 | -0.497 |
| w21 | 10 | -0.012656 | 1.083 |
| w22 | 42 | 0.142597 | 37.308 |
| w23 | 0 | None | 0.0 |
| w24 | 28 | 0.0514 | 1.533 |
| w25 | 36 | 0.008605 | 1.948 |
| w26 | 14 | -0.002823 | 15.377 |
| w27 | 44 | -0.022606 | 9.808 |
| w28 | 6 | 0.2254 | 8.101 |
| w29 | 17 | -0.042553 | 4.485 |
| w30 | 15 | 0.044473 | 3.375 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.020866 | -1.764 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 12 | 0.112769 | 8.933 |
| w14 | 7 | 0.001209 | 0.062 |
| w15 | 5 | 0.291546 | 18.138 |
| w16 | 5 | -0.049208 | 3.712 |
| w17 | 17 | 0.018706 | -1.109 |
| w18 | 13 | 0.01405 | 8.341 |
| w19 | 46 | 0.18571 | 2.705 |
| w20 | 0 | None | 0.0 |
| w21 | 20 | 0.019752 | 0.212 |
| w22 | 42 | 0.093078 | -2.848 |
| w23 | 11 | 0.05632 | 1.086 |
| w24 | 13 | 0.011961 | 13.435 |
| w25 | 7 | -0.166084 | -11.114 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.21877 | 12.024 |
| w28 | 14 | -0.005096 | -0.579 |
| w29 | 23 | -0.062645 | -11.263 |
| w30 | 17 | 0.044476 | -2.686 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | -0.204528 | -25.659 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 21 | 0.113596 | 22.767 |
| w7 | 24 | 0.158677 | 4.29 |
| w8 | 13 | 0.172882 | 2.576 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | 0.125545 | 10.208 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | 0.025075 | 4.419 |
| w14 | 13 | 0.03877 | 6.534 |
| w15 | 41 | 0.148688 | 14.956 |
| w16 | 9 | 0.087258 | 22.335 |
| w17 | 26 | 0.164862 | 10.917 |
| w18 | 26 | 0.016839 | 10.746 |
| w19 | 31 | -0.075558 | -14.058 |
| w20 | 8 | 0.066714 | -0.946 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 27 | 0.192598 | 17.171 |
| w25 | 34 | 0.051142 | 10.767 |
| w26 | 26 | -0.080049 | -10.087 |
| w27 | 20 | -0.052736 | -1.105 |
| w28 | 9 | -0.017573 | -4.643 |
| w29 | 49 | 0.036115 | 31.727 |
| w30 | 0 | -0.014205 | 0.0 |
| w31 | 27 | 0.004053 | -1.59 |
| w32 | 18 | 0.227939 | 17.065 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.179325 | 0.941 |
| w23 | 35 | 0.138152 | 5.793 |
| w24 | 12 | 0.181013 | 34.865 |
| w25 | 14 | 0.064761 | 15.787 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.034159 | 3.89 |
| w28 | 13 | -0.008094 | -0.699 |
| w29 | 13 | -0.077179 | -3.832 |
| w30 | 12 | 0.084862 | 3.734 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.007086 | -0.591 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 17 | 0.000485 | 1.019 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.083995 | 10.677 |
| w23 | 24 | -0.069225 | -10.299 |
| w24 | 8 | 0.075922 | 7.574 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.088175 | -0.104 |
| w27 | 7 | 0.00635 | 6.744 |
| w28 | 10 | -0.065939 | -6.801 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | 0.076072 | -3.346 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 19 | -0.014192 | 28.145 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.120638 | 10.534 |
| w18 | 18 | 0.002114 | 1.591 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.030936 | 6.299 |
| w22 | 34 | 0.071776 | 11.194 |
| w23 | 16 | -0.135368 | -19.423 |
| w24 | 14 | 0.076623 | 8.932 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | -0.092549 | -14.089 |
| w27 | 9 | 0.017908 | 15.201 |
| w28 | 13 | 0.0218 | 5.81 |
| w29 | 22 | 0.005178 | 1.981 |
| w30 | 6 | 0.054419 | 3.79 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.017616 | -1.896 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.089527 | 5.08 |
| w18 | 20 | 0.026646 | 3.46 |
| w19 | 1 | -0.033018 | -1.156 |
| w20 | 38 | 0.198684 | 4.183 |
| w21 | 2 | -0.069065 | 0.255 |
| w22 | 24 | 0.210662 | 32.322 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.071398 | 1.654 |
| w26 | 31 | 0.089409 | 34.67 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.153853 | 7.222 |
| w31 | 23 | -0.072091 | -4.593 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.028961 | -1.848 |
| w24 | 11 | 0.015748 | 12.901 |
| w25 | 0 | None | 0.0 |
| w26 | 35 | -0.055101 | -7.329 |
| w27 | 10 | -0.000794 | 3.642 |
| w28 | 22 | -0.043498 | -14.991 |
| w29 | 24 | -0.001262 | 1.449 |
| w30 | 28 | -0.052687 | -2.783 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | 0.013097 | 11.739 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.232829 | 34.228 |
| w2 | 16 | 0.047558 | 1.322 |
| w3 | 28 | 0.074852 | 11.193 |
| w4 | 37 | -0.086023 | -0.914 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 16 | 0.047584 | -3.95 |
| w8 | 14 | 0.035846 | -3.122 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | 0.106488 | 5.606 |
| w11 | 8 | -0.037542 | -3.905 |
| w12 | 0 | None | 0.0 |
| w13 | 20 | 0.131938 | 0.905 |
| w14 | 10 | 0.101167 | 7.994 |
| w15 | 31 | 0.09916 | 17.025 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.115992 | 6.94 |
| w18 | 31 | -0.08472 | -0.315 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | 0.052185 | 1.32 |
| w22 | 11 | 0.263692 | 40.968 |
| w23 | 38 | -0.074269 | 14.912 |
| w24 | 13 | 0.034204 | 1.194 |
| w25 | 23 | -0.00463 | -7.667 |
| w26 | 12 | 0.03201 | -0.271 |
| w27 | 17 | -0.024631 | 7.517 |
| w28 | 11 | 0.030264 | -0.454 |
| w29 | 22 | 0.086871 | 10.518 |
| w30 | 18 | -0.014498 | 4.218 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.025167 | -3.223 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 16 | -0.089029 | -2.858 |
| w19 | 12 | 0.07149 | -1.582 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.035274 | -19.325 |
| w22 | 36 | 0.115323 | 19.482 |
| w23 | 26 | -0.10707 | -15.248 |
| w24 | 15 | -0.059981 | -5.013 |
| w25 | 5 | 0.128761 | 1.666 |
| w26 | 34 | -0.140768 | -15.341 |
| w27 | 2 | 0.157501 | -0.395 |
| w28 | 13 | 0.12459 | 24.051 |
| w29 | 29 | 0.144552 | 21.174 |
| w30 | 12 | 0.014058 | 5.244 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.047627 | -1.732 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 24 | 0.045648 | -5.091 |
| w14 | 4 | -0.008762 | 3.394 |
| w15 | 23 | 0.077465 | 22.549 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.038423 | 11.357 |
| w18 | 11 | -0.055706 | -3.827 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 35 | 0.097382 | 23.516 |
| w23 | 12 | -0.087253 | -25.025 |
| w24 | 4 | -0.014384 | 15.711 |
| w25 | 7 | 0.070663 | 0.877 |
| w26 | 4 | -0.000399 | 1.047 |
| w27 | 6 | -0.009171 | 0.508 |
| w28 | 25 | 0.099126 | 21.117 |
| w29 | 36 | 0.010895 | 10.82 |
| w30 | 7 | 0.023895 | 3.932 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.017396 | -1.714 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 29 | 0.190716 | 11.915 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.074195 | 1.383 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | 0.072269 | 5.427 |
| w13 | 30 | 0.155392 | 4.127 |
| w14 | 5 | -0.097073 | 1.104 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 26 | 0.262733 | 8.956 |
| w18 | 24 | 0.062876 | 10.562 |
| w19 | 7 | -0.02851 | -4.914 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.059629 | 25.057 |
| w23 | 7 | -0.125068 | -9.458 |
| w24 | 8 | 0.052591 | 8.248 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | -0.009643 | -2.233 |
| w27 | 26 | -0.100922 | -5.527 |
| w28 | 15 | 0.202452 | 8.063 |
| w29 | 3 | -0.01408 | 0.258 |
| w30 | 19 | -0.127719 | -17.386 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.045819 | 2.358 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 3712 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 24 | -0.310 % |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 3665 | 0.236 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 23 | 0.422 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 1747 | 0.236 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 1070 | 0.237 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 895 | 0.228 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 14 | 0.232 % |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 4 | -0.745 % |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 1722 | 0.234 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 1057 | 0.242 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 11 | 0.446 % |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 9 | 0.105 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 895 | 0.228 % |
