# Backtest of 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.12358 | 0.0 |
| w2 | 0 | -0.016464 | 0.0 |
| w3 | 0 | -0.275244 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.101516 | -10.808 |
| w7 | 0 | None | 0.0 |
| w8 | 39 | 0.010083 | 28.693 |
| w9 | 34 | 0.012021 | 23.922 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 32 | -0.016321 | 6.009 |
| w13 | 8 | 0.053946 | -5.249 |
| w14 | 11 | -0.05134 | -12.777 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.019853 | 2.595 |
| w19 | 40 | -0.230263 | -10.512 |
| w20 | 10 | 0.039522 | 17.953 |
| w21 | 21 | -0.105352 | -22.526 |
| w22 | 20 | -0.061086 | -11.141 |
| w23 | 19 | -0.142939 | -22.344 |
| w24 | 14 | -0.180854 | -20.587 |
| w25 | 12 | -0.022473 | -13.078 |
| w26 | 10 | 0.13545 | -5.564 |
| w27 | 3 | -0.106882 | -23.414 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.043882 | -7.819 |
| w30 | 14 | -0.175932 | -7.803 |
| w31 | 23 | 0.030215 | 19.281 |
| w32 | 34 | 0.121894 | 1.529 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.143235 | -5.948 |
| w19 | 36 | -0.076931 | 14.712 |
| w20 | 9 | -0.050407 | 12.026 |
| w21 | 16 | -0.121934 | -19.916 |
| w22 | 21 | 0.063132 | 8.583 |
| w23 | 43 | -0.05868 | 32.355 |
| w24 | 19 | -0.007127 | -25.355 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.055467 | -5.985 |
| w27 | 26 | 0.02047 | -31.541 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.169435 | -16.799 |
| w30 | 51 | -0.174028 | 33.292 |
| w31 | 30 | -0.01796 | -3.57 |
| w32 | 30 | -0.041704 | -8.176 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 26 | -0.000467 | 13.641 |
| w9 | 22 | 0.04301 | 48.041 |
| w10 | 2 | -0.009547 | -1.574 |
| w11 | 12 | 0.040367 | -7.78 |
| w12 | 31 | -0.101121 | -5.165 |
| w13 | 6 | -0.074586 | -12.39 |
| w14 | 7 | -0.048554 | -10.153 |
| w15 | 8 | -0.125136 | -7.757 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | -0.063515 | 10.679 |
| w19 | 22 | -0.160436 | -16.311 |
| w20 | 3 | -0.107558 | 8.823 |
| w21 | 28 | -0.1095 | -21.111 |
| w22 | 24 | -0.121514 | -13.85 |
| w23 | 33 | -0.056683 | 24.108 |
| w24 | 18 | -0.061272 | -14.542 |
| w25 | 1 | 0.119439 | 1.675 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.028547 | -25.228 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.098902 | 10.353 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 22 | -0.088301 | -26.843 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.181656 | -22.545 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.04866 | -17.323 |
| w30 | 9 | -0.115184 | 4.706 |
| w31 | 27 | 0.115353 | 27.298 |
| w32 | 25 | 0.08246 | -7.24 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | 0.149887 | 27.644 |
| w21 | 32 | -0.097953 | -5.398 |
| w22 | 5 | -0.035351 | -15.944 |
| w23 | 20 | 0.056875 | 19.762 |
| w24 | 19 | 0.022785 | -11.282 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.089644 | -7.268 |
| w27 | 21 | -0.081918 | -30.467 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.08564 | -8.499 |
| w30 | 12 | 0.000705 | 15.946 |
| w31 | 3 | -0.37758 | -3.144 |
| w32 | 22 | 0.028566 | 20.755 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 31 | -0.029345 | 12.621 |
| w19 | 39 | -0.142441 | -14.942 |
| w20 | 4 | 0.20028 | 11.977 |
| w21 | 15 | -0.081547 | -87.157 |
| w22 | 17 | 0.006591 | 1.488 |
| w23 | 33 | 0.025504 | 23.243 |
| w24 | 25 | 0.020155 | -23.372 |
| w25 | 1 | 0.157336 | 3.285 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.068736 | -9.539 |
| w30 | 18 | -0.005794 | 17.994 |
| w31 | 24 | -0.032782 | 2.128 |
| w32 | 29 | 0.073015 | 1.679 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.02402 | 0.427 |
| w27 | 30 | -0.017848 | -17.606 |
| w28 | 3 | -0.103425 | 0.345 |
| w29 | 9 | -0.082117 | 0.058 |
| w30 | 22 | 0.00038 | -6.135 |
| w31 | 12 | -0.16102 | -14.454 |
| w32 | 6 | -0.130906 | -21.815 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 39 | 0.021157 | 45.297 |
| w24 | 13 | 0.142362 | -2.72 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.075332 | -6.292 |
| w27 | 17 | -0.060653 | -33.212 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.094297 | -8.708 |
| w30 | 5 | 0.27173 | 14.967 |
| w31 | 26 | -0.017799 | 8.215 |
| w32 | 30 | 0.125204 | 16.76 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.020801 | -4.327 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 29 | -0.067259 | 20.315 |
| w19 | 35 | -0.105629 | -3.818 |
| w20 | 3 | -0.0096 | 8.201 |
| w21 | 38 | -0.084134 | 9.016 |
| w22 | 15 | -0.063317 | -28.078 |
| w23 | 37 | 0.042571 | 29.106 |
| w24 | 8 | 0.006798 | -18.386 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.006283 | 3.178 |
| w27 | 11 | -0.049883 | -50.486 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.08176 | -13.59 |
| w30 | 40 | -0.032018 | 39.996 |
| w31 | 15 | -0.001883 | 17.646 |
| w32 | 26 | 0.181843 | 41.22 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 29 | -0.011373 | 8.941 |
| w19 | 29 | -0.051012 | -1.001 |
| w20 | 4 | 0.004089 | 1.523 |
| w21 | 30 | -0.018107 | 16.592 |
| w22 | 7 | -0.13635 | -27.446 |
| w23 | 18 | 0.001451 | -4.046 |
| w24 | 9 | -0.117522 | -6.746 |
| w25 | 10 | 0.19672 | 12.793 |
| w26 | 11 | -0.022146 | -9.465 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.039171 | -5.783 |
| w30 | 43 | -0.019248 | 9.035 |
| w31 | 21 | 0.045484 | -0.628 |
| w32 | 21 | -0.010607 | -4.886 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | -0.083797 | -30.913 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 26 | -0.030772 | 8.046 |
| w20 | 26 | 0.107925 | 39.85 |
| w21 | 32 | -0.084762 | -5.189 |
| w22 | 21 | -0.03889 | -7.468 |
| w23 | 42 | -0.007779 | 59.82 |
| w24 | 19 | 0.004122 | -15.591 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.025744 | 7.096 |
| w27 | 12 | 0.000562 | -7.448 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.149341 | -19.624 |
| w30 | 10 | 0.038716 | 27.34 |
| w31 | 27 | -0.15089 | -16.183 |
| w32 | 34 | -0.055421 | -14.111 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 35 | -0.005293 | 4.938 |
| w9 | 38 | -0.129379 | -8.484 |
| w10 | 8 | -0.051945 | -11.2 |
| w11 | 16 | 0.058941 | -5.408 |
| w12 | 19 | -0.017464 | -1.231 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.165822 | -6.834 |
| w15 | 5 | -0.04431 | -3.365 |
| w16 | 6 | -0.087041 | -22.405 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.0153 | -5.525 |
| w19 | 28 | 0.073955 | 2.645 |
| w20 | 10 | 0.067269 | 7.402 |
| w21 | 30 | -0.118284 | 12.916 |
| w22 | 25 | -0.083709 | -15.164 |
| w23 | 32 | 0.024542 | 18.146 |
| w24 | 22 | -0.079857 | -19.224 |
| w25 | 6 | 0.024741 | 4.747 |
| w26 | 3 | 0.140975 | -18.172 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.041834 | -9.905 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.043836 | 1.276 |


## The regime (common/regime.md, A regime's measures)

24963 coin-days, 8302 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 388 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 164 | 34.0 | 45.3 | 1037 | 0.124 % |
| choppy | 24.3 % | 239 | 22.0 | 25.4 | 1691 | -0.111 % |
| falling | 45.9 % | 190 | 61.0 | 60.4 | 5574 | -0.027 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 358 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.5 % | 195 | 65.0 | 62.1 | 7943 | -0.024 % |
| agitated | 33.2 % | 157 | 44.0 | 52.7 | 0 | - |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 359 | -0.045 % |

**Regime**: false changes 66 of 661 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.5 % | 83 | 18.0 | 25.5 | 975 | 0.136 % |
| rising agitated | 15.8 % | 103 | 30.0 | 38.3 | 0 | - |
| choppy calm | 12.2 % | 143 | 19.0 | 21.4 | 1563 | -0.115 % |
| choppy agitated | 7.3 % | 94 | 19.0 | 19.3 | 0 | - |
| falling calm | 27.8 % | 150 | 33.0 | 46.3 | 5405 | -0.027 % |
| falling agitated | 10.1 % | 82 | 31.0 | 30.8 | 0 | - |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 359 | -0.045 % |
