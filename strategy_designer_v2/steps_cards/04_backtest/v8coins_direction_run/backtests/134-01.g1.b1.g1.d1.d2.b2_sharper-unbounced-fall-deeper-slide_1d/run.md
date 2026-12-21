# Backtest of 134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide_1d

- Plan: `../../../../03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.089477 | 8.711 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.010651 | -0.96 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.057362 | -0.82 |
| w19 | 5 | 0.023501 | -14.596 |
| w21 | 0 | -0.170972 | 0.0 |
| w22 | 0 | -0.117901 | 0.0 |
| w23 | 0 | -0.008092 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.009001 | 2.886 |
| w26 | 4 | -0.145607 | -30.712 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.012844 | 0.815 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.078135 | 7.055 |
| w32 | 2 | 0.182313 | 9.066 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.070876 | 3.781 |
| w19 | 7 | 0.082559 | -3.421 |
| w20 | 2 | -0.06387 | -3.777 |
| w21 | 1 | 0.12055 | 5.841 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.025809 | -0.681 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.096372 | -23.108 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.012251 | -5.928 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.114641 | 12.608 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.046545 | 1.204 |
| w9 | 5 | 0.004378 | 60.76 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.029736 | 5.672 |
| w12 | 1 | 0.270966 | 5.046 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.069668 | -1.024 |
| w15 | 2 | -0.066694 | -7.715 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.123943 | 3.019 |
| w19 | 2 | 0.026242 | -5.781 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.114512 | -5.676 |
| w22 | 4 | -0.189949 | -9.845 |
| w23 | 2 | -0.073958 | -1.277 |
| w24 | 3 | 0.016768 | -6.786 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.143493 | -27.566 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.135173 | 5.563 |
| w21 | 2 | 0.035914 | 0.606 |
| w22 | 2 | -0.026496 | 0.382 |
| w23 | 6 | 0.020904 | 11.808 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.022036 | 3.728 |
| w30 | 2 | 0.143957 | 5.594 |
| w31 | 1 | 0.096525 | 8.352 |
| w32 | 5 | 0.050967 | 0.552 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.036999 | 15.996 |
| w21 | 5 | 0.244062 | 9.906 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.102772 | 1.063 |
| w24 | 3 | -0.055383 | -9.855 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.268028 | -5.37 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.235834 | -16.189 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.012806 | 17.31 |
| w31 | 2 | 0.042634 | 3.468 |
| w32 | 3 | 0.120635 | 16.911 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.073174 | 6.024 |
| w19 | 3 | 0.00087 | 3.53 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.086435 | -13.438 |
| w24 | 6 | 0.02946 | -23.046 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.014597 | 1.963 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.256608 | 16.102 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.09864 | -0.669 |
| w21 | 7 | 0.136444 | 5.66 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.05265 | 7.256 |
| w24 | 3 | -0.007205 | -12.77 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.001753 | -3.371 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.112216 | 2.818 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.073411 | -4.761 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.045738 | 4.318 |
| w32 | 1 | 0.373397 | 17.046 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.140203 | 1.799 |
| w20 | 5 | -0.068118 | 11.744 |
| w21 | 3 | -0.026019 | -11.079 |
| w22 | 4 | -0.04154 | -5.382 |
| w23 | 7 | 0.079195 | 11.581 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.091187 | -12.13 |
| w27 | 2 | -0.027697 | 0.111 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.102159 | 1.494 |
| w31 | 2 | 0.074336 | 5.323 |
| w32 | 3 | -0.057605 | -3.137 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.049673 | 7.024 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.155628 | 0.0 |
| w3 | 0 | 0.015869 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 5 | 0.11764 | 11.264 |
| w9 | 5 | 0.117573 | 31.218 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.269656 | 9.699 |
| w13 | 2 | 0.048005 | 12.513 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.00083 | 1.062 |
| w19 | 6 | 0.010267 | 3.164 |
| w20 | 3 | 0.040742 | 12.641 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.183247 | -17.562 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.315517 | -3.763 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.067613 | 0.289 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.103899 | 5.82 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.045227 | 6.026 |
| w20 | 1 | 0.032982 | 13.645 |
| w21 | 2 | 0.014158 | -3.817 |
| w22 | 2 | -0.081549 | -1.775 |
| w23 | 4 | 0.084983 | 7.881 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.249592 | -6.849 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.005846 | -6.968 |
| w30 | 4 | 0.106896 | 16.878 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.131066 | 17.502 |


## The regime (common/regime.md, A regime's measures)

24476 coin-days, 2527 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 367 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 164 | 34.5 | 44.6 | 292 | 0.134 % |
| choppy | 23.6 % | 222 | 22.0 | 26.0 | 447 | -0.091 % |
| falling | 46.5 % | 182 | 63.5 | 62.6 | 1788 | 0.102 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 345 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 50.3 % | 195 | 66.0 | 63.1 | 2343 | 0.081 % |
| agitated | 32.2 % | 152 | 41.0 | 51.8 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 184 | -0.042 % |

**Regime**: false changes 59 of 642 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.3 % | 90 | 19.0 | 25.4 | 282 | 0.173 % |
| rising agitated | 15.4 % | 98 | 29.0 | 38.4 | 0 | - |
| choppy calm | 12.1 % | 141 | 19.0 | 21.0 | 428 | -0.112 % |
| choppy agitated | 6.9 % | 86 | 19.0 | 19.6 | 0 | - |
| falling calm | 28.8 % | 154 | 31.5 | 45.8 | 1633 | 0.115 % |
| falling agitated | 9.9 % | 75 | 32.0 | 32.4 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 184 | -0.042 % |
