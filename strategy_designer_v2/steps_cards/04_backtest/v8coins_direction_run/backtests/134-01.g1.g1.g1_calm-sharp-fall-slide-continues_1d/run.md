# Backtest of 134-01.g1.g1.g1_calm-sharp-fall-slide-continues_1d

- Plan: `../../../../03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1_calm-sharp-fall-slide-continues_1d.md`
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
| w12 | 3 | 0.08952 | 5.622 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.010651 | -0.729 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.050846 | 1.11 |
| w19 | 3 | 0.026584 | 0.395 |
| w21 | 0 | -0.170972 | 0.0 |
| w22 | 0 | -0.125323 | 0.0 |
| w23 | 0 | -0.008092 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.001851 | -1.614 |
| w26 | 4 | -0.145607 | -39.903 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.012844 | 0.253 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.078135 | 18.869 |
| w32 | 2 | 0.182313 | -2.46 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.070876 | 3.674 |
| w19 | 6 | 0.150971 | -4.945 |
| w20 | 0 | -0.06387 | 0.0 |
| w21 | 1 | 0.12055 | 6.32 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.025809 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.082186 | -0.129 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.012251 | -2.411 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.108969 | 9.06 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.052972 | 7.326 |
| w9 | 6 | -0.065103 | 27.835 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.031743 | 0.44 |
| w12 | 2 | 0.225988 | -2.974 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.069668 | -0.375 |
| w15 | 0 | -0.066694 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.123943 | -3.844 |
| w19 | 2 | 0.026242 | -0.013 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.114512 | 0.967 |
| w22 | 5 | -0.181005 | -16.426 |
| w23 | 3 | -0.073958 | -6.015 |
| w24 | 3 | 0.016768 | -4.24 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.210451 | -13.999 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | 0.188097 | 16.803 |
| w21 | 1 | 0.035914 | 6.833 |
| w22 | 2 | -0.026496 | 0.313 |
| w23 | 6 | -0.035251 | 4.053 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.022036 | 1.785 |
| w30 | 0 | 0.143957 | 0.0 |
| w31 | 0 | 0.096525 | 0.0 |
| w32 | 5 | 0.006957 | -11.498 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.036999 | 5.945 |
| w21 | 4 | 0.413911 | 18.226 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.11931 | 0.204 |
| w24 | 3 | -0.055383 | -14.76 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.268028 | -1.433 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.235834 | -2.085 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.016381 | 3.805 |
| w31 | 2 | 0.042634 | 11.889 |
| w32 | 3 | 0.16998 | 8.488 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | 0.083801 | 0.0 |
| w19 | 0 | -0.020165 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.106765 | -4.47 |
| w24 | 4 | 0.018672 | -1.793 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.014597 | 1.202 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.256608 | -0.741 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | -0.09864 | 0.0 |
| w21 | 3 | 0.163807 | 2.845 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.070694 | 6.784 |
| w24 | 2 | -0.007205 | -2.439 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.001753 | -1.628 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.112216 | -1.592 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.06581 | 2.881 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.045738 | 12.776 |
| w32 | 1 | 0.373397 | 18.148 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.140203 | 1.542 |
| w20 | 5 | 0.049681 | 8.072 |
| w21 | 0 | -0.026019 | 0.0 |
| w22 | 4 | -0.034902 | -6.578 |
| w23 | 6 | -0.038404 | 10.489 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.091187 | -4.918 |
| w27 | 2 | -0.027697 | 0.24 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | 0.102159 | 0.0 |
| w31 | 2 | 0.074336 | 10.17 |
| w32 | 3 | -0.057605 | -12.767 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.049673 | 0.0 |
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
| w8 | 5 | 0.141416 | 12.942 |
| w9 | 5 | 0.13352 | 7.74 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.257053 | 8.756 |
| w13 | 0 | 0.048005 | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | -0.00083 | 0.0 |
| w19 | 6 | 0.024806 | -4.93 |
| w20 | 3 | 0.045312 | 6.739 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.232962 | -22.332 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.315517 | -2.398 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | 0.067613 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.073667 | -11.182 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.045227 | 1.654 |
| w20 | 1 | 0.032982 | 6.237 |
| w21 | 1 | 0.014158 | 8.767 |
| w22 | 2 | -0.081549 | -4.124 |
| w23 | 4 | 0.084603 | 16.884 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.249592 | 1.852 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.005846 | 0.0 |
| w30 | 4 | 0.122506 | -0.075 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.098569 | -6.498 |


## The regime (common/regime.md, A regime's measures)

24476 coin-days, 1168 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 367 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 164 | 34.5 | 44.6 | 141 | 0.139 % |
| choppy | 23.6 % | 222 | 22.0 | 26.0 | 174 | -0.303 % |
| falling | 46.5 % | 182 | 63.5 | 62.6 | 853 | 0.172 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 345 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 50.3 % | 195 | 66.0 | 63.1 | 1110 | 0.106 % |
| agitated | 32.2 % | 152 | 41.0 | 51.8 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 58 | -0.065 % |

**Regime**: false changes 59 of 642 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.3 % | 90 | 19.0 | 25.4 | 141 | 0.139 % |
| rising agitated | 15.4 % | 98 | 29.0 | 38.4 | 0 | - |
| choppy calm | 12.1 % | 141 | 19.0 | 21.0 | 174 | -0.303 % |
| choppy agitated | 6.9 % | 86 | 19.0 | 19.6 | 0 | - |
| falling calm | 28.8 % | 154 | 31.5 | 45.8 | 795 | 0.189 % |
| falling agitated | 9.9 % | 75 | 32.0 | 32.4 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 58 | -0.065 % |
