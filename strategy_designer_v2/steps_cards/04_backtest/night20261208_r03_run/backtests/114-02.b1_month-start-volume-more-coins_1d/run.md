# Backtest of 114-02.b1_month-start-volume-more-coins_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.b1_month-start-volume-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | -0.129768 | -1.726 |
| w9 | 4 | 0.014699 | -0.905 |
| w10 | 5 | -0.163952 | 0.005 |
| w11 | 5 | 0.009846 | -0.339 |
| w12 | 4 | 0.089705 | 0.552 |
| w13 | 4 | 0.025375 | -2.432 |
| w14 | 4 | -0.253793 | -2.421 |
| w15 | 4 | 0.124435 | 3.539 |
| w16 | 4 | -0.060211 | -0.936 |
| w17 | 1 | 0.031503 | -0.098 |
| w18 | 3 | 0.048638 | 1.86 |
| w19 | 3 | -0.027217 | -0.243 |
| w20 | 7 | -0.02213 | -0.591 |
| w21 | 1 | 0.027524 | -0.14 |
| w22 | 5 | -0.013138 | -1.361 |
| w23 | 3 | 0.067686 | -0.182 |
| w24 | 5 | 0.069179 | -1.809 |
| w25 | 5 | 0.45169 | 12.099 |
| w26 | 5 | -0.101503 | -4.358 |
| w27 | 2 | -0.067238 | 0.123 |
| w28 | 6 | 0.220649 | 2.575 |
| w29 | 2 | 0.038004 | 0.047 |
| w30 | 4 | 0.042835 | 3.627 |
| w31 | 5 | -0.052274 | -1.42 |
| w32 | 4 | -0.138275 | -7.15 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.007787 | 0.293 |
| w14 | 3 | -0.014812 | 0.294 |
| w15 | 3 | 0.133928 | 3.644 |
| w16 | 5 | -0.089492 | -1.689 |
| w17 | 4 | -0.072877 | -1.311 |
| w18 | 6 | -0.070755 | -4.201 |
| w19 | 5 | -0.003133 | 0.923 |
| w20 | 3 | -0.053437 | 0.077 |
| w21 | 4 | 0.055635 | 0.535 |
| w22 | 3 | -0.002967 | 1.281 |
| w23 | 2 | -0.127841 | -0.864 |
| w24 | 4 | -0.135154 | -3.888 |
| w25 | 3 | 0.093322 | 1.752 |
| w26 | 2 | -0.011422 | -0.085 |
| w27 | 3 | -0.011431 | 0.469 |
| w28 | 3 | 0.174054 | 1.302 |
| w29 | 0 | -0.130878 | 0.0 |
| w30 | 4 | -0.011525 | 2.25 |
| w31 | 5 | 0.105571 | 0.961 |
| w32 | 5 | -0.065906 | -2.683 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 3 | -0.068969 | -1.234 |
| w7 | 6 | -0.119553 | -1.795 |
| w8 | 4 | -0.142661 | -1.03 |
| w9 | 6 | -0.035165 | -0.084 |
| w10 | 7 | 0.155284 | 2.605 |
| w11 | 5 | -0.074604 | -0.284 |
| w12 | 3 | -0.087188 | -0.858 |
| w13 | 7 | -0.071476 | -4.034 |
| w14 | 6 | -0.102006 | 0.36 |
| w15 | 2 | 0.036728 | 0.6 |
| w16 | 7 | 0.048473 | -0.236 |
| w17 | 3 | -0.034734 | -0.436 |
| w18 | 3 | -0.070675 | 0.407 |
| w19 | 3 | -0.062589 | -1.52 |
| w20 | 3 | -0.001831 | 0.232 |
| w21 | 4 | -0.003338 | 0.021 |
| w22 | 3 | -0.02671 | -0.041 |
| w23 | 4 | -0.016833 | 1.048 |
| w24 | 1 | -0.102489 | -0.795 |
| w25 | 0 | -0.009528 | 0.0 |
| w26 | 1 | -0.020615 | -0.269 |
| w27 | 1 | -0.037457 | -0.127 |
| w28 | 4 | 0.07132 | -1.107 |
| w29 | 4 | 0.058467 | 0.213 |
| w30 | 2 | 0.095085 | 0.524 |
| w31 | 5 | 0.020761 | 0.363 |
| w32 | 3 | -0.143222 | 0.581 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.025137 | -0.063 |
| w18 | 3 | -0.050279 | 0.335 |
| w19 | 3 | 0.077324 | 0.229 |
| w20 | 3 | 0.050717 | 1.315 |
| w21 | 3 | 0.00364 | -0.246 |
| w22 | 4 | -0.017317 | -0.961 |
| w23 | 4 | -0.089627 | -2.706 |
| w24 | 3 | 0.019604 | 2.739 |
| w25 | 3 | 0.066187 | -0.07 |
| w26 | 7 | 0.029067 | -0.625 |
| w27 | 4 | 0.053467 | 4.613 |
| w28 | 5 | 0.064428 | 0.761 |
| w29 | 3 | -0.03262 | -0.402 |
| w30 | 6 | -0.039287 | 1.604 |
| w31 | 4 | 0.010906 | -1.009 |
| w32 | 2 | 0.02899 | -0.32 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.029271 | 3.393 |
| w18 | 3 | -0.013981 | 1.382 |
| w19 | 3 | -0.059295 | 0.388 |
| w20 | 4 | -0.072396 | -1.483 |
| w21 | 4 | -0.061765 | -1.274 |
| w22 | 3 | 0.045152 | 1.28 |
| w23 | 6 | -0.052405 | 3.774 |
| w24 | 5 | -0.037008 | -1.664 |
| w25 | 3 | -0.033972 | -1.835 |
| w26 | 5 | -0.100613 | -2.429 |
| w27 | 2 | 0.025845 | 0.588 |
| w28 | 5 | 0.064587 | 2.341 |
| w29 | 2 | -0.18548 | -1.378 |
| w30 | 3 | -0.030224 | 0.09 |
| w31 | 5 | -0.054741 | -0.615 |
| w32 | 5 | -0.195658 | -2.037 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.094137 | 1.495 |
| w16 | 4 | 0.13774 | 12.007 |
| w17 | 3 | -0.026819 | 0.266 |
| w18 | 4 | -0.020455 | 0.418 |
| w19 | 3 | 0.060513 | 0.631 |
| w20 | 2 | -0.032359 | 0.065 |
| w21 | 3 | -0.106375 | -1.799 |
| w22 | 4 | -0.100082 | 2.174 |
| w23 | 3 | -0.045351 | -0.567 |
| w24 | 4 | -0.051038 | -0.768 |
| w25 | 4 | 0.05187 | 4.796 |
| w26 | 6 | -0.083654 | -2.297 |
| w27 | 5 | 0.004566 | -0.785 |
| w28 | 3 | 0.134622 | -1.12 |
| w29 | 4 | 0.007814 | -0.353 |
| w30 | 5 | -0.081114 | 0.757 |
| w31 | 7 | 0.260777 | 3.314 |
| w32 | 1 | 0.118879 | -0.061 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.023806 | -1.005 |
| w22 | 4 | 0.085009 | 2.328 |
| w23 | 7 | -0.124451 | -2.432 |
| w24 | 5 | -0.099183 | -2.066 |
| w25 | 3 | -0.005102 | 0.619 |
| w26 | 5 | -0.032516 | -1.806 |
| w27 | 4 | 0.068894 | -0.108 |
| w28 | 5 | 0.018117 | 0.74 |
| w29 | 2 | -0.092025 | -0.139 |
| w30 | 4 | -0.126278 | 0.5 |
| w31 | 4 | 0.082096 | 0.808 |
| w32 | 4 | -0.091272 | -1.017 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 3 | -0.210366 | -0.567 |
| w3 | 5 | 0.038968 | 0.291 |
| w4 | 7 | 0.10619 | 3.889 |
| w5 | 2 | 0.108347 | 0.872 |
| w6 | 2 | 0.132747 | 1.01 |
| w7 | 2 | -0.126791 | -0.551 |
| w8 | 4 | -0.114522 | -0.775 |
| w9 | 3 | 0.002726 | -0.546 |
| w10 | 7 | -0.225144 | -1.398 |
| w11 | 2 | -0.007522 | -0.347 |
| w12 | 3 | 0.015468 | -0.056 |
| w13 | 3 | 0.004941 | -0.912 |
| w14 | 3 | -0.067568 | -0.066 |
| w15 | 5 | -0.045393 | -3.368 |
| w16 | 7 | -0.115911 | -5.658 |
| w17 | 2 | -0.033182 | -0.341 |
| w18 | 4 | -0.001842 | -0.016 |
| w19 | 2 | -0.009515 | 0.006 |
| w20 | 4 | -0.003406 | -0.179 |
| w21 | 5 | 0.050923 | 0.807 |
| w22 | 3 | 0.052778 | 0.003 |
| w23 | 0 | -0.136082 | 0.0 |
| w24 | 6 | -0.215153 | -3.837 |
| w25 | 4 | -0.009404 | 1.616 |
| w26 | 1 | 0.051771 | 0.216 |
| w27 | 4 | -0.004247 | -1.333 |
| w28 | 2 | 0.003628 | -1.425 |
| w29 | 2 | -0.133291 | -0.722 |
| w30 | 6 | 0.078583 | 4.136 |
| w31 | 5 | 0.077915 | -0.905 |
| w32 | 4 | 0.151214 | 3.223 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 4 | -0.017451 | 0.337 |
| w12 | 5 | -0.011422 | 0.209 |
| w13 | 2 | 0.025411 | -0.253 |
| w14 | 3 | -0.074212 | 0.802 |
| w15 | 4 | 0.110079 | 4.145 |
| w16 | 2 | 0.042523 | 0.158 |
| w17 | 3 | 0.005288 | -0.494 |
| w18 | 0 | -0.177507 | 0.0 |
| w19 | 0 | 0.046457 | 0.0 |
| w20 | 6 | 0.075149 | 0.024 |
| w21 | 4 | 0.039979 | 0.205 |
| w22 | 0 | 0.059959 | 0.0 |
| w23 | 1 | -0.061024 | -0.237 |
| w24 | 3 | 0.01123 | 2.603 |
| w25 | 3 | 0.044975 | 1.667 |
| w26 | 5 | -0.052613 | -1.2 |
| w27 | 3 | -0.035621 | -1.623 |
| w28 | 4 | 0.016321 | -0.355 |
| w29 | 4 | 0.088793 | 1.136 |
| w30 | 5 | 0.067111 | 3.314 |
| w31 | 2 | 0.089141 | 0.274 |
| w32 | 7 | -0.099903 | -1.125 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.051725 | 3.454 |
| w16 | 3 | 0.031369 | 0.104 |
| w17 | 5 | -0.017792 | -0.963 |
| w18 | 6 | 0.012489 | 1.681 |
| w19 | 4 | -0.022877 | -1.175 |
| w20 | 4 | -0.012498 | 1.596 |
| w21 | 6 | -0.001289 | 0.302 |
| w22 | 3 | 0.013514 | 0.851 |
| w23 | 5 | -0.134672 | -2.939 |
| w24 | 2 | -0.024303 | -0.898 |
| w25 | 3 | 0.071484 | 0.965 |
| w26 | 2 | 0.046235 | 0.435 |
| w27 | 2 | 0.000168 | -0.949 |
| w28 | 3 | 0.051402 | 0.636 |
| w29 | 2 | -0.014171 | 0.696 |
| w30 | 5 | -0.010279 | 1.833 |
| w31 | 5 | -0.064273 | -1.456 |
| w32 | 5 | -0.204746 | -3.684 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | 0.044811 | 0.958 |
| w19 | 5 | 0.09173 | 1.323 |
| w20 | 3 | -0.003695 | 0.283 |
| w21 | 2 | 0.056729 | 0.253 |
| w22 | 4 | 0.032472 | -0.049 |
| w23 | 4 | -0.012543 | -0.762 |
| w24 | 4 | -0.138013 | -2.043 |
| w25 | 5 | 0.071196 | 1.657 |
| w26 | 4 | -0.129095 | -1.855 |
| w27 | 1 | -0.100688 | -0.778 |
| w28 | 4 | 0.140282 | 1.029 |
| w29 | 3 | -0.062522 | -1.119 |
| w30 | 6 | 0.035969 | 2.959 |
| w31 | 1 | -0.057664 | -0.436 |
| w32 | 4 | -0.174261 | -1.963 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.133582 | 2.05 |
| w23 | 3 | -0.101178 | -0.761 |
| w24 | 5 | -0.177379 | -2.489 |
| w25 | 2 | -0.016726 | -0.416 |
| w26 | 3 | 0.09348 | 3.187 |
| w27 | 3 | -0.149626 | -1.735 |
| w28 | 6 | -0.066414 | 0.719 |
| w29 | 5 | -0.0568 | -1.121 |
| w30 | 5 | -0.13576 | 1.012 |
| w31 | 4 | 0.074256 | 0.235 |
| w32 | 3 | 0.192257 | 1.99 |


## The regime (common/regime.md, A regime's measures)

28126 coin-days, 1123 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 412 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 188 | 36.0 | 49.7 | 391 | 0.040 % |
| choppy | 21.3 % | 243 | 21.0 | 24.7 | 201 | 0.085 % |
| falling | 45.2 % | 209 | 61.0 | 60.9 | 523 | -0.019 % |
| unknown | 0.2 % | 3 | 21.0 | 21.3 | 8 | 0.310 % |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 200 | 58.5 | 61.2 | 479 | -0.065 % |
| agitated | 29.8 % | 162 | 45.5 | 51.7 | 358 | 0.060 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 286 | 0.123 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 114 | -0.139 % |
| rising agitated | 13.9 % | 99 | 31.0 | 39.5 | 168 | 0.057 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 91 | 0.058 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 55 | 0.130 % |
| falling calm | 23.6 % | 156 | 30.0 | 42.5 | 274 | -0.075 % |
| falling agitated | 10.5 % | 85 | 32.0 | 34.7 | 135 | 0.035 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 286 | 0.123 % |
