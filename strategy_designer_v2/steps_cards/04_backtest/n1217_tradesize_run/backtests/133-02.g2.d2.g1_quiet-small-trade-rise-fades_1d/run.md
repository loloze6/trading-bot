# Backtest of 133-02.g2.d2.g1_quiet-small-trade-rise-fades_1d

- Plan: `../../../../03_test_plan/n1217_tradesize_run/plans/133-02.g2.d2.g1_quiet-small-trade-rise-fades_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | 0.149397 | 5.797 |
| w8 | 2 | 0.051955 | -5.294 |
| w9 | 5 | -0.000931 | -3.875 |
| w10 | 10 | -0.006689 | 0.294 |
| w11 | 5 | 0.1204 | 6.653 |
| w12 | 4 | 0.056725 | 5.499 |
| w13 | 12 | 0.086971 | 19.176 |
| w14 | 9 | -0.158664 | -2.554 |
| w15 | 7 | -0.154952 | -5.651 |
| w16 | 10 | -0.051096 | -9.967 |
| w17 | 11 | 0.033723 | -16.319 |
| w18 | 7 | 0.070409 | 9.647 |
| w19 | 7 | -0.022108 | -1.836 |
| w20 | 14 | -0.202645 | 9.275 |
| w21 | 10 | 0.0673 | 3.991 |
| w22 | 16 | 0.060739 | 16.935 |
| w23 | 14 | 0.079214 | 2.222 |
| w24 | 6 | -0.134524 | -7.421 |
| w25 | 7 | -0.061328 | -8.529 |
| w26 | 10 | 0.039627 | 10.717 |
| w27 | 3 | 0.057004 | 20.321 |
| w28 | 15 | 0.19688 | -8.786 |
| w29 | 9 | -0.145773 | -15.134 |
| w30 | 7 | 0.029418 | 23.897 |
| w31 | 12 | 0.056203 | -7.064 |
| w32 | 4 | 0.060612 | -0.422 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.03275 | -12.515 |
| w17 | 2 | 0.024811 | -3.15 |
| w18 | 10 | 0.095679 | -5.508 |
| w19 | 15 | 0.063055 | 19.409 |
| w20 | 7 | 0.066885 | 5.038 |
| w21 | 11 | 0.009424 | 15.987 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | -0.019962 | -12.35 |
| w24 | 2 | 0.086654 | -13.19 |
| w25 | 9 | 0.113562 | 28.578 |
| w26 | 5 | -0.012225 | 6.489 |
| w27 | 7 | -0.050425 | 7.369 |
| w28 | 14 | 0.061856 | 13.181 |
| w29 | 7 | 0.058762 | 9.78 |
| w30 | 11 | -0.034393 | 34.555 |
| w31 | 2 | 0.057352 | 8.394 |
| w32 | 4 | 0.235432 | 5.94 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | 0.021036 | 0.0 |
| w6 | 5 | 0.031401 | -12.821 |
| w7 | 7 | -0.024287 | -13.487 |
| w8 | 5 | 0.032062 | 17.978 |
| w9 | 2 | -0.102655 | -1.427 |
| w10 | 11 | -0.128508 | -17.059 |
| w11 | 10 | 0.123727 | 26.227 |
| w12 | 6 | 0.121599 | -1.067 |
| w13 | 7 | -0.034222 | -1.112 |
| w14 | 6 | 0.140022 | -4.796 |
| w15 | 10 | -0.049523 | 2.802 |
| w16 | 17 | 0.009521 | -31.459 |
| w17 | 6 | 0.012136 | 1.392 |
| w18 | 8 | -0.057736 | -14.362 |
| w19 | 8 | -0.063644 | -20.421 |
| w20 | 12 | -0.071264 | 16.568 |
| w21 | 8 | -0.019446 | 20.728 |
| w22 | 4 | -0.115906 | -7.931 |
| w23 | 9 | 0.013344 | 17.124 |
| w24 | 6 | -0.051815 | -16.662 |
| w25 | 5 | 0.074538 | 21.216 |
| w26 | 8 | -0.004274 | 24.251 |
| w27 | 7 | -0.00331 | -15.797 |
| w28 | 13 | -0.01056 | 25.136 |
| w29 | 7 | 0.057747 | 13.385 |
| w30 | 12 | 0.088125 | -74.738 |
| w31 | 3 | -0.073591 | 3.519 |
| w32 | 7 | 0.050356 | -18.921 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.015455 | -0.055 |
| w22 | 5 | 0.01533 | -0.595 |
| w23 | 3 | 0.10827 | -1.852 |
| w24 | 7 | 0.089159 | -15.818 |
| w25 | 4 | -0.152491 | 11.023 |
| w26 | 14 | -0.1305 | 7.237 |
| w27 | 8 | 0.039268 | -12.931 |
| w28 | 5 | -0.026774 | -11.773 |
| w29 | 7 | 0.102427 | -8.205 |
| w30 | 2 | -0.026628 | 1.347 |
| w31 | 7 | 0.034316 | -0.692 |
| w32 | 8 | -0.04262 | -19.212 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.107452 | 7.488 |
| w18 | 5 | 0.021407 | 13.557 |
| w19 | 4 | -0.148989 | -4.778 |
| w20 | 8 | -0.052771 | 3.703 |
| w21 | 6 | -0.10262 | 4.728 |
| w22 | 4 | 0.014859 | 7.812 |
| w23 | 10 | -0.14297 | 8.337 |
| w24 | 12 | 0.048879 | -13.907 |
| w25 | 14 | 0.002721 | -22.37 |
| w26 | 9 | -0.158463 | 7.002 |
| w27 | 8 | 0.051951 | 18.898 |
| w28 | 19 | 0.086035 | 26.088 |
| w29 | 11 | -0.098011 | -8.877 |
| w30 | 11 | 0.106848 | 32.707 |
| w31 | 8 | 0.120409 | 14.664 |
| w32 | 10 | 0.027718 | -2.737 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 12 | -0.039672 | -78.298 |
| w15 | 16 | -0.08965 | -24.149 |
| w16 | 11 | 0.061858 | -46.484 |
| w17 | 14 | -0.041273 | -0.066 |
| w18 | 8 | 0.143852 | 28.8 |
| w19 | 7 | -0.086484 | 2.673 |
| w20 | 8 | -0.052015 | 4.874 |
| w21 | 5 | 0.050678 | 3.071 |
| w22 | 7 | -0.089017 | -3.442 |
| w23 | 10 | 0.001619 | 29.58 |
| w24 | 12 | -0.034093 | -25.505 |
| w25 | 12 | 0.050625 | 1.252 |
| w26 | 8 | 0.121261 | 29.924 |
| w27 | 5 | 0.092468 | 12.078 |
| w28 | 13 | 0.059744 | -5.313 |
| w29 | 2 | 0.072301 | -4.542 |
| w30 | 7 | 0.009972 | 19.237 |
| w31 | 9 | 0.033212 | -13.179 |
| w32 | 9 | -0.040957 | 1.637 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 14 | -0.013039 | -0.143 |
| w16 | 8 | -0.238258 | -43.609 |
| w17 | 9 | 0.020076 | 7.534 |
| w18 | 8 | 0.109398 | 10.538 |
| w19 | 12 | -0.22006 | -26.942 |
| w20 | 19 | 0.003854 | 5.149 |
| w21 | 9 | 0.009393 | 1.3 |
| w22 | 16 | 0.023125 | -5.899 |
| w23 | 14 | -0.032043 | -27.146 |
| w24 | 10 | -0.043343 | -32.38 |
| w25 | 12 | 0.030072 | -15.016 |
| w26 | 8 | 0.056893 | -6.726 |
| w27 | 14 | 0.009307 | -75.059 |
| w28 | 15 | 0.105955 | 7.141 |
| w29 | 18 | -0.047469 | -34.207 |
| w30 | 13 | 0.097067 | 11.679 |
| w31 | 6 | 0.019982 | -10.244 |
| w32 | 15 | -0.119329 | 14.517 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.054417 | 7.382 |
| w21 | 8 | 0.011867 | -3.96 |
| w22 | 4 | 0.027913 | -3.349 |
| w23 | 10 | 0.089845 | 22.455 |
| w24 | 9 | 0.046355 | -32.241 |
| w25 | 5 | 0.132173 | 2.546 |
| w26 | 7 | -0.280362 | -3.147 |
| w27 | 5 | -0.036656 | 1.487 |
| w28 | 6 | 0.009764 | -3.121 |
| w29 | 3 | -0.106472 | 5.782 |
| w30 | 8 | 0.03968 | 24.819 |
| w31 | 6 | 0.10585 | 19.508 |
| w32 | 5 | 0.249786 | 36.516 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 13 | -0.019513 | -40.664 |
| w7 | 10 | -0.180786 | -22.99 |
| w8 | 13 | -0.002544 | 37.296 |
| w9 | 4 | -0.035225 | 2.005 |
| w10 | 7 | 0.080602 | 13.143 |
| w11 | 6 | 0.051043 | 12.042 |
| w12 | 9 | -0.061547 | -13.089 |
| w13 | 15 | 0.050903 | -3.241 |
| w14 | 5 | 0.195191 | 5.199 |
| w15 | 6 | -0.011876 | 5.195 |
| w16 | 7 | 0.005584 | -8.6 |
| w17 | 11 | -0.023491 | -38.577 |
| w18 | 8 | -0.009236 | 16.747 |
| w19 | 13 | 0.008291 | 15.311 |
| w21 | 7 | 0.100961 | 3.967 |
| w22 | 13 | 0.092175 | 22.234 |
| w23 | 8 | -0.319306 | -86.856 |
| w24 | 8 | -0.030004 | -4.742 |
| w25 | 7 | 0.043727 | 12.597 |
| w26 | 11 | 0.009022 | 18.039 |
| w27 | 12 | 0.097695 | -7.044 |
| w28 | 4 | 0.046554 | 5.825 |
| w29 | 4 | -0.037996 | -9.391 |
| w30 | 12 | -0.080127 | 31.952 |
| w31 | 9 | 0.057122 | 14.533 |
| w32 | 9 | -0.03129 | 7.67 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 3 | -0.018199 | 3.633 |
| w17 | 4 | -0.011754 | 0.446 |
| w18 | 3 | 0.094019 | -9.946 |
| w19 | 13 | -0.101532 | 6.583 |
| w20 | 6 | 0.094717 | 21.003 |
| w21 | 5 | 0.084032 | 13.425 |
| w22 | 9 | 0.045953 | -4.237 |
| w23 | 6 | 0.147023 | 46.919 |
| w24 | 5 | 0.112679 | -4.686 |
| w25 | 8 | 0.050394 | 42.172 |
| w26 | 6 | 0.088521 | 10.921 |
| w27 | 1 | 0.032426 | 1.028 |
| w28 | 9 | 0.026192 | 3.039 |
| w29 | 7 | 0.171061 | 15.007 |
| w30 | 9 | -0.053227 | 35.506 |
| w31 | 5 | -0.043271 | -2.128 |
| w32 | 7 | 0.029144 | -15.378 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.036645 | -8.602 |
| w23 | 3 | -0.205122 | -4.691 |
| w24 | 5 | -0.10954 | -14.766 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.042209 | 5.405 |
| w27 | 5 | 0.020997 | 11.031 |
| w28 | 1 | 0.139762 | 2.471 |
| w29 | 5 | -0.049708 | -7.456 |
| w30 | 5 | 0.04703 | 17.24 |
| w31 | 5 | 0.137562 | 33.902 |
| w32 | 12 | 0.03805 | 14.036 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.045359 | 3.984 |
| w18 | 4 | 0.028994 | -1.199 |
| w19 | 11 | 0.062995 | 8.662 |
| w20 | 1 | 0.030435 | 1.335 |
| w21 | 10 | -0.038192 | 6.548 |
| w22 | 7 | 0.000595 | -5.111 |
| w23 | 1 | 0.094623 | 3.515 |
| w24 | 8 | 0.124092 | -18.632 |
| w25 | 9 | 0.062395 | 23.009 |
| w26 | 6 | 0.056193 | 15.921 |
| w27 | 2 | 0.112455 | -2.192 |
| w28 | 14 | -0.023167 | 5.158 |
| w29 | 11 | 0.091114 | -5.099 |
| w30 | 6 | -0.016772 | 13.46 |
| w31 | 12 | -0.115504 | -8.177 |
| w32 | 7 | 0.016129 | 5.024 |


## The regime (common/regime.md, A regime's measures)

26662 coin-days, 8215 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 411 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 26.9 % | 180 | 29.0 | 39.8 | 2440 | -0.109 % |
| choppy | 22.7 % | 238 | 22.0 | 25.4 | 1591 | 0.093 % |
| falling | 47.3 % | 200 | 61.0 | 63.1 | 3940 | 0.065 % |
| unknown | 3.2 % | 12 | 84.0 | 70.7 | 244 | -0.472 % |

**Agitation**: false changes 24 of 339 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.5 % | 188 | 54.5 | 60.3 | 3422 | 0.039 % |
| agitated | 27.2 % | 145 | 41.0 | 50.0 | 2739 | 0.062 % |
| unknown | 30.3 % | 225 | 19.0 | 35.9 | 2054 | -0.135 % |

**Regime**: false changes 56 of 610 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.5 % | 82 | 18.0 | 24.4 | 735 | -0.249 % |
| rising agitated | 11.1 % | 90 | 26.0 | 33.0 | 1113 | 0.043 % |
| choppy calm | 9.7 % | 121 | 19.0 | 21.5 | 560 | 0.322 % |
| choppy agitated | 6.1 % | 86 | 19.0 | 19.0 | 609 | 0.037 % |
| falling calm | 25.3 % | 146 | 31.0 | 46.2 | 2127 | 0.063 % |
| falling agitated | 9.9 % | 79 | 31.0 | 33.5 | 1017 | 0.097 % |
| unknown | 30.3 % | 225 | 19.0 | 35.9 | 2054 | -0.135 % |
