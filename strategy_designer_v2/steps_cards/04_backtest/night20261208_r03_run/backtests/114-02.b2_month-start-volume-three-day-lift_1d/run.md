# Backtest of 114-02.b2_month-start-volume-three-day-lift_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.b2_month-start-volume-three-day-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 7 | 0.146462 | 2.103 |
| w9 | 6 | 0.074545 | 3.843 |
| w10 | 7 | 0.521288 | 21.013 |
| w11 | 8 | -0.031217 | -0.878 |
| w12 | 8 | 0.105221 | 2.081 |
| w13 | 8 | 0.07349 | 2.728 |
| w14 | 6 | -0.280244 | -13.345 |
| w15 | 5 | -0.080504 | -15.629 |
| w16 | 8 | 0.065022 | 5.416 |
| w17 | 8 | 0.017281 | 1.446 |
| w18 | 7 | 0.060397 | 2.743 |
| w19 | 4 | -0.071368 | -8.039 |
| w20 | 6 | 0.034302 | 5.745 |
| w21 | 7 | -0.014426 | 6.983 |
| w22 | 7 | -0.07679 | -5.103 |
| w23 | 7 | 0.013867 | -1.567 |
| w24 | 5 | -0.008924 | -3.466 |
| w25 | 5 | 0.501141 | 45.309 |
| w26 | 5 | -0.124474 | -31.566 |
| w27 | 8 | 0.021497 | -0.455 |
| w28 | 5 | 0.109825 | 2.708 |
| w29 | 8 | 0.070399 | -0.222 |
| w30 | 7 | 0.092731 | 2.737 |
| w31 | 6 | 0.093987 | 5.144 |
| w32 | 7 | -0.09744 | -21.938 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.044681 | 0.32 |
| w14 | 7 | -0.078433 | 6.245 |
| w15 | 5 | -0.004366 | -3.949 |
| w16 | 7 | -0.118432 | 2.087 |
| w17 | 7 | 0.035969 | 0.482 |
| w18 | 7 | -0.04975 | -2.779 |
| w19 | 8 | 0.005293 | 9.455 |
| w20 | 6 | -0.037549 | 7.44 |
| w21 | 6 | -0.07536 | 2.757 |
| w22 | 6 | -0.065325 | -1.09 |
| w23 | 7 | 0.001239 | -2.24 |
| w24 | 8 | -0.103003 | -9.843 |
| w25 | 6 | 0.032459 | 2.104 |
| w26 | 7 | -0.102559 | -17.807 |
| w27 | 7 | 0.046169 | 3.686 |
| w28 | 6 | 0.035315 | 4.363 |
| w29 | 7 | 0.037913 | -0.565 |
| w30 | 8 | 0.166407 | -2.081 |
| w31 | 8 | 0.161612 | 13.819 |
| w32 | 6 | -0.06086 | -1.216 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 6 | -0.13124 | -6.306 |
| w7 | 8 | 0.052853 | 0.166 |
| w8 | 7 | 0.090088 | -1.693 |
| w9 | 5 | -0.004016 | 6.664 |
| w10 | 4 | 0.368772 | 7.3 |
| w11 | 8 | -0.04744 | 1.878 |
| w12 | 8 | 0.083752 | 1.38 |
| w13 | 8 | 0.074584 | 4.05 |
| w14 | 5 | -0.151062 | -4.611 |
| w15 | 6 | -0.129959 | -9.367 |
| w16 | 7 | 0.071541 | -1.099 |
| w17 | 6 | 0.041239 | 1.627 |
| w18 | 8 | -0.002763 | -2.119 |
| w19 | 5 | -0.079646 | -11.435 |
| w20 | 6 | -0.065059 | 2.237 |
| w21 | 7 | -0.055403 | 2.681 |
| w22 | 5 | -0.075595 | -5.172 |
| w23 | 8 | 0.002752 | 1.272 |
| w24 | 8 | -0.103256 | -1.747 |
| w25 | 8 | 0.015903 | -1.028 |
| w26 | 8 | 0.04462 | -6.255 |
| w27 | 7 | -0.018246 | 26.067 |
| w28 | 6 | -0.018181 | -3.005 |
| w29 | 7 | 0.129183 | -0.683 |
| w30 | 7 | 0.087561 | 4.108 |
| w31 | 6 | -0.070533 | -2.089 |
| w32 | 8 | -0.097853 | 11.104 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.075597 | 2.072 |
| w18 | 5 | -0.082757 | -4.884 |
| w19 | 7 | 0.004302 | -3.581 |
| w20 | 7 | 0.057517 | 17.659 |
| w21 | 5 | -0.077797 | -0.45 |
| w22 | 5 | -0.121964 | -6.396 |
| w23 | 7 | -0.017481 | 6.698 |
| w24 | 5 | -0.021152 | 7.675 |
| w25 | 5 | 0.087664 | 9.129 |
| w26 | 6 | 0.033113 | -9.283 |
| w27 | 6 | 0.042992 | 31.859 |
| w28 | 6 | -0.028089 | -3.263 |
| w29 | 8 | 0.079259 | -0.075 |
| w30 | 6 | 0.027853 | 4.394 |
| w31 | 7 | 0.065154 | 1.943 |
| w32 | 7 | -0.03931 | -1.541 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.031219 | 14.049 |
| w18 | 5 | -0.024605 | 7.196 |
| w19 | 5 | -0.091667 | -5.402 |
| w20 | 6 | -0.054913 | -3.154 |
| w21 | 8 | 0.018197 | 6.156 |
| w22 | 6 | -0.072739 | -1.581 |
| w23 | 7 | 0.04529 | 10.486 |
| w24 | 8 | -0.005385 | -4.252 |
| w25 | 4 | -0.007746 | -2.747 |
| w26 | 7 | -0.054221 | -19.219 |
| w27 | 7 | 0.056189 | 9.713 |
| w28 | 6 | -0.064209 | -2.078 |
| w29 | 7 | 0.041739 | -1.374 |
| w30 | 7 | 0.011717 | -8.175 |
| w31 | 7 | 0.071481 | 2.126 |
| w32 | 5 | -0.142826 | -5.063 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.021364 | -2.127 |
| w16 | 4 | 0.140805 | 45.428 |
| w17 | 7 | 0.042218 | 3.974 |
| w18 | 7 | -0.002621 | -0.884 |
| w19 | 6 | -0.032149 | -1.173 |
| w20 | 6 | -0.013554 | 2.012 |
| w21 | 6 | -0.142261 | -2.629 |
| w22 | 5 | -0.126399 | 10.303 |
| w23 | 5 | -0.078655 | -3.105 |
| w24 | 6 | -0.064521 | 0.173 |
| w25 | 3 | -0.048475 | 22.373 |
| w26 | 6 | -0.114529 | -12.113 |
| w27 | 6 | -0.027389 | 3.572 |
| w28 | 4 | 0.148501 | -3.097 |
| w29 | 7 | 0.017785 | -3.385 |
| w30 | 7 | 0.204945 | 2.333 |
| w31 | 6 | 0.252237 | 22.702 |
| w32 | 6 | -0.000836 | 0.185 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | -0.050554 | 4.24 |
| w22 | 5 | 0.033487 | 7.497 |
| w23 | 8 | -0.023966 | -2.665 |
| w24 | 7 | -0.121091 | 6.128 |
| w25 | 5 | 0.001254 | -2.247 |
| w26 | 4 | -0.087341 | -18.547 |
| w27 | 6 | 0.119737 | 8.995 |
| w28 | 6 | -0.042764 | -3.028 |
| w29 | 6 | 0.013829 | 2.402 |
| w30 | 8 | 0.13547 | 1.638 |
| w31 | 7 | 0.054941 | 4.896 |
| w32 | 7 | -0.036053 | -5.418 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 3 | -0.228909 | -0.185 |
| w3 | 6 | -0.058541 | -4.445 |
| w4 | 7 | 0.06172 | 31.663 |
| w5 | 7 | 0.062131 | 12.412 |
| w6 | 6 | -0.126598 | -2.33 |
| w7 | 6 | -0.044922 | -3.924 |
| w8 | 7 | 0.086422 | 5.579 |
| w9 | 3 | -0.009179 | -6.296 |
| w10 | 7 | 0.330159 | 4.214 |
| w11 | 8 | 0.004472 | -3.038 |
| w12 | 6 | 0.082994 | -1.07 |
| w13 | 8 | 0.069695 | 4.149 |
| w14 | 6 | -0.167707 | -0.62 |
| w15 | 5 | -0.118652 | -22.18 |
| w16 | 7 | 0.105052 | 12.54 |
| w17 | 8 | 0.031808 | 10.095 |
| w18 | 7 | 0.037685 | -3.741 |
| w19 | 6 | -0.039548 | -3.37 |
| w20 | 7 | 0.034644 | 3.895 |
| w21 | 6 | -0.062656 | 1.788 |
| w22 | 6 | -0.037531 | -0.49 |
| w23 | 7 | 0.039373 | -0.673 |
| w24 | 7 | -0.144965 | -6.662 |
| w25 | 7 | -0.157481 | -1.101 |
| w26 | 5 | -0.108018 | -13.451 |
| w27 | 6 | -0.024918 | -1.757 |
| w28 | 6 | 0.062497 | -7.342 |
| w29 | 8 | 0.009358 | 7.012 |
| w30 | 7 | 0.217431 | 9.705 |
| w31 | 7 | 0.129316 | -1.487 |
| w32 | 6 | 0.090051 | 6.789 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 5 | 0.007666 | -3.744 |
| w12 | 7 | 0.039106 | 0.477 |
| w13 | 8 | 0.046038 | 5.155 |
| w14 | 5 | -0.145655 | 7.427 |
| w15 | 5 | -0.073097 | -8.317 |
| w16 | 5 | -0.028765 | 11.062 |
| w17 | 6 | 0.00263 | 1.517 |
| w18 | 7 | 0.160368 | -3.477 |
| w19 | 5 | -0.069009 | -6.076 |
| w20 | 6 | 0.070362 | 10.927 |
| w21 | 6 | -0.049706 | 4.878 |
| w22 | 6 | -0.06737 | -1.055 |
| w23 | 7 | 0.017518 | -1.042 |
| w24 | 7 | 0.037183 | 9.839 |
| w25 | 5 | -0.033389 | 0.636 |
| w26 | 7 | -0.103553 | -9.597 |
| w27 | 7 | -0.032201 | -8.146 |
| w28 | 3 | 0.684516 | 18.554 |
| w29 | 7 | 0.064402 | 4.177 |
| w30 | 6 | 0.299176 | 8.808 |
| w31 | 7 | 0.179194 | 5.16 |
| w32 | 8 | 0.016692 | -7.752 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | 0.019054 | 0.715 |
| w16 | 6 | 0.024162 | 17.939 |
| w17 | 6 | 0.031541 | 2.898 |
| w18 | 7 | 0.109665 | 5.614 |
| w19 | 7 | -0.054414 | -10.718 |
| w20 | 6 | -0.040453 | 24.825 |
| w21 | 4 | -0.023652 | 8.614 |
| w22 | 6 | -0.02864 | -1.602 |
| w23 | 6 | 0.098988 | 5.604 |
| w24 | 7 | -0.084406 | -4.631 |
| w25 | 7 | -0.03577 | -0.545 |
| w26 | 7 | 0.018257 | -0.526 |
| w27 | 7 | 0.010768 | 40.573 |
| w28 | 7 | 0.011678 | 0.973 |
| w29 | 7 | 0.019671 | 8.125 |
| w30 | 7 | 0.103031 | 2.93 |
| w31 | 8 | -0.015141 | 2.102 |
| w32 | 8 | -0.198071 | -0.705 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | 0.014142 | -0.13 |
| w19 | 6 | 0.070792 | -3.017 |
| w20 | 7 | -0.009737 | 5.685 |
| w21 | 7 | -0.000903 | 5.393 |
| w22 | 2 | 0.007059 | 10.767 |
| w23 | 5 | 0.152713 | 4.935 |
| w24 | 8 | -0.14186 | -5.453 |
| w25 | 3 | -0.060298 | -5.969 |
| w26 | 6 | -0.114352 | -16.299 |
| w27 | 6 | -0.031587 | -1.843 |
| w28 | 5 | 0.093594 | -1.899 |
| w29 | 7 | 0.028586 | -5.636 |
| w30 | 8 | 0.170349 | -0.603 |
| w31 | 8 | 0.033903 | 5.347 |
| w32 | 7 | -0.091156 | -6.862 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.124172 | 12.209 |
| w23 | 7 | 0.021121 | -0.84 |
| w24 | 7 | -0.210023 | -1.715 |
| w25 | 3 | -0.080678 | -6.539 |
| w26 | 5 | -0.026851 | -5.178 |
| w27 | 6 | -0.116172 | -6.448 |
| w28 | 3 | -0.071789 | -5.598 |
| w29 | 8 | 0.045981 | 1.624 |
| w30 | 6 | 0.191881 | 1.995 |
| w31 | 7 | 0.047483 | 1.317 |
| w32 | 6 | 0.089215 | 0.346 |


## The regime (common/regime.md, A regime's measures)

28126 coin-days, 2592 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 412 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 188 | 36.0 | 49.7 | 847 | 0.175 % |
| choppy | 21.3 % | 243 | 21.0 | 24.7 | 518 | 0.263 % |
| falling | 45.2 % | 209 | 61.0 | 60.9 | 1215 | 0.090 % |
| unknown | 0.2 % | 3 | 21.0 | 21.3 | 12 | 0.161 % |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 200 | 58.5 | 61.2 | 1197 | 0.032 % |
| agitated | 29.8 % | 162 | 45.5 | 51.7 | 756 | 0.197 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 639 | 0.327 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 283 | -0.178 % |
| rising agitated | 13.9 % | 99 | 31.0 | 39.5 | 337 | 0.422 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 261 | 0.150 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 116 | 0.060 % |
| falling calm | 23.6 % | 156 | 30.0 | 42.5 | 653 | 0.075 % |
| falling agitated | 10.5 % | 85 | 32.0 | 34.7 | 303 | -0.001 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 639 | 0.327 % |
