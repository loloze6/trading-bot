# Backtest of 133-02_sustained-large-trades-extend-move_1d

- Plan: `../../../../03_test_plan/n1217_tradesize_run/plans/133-02_sustained-large-trades-extend-move_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 178 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 30 | -0.108335 | -13.784 |
| w9 | 22 | 0.030085 | 28.178 |
| w10 | 15 | -0.016881 | -3.143 |
| w11 | 24 | 0.015223 | -24.262 |
| w12 | 19 | -0.063753 | 9.856 |
| w13 | 10 | -0.055378 | -4.819 |
| w14 | 18 | -0.039908 | -15.41 |
| w15 | 23 | -0.205296 | -23.302 |
| w16 | 9 | -0.077842 | -35.275 |
| w17 | 15 | -0.155968 | 22.851 |
| w18 | 9 | 0.007806 | -29.406 |
| w19 | 16 | 0.015327 | 4.819 |
| w20 | 11 | -0.043854 | 0.223 |
| w21 | 7 | 0.049998 | -16.773 |
| w22 | 14 | -0.042308 | -40.688 |
| w23 | 10 | -0.008508 | -9.073 |
| w24 | 17 | -0.043659 | -20.592 |
| w25 | 6 | 0.005188 | -13.558 |
| w26 | 15 | -0.088052 | -34.667 |
| w27 | 13 | -0.157601 | -32.434 |
| w28 | 14 | 0.178239 | 38.462 |
| w29 | 11 | 0.000846 | -13.947 |
| w30 | 14 | 0.020997 | -2.666 |
| w31 | 9 | 0.008155 | -6.949 |
| w32 | 32 | 0.093353 | 96.349 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 178 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.010244 | -4.077 |
| w18 | 13 | -0.153326 | -2.021 |
| w19 | 12 | 0.019441 | 8.514 |
| w20 | 15 | -0.001486 | -17.24 |
| w21 | 19 | -0.079096 | -42.286 |
| w22 | 18 | 0.048139 | 23.605 |
| w23 | 19 | -0.077796 | -3.526 |
| w24 | 21 | 0.126158 | 30.463 |
| w25 | 14 | -0.031792 | -11.672 |
| w26 | 13 | -0.093424 | -19.974 |
| w27 | 11 | -0.038089 | -13.056 |
| w28 | 18 | -0.13455 | 31.085 |
| w29 | 27 | -0.089006 | -3.939 |
| w30 | 11 | 0.018461 | 26.249 |
| w31 | 14 | 0.031414 | 9.674 |
| w32 | 10 | 0.072435 | -11.826 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 7 | 0.075673 | 0.352 |
| w6 | 13 | -0.034175 | -24.104 |
| w7 | 12 | -0.033215 | -3.893 |
| w8 | 16 | 0.038011 | -19.508 |
| w9 | 23 | 0.175596 | 18.218 |
| w10 | 13 | 0.13333 | 7.256 |
| w11 | 8 | -0.070706 | -4.239 |
| w12 | 25 | -0.068808 | -8.877 |
| w13 | 11 | 0.030905 | -12.784 |
| w14 | 14 | -0.093204 | -27.277 |
| w15 | 6 | -0.122077 | -14.902 |
| w16 | 15 | 0.143537 | -5.351 |
| w17 | 12 | -0.045231 | 4.518 |
| w18 | 17 | 0.08321 | 16.742 |
| w19 | 14 | -0.095894 | -37.919 |
| w20 | 16 | 0.004376 | -35.57 |
| w21 | 8 | 0.070579 | 30.917 |
| w22 | 12 | -0.029959 | 20.103 |
| w23 | 11 | 0.03795 | 10.434 |
| w24 | 9 | -0.006398 | 11.157 |
| w25 | 18 | 0.103572 | 2.447 |
| w26 | 7 | 0.057328 | -16.759 |
| w27 | 9 | -0.015569 | -30.586 |
| w28 | 14 | 0.095866 | -3.875 |
| w29 | 10 | 0.060631 | 1.165 |
| w30 | 17 | -0.010666 | -1.164 |
| w31 | 22 | -0.135019 | -11.862 |
| w32 | 6 | -0.068791 | -13.517 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 178 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.061574 | -3.47 |
| w23 | 19 | -0.169791 | 31.19 |
| w24 | 20 | -0.238623 | 28.996 |
| w25 | 10 | 0.059245 | -30.792 |
| w26 | 17 | -0.035458 | -14.522 |
| w27 | 14 | -0.007454 | 7.53 |
| w28 | 27 | 0.035503 | -22.914 |
| w29 | 11 | 0.206264 | 55.753 |
| w30 | 14 | -0.079651 | -20.486 |
| w31 | 26 | 0.033216 | 23.915 |
| w32 | 15 | 0.007591 | 12.214 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 178 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.123975 | -25.817 |
| w19 | 11 | -0.004149 | -21.691 |
| w20 | 22 | 0.034392 | -17.169 |
| w21 | 14 | -0.140802 | -26.525 |
| w22 | 8 | 0.040971 | 33.352 |
| w23 | 10 | -0.019234 | 0.744 |
| w24 | 14 | 0.083741 | 19.08 |
| w25 | 9 | -0.13 | -16.136 |
| w26 | 18 | -0.074584 | 8.628 |
| w27 | 22 | 0.036767 | -32.405 |
| w28 | 15 | 0.000338 | 23.26 |
| w29 | 15 | -0.060362 | -6.436 |
| w30 | 18 | -0.116917 | -16.78 |
| w31 | 18 | 0.030859 | 19.248 |
| w32 | 14 | 0.248559 | 28.666 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 178 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | -0.085501 | 2.795 |
| w16 | 3 | -0.020772 | -0.414 |
| w17 | 12 | -0.100361 | -27.537 |
| w18 | 16 | -0.042285 | -14.61 |
| w19 | 15 | -0.079858 | -19.228 |
| w20 | 23 | -0.029919 | -6.953 |
| w21 | 9 | 0.123437 | -31.706 |
| w22 | 22 | 0.061883 | -6.925 |
| w23 | 10 | -0.039964 | 4.987 |
| w24 | 19 | -0.072878 | -42.931 |
| w25 | 14 | 0.068653 | 61.865 |
| w26 | 6 | 0.013776 | 3.846 |
| w27 | 17 | 0.246784 | 82.597 |
| w28 | 30 | -0.019566 | -4.495 |
| w29 | 24 | -0.012209 | 11.302 |
| w30 | 11 | 0.147219 | -29.517 |
| w31 | 11 | 0.024987 | -5.679 |
| w32 | 23 | 0.002071 | 1.673 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.020392 | -1.882 |
| w16 | 10 | -0.049213 | -11.514 |
| w17 | 14 | 0.003698 | 15.089 |
| w18 | 12 | -0.17723 | -28.311 |
| w19 | 11 | -0.080032 | -28.284 |
| w20 | 16 | 0.023921 | 34.64 |
| w21 | 8 | 0.054729 | 23.359 |
| w22 | 20 | -0.120482 | -41.741 |
| w23 | 10 | -0.010102 | 5.465 |
| w24 | 14 | 0.113423 | 14.731 |
| w25 | 3 | 0.027764 | 10.663 |
| w26 | 15 | -0.056594 | -13.478 |
| w27 | 12 | 0.027996 | -1.258 |
| w28 | 19 | -0.192493 | -13.717 |
| w29 | 12 | -0.130655 | -8.4 |
| w30 | 10 | 0.029739 | 16.813 |
| w31 | 16 | 0.046896 | -1.744 |
| w32 | 11 | 0.00988 | 9.655 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 178 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 15 | -0.10247 | -6.978 |
| w22 | 16 | 0.058313 | -27.55 |
| w23 | 14 | -0.083548 | -23.608 |
| w24 | 15 | 0.056277 | 135.779 |
| w25 | 8 | 0.023973 | 23.296 |
| w26 | 8 | -0.011474 | -9.477 |
| w27 | 10 | -0.090269 | -1.438 |
| w28 | 20 | 0.002803 | -22.142 |
| w29 | 16 | -0.006147 | -5.694 |
| w30 | 21 | 0.053309 | -20.807 |
| w31 | 21 | -0.031853 | -11.261 |
| w32 | 21 | -0.02537 | -34.614 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 178 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 22 | -0.000618 | -9.933 |
| w8 | 16 | 0.022942 | -14.653 |
| w9 | 22 | -0.047271 | -2.201 |
| w10 | 15 | -0.102595 | -21.153 |
| w11 | 18 | -0.062406 | -28.559 |
| w12 | 14 | 0.121044 | 61.872 |
| w13 | 21 | -0.336856 | -57.692 |
| w14 | 15 | 0.096302 | 30.394 |
| w15 | 14 | 0.082639 | 10.216 |
| w16 | 7 | 0.074312 | 9.564 |
| w17 | 19 | -0.166735 | -24.932 |
| w18 | 13 | -0.094361 | -15.787 |
| w19 | 17 | 0.078468 | -21.215 |
| w21 | 6 | 0.059559 | 32.452 |
| w22 | 14 | -0.079987 | -5.999 |
| w23 | 10 | 0.036051 | 21.14 |
| w24 | 23 | -0.001893 | 32.936 |
| w25 | 23 | -0.055565 | -28.762 |
| w26 | 14 | 0.177013 | 71.513 |
| w27 | 10 | 0.226056 | 73.667 |
| w28 | 22 | 0.003668 | -26.33 |
| w29 | 20 | -0.185558 | -19.897 |
| w30 | 10 | 0.143563 | 6.118 |
| w31 | 15 | -0.010164 | -6.169 |
| w32 | 17 | -0.028441 | -28.498 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 178 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 17 | -0.06588 | -11.528 |
| w18 | 19 | -0.020022 | -38.868 |
| w19 | 17 | -0.003699 | -14.509 |
| w20 | 25 | 0.007158 | -30.037 |
| w21 | 18 | 0.030046 | -0.323 |
| w22 | 17 | 0.017314 | -15.652 |
| w23 | 5 | 0.118709 | -8.874 |
| w24 | 14 | 0.100088 | -6.633 |
| w25 | 7 | -0.059549 | -6.357 |
| w26 | 23 | -0.07126 | -30.674 |
| w27 | 23 | 0.083376 | -58.047 |
| w28 | 21 | -0.089271 | -32.504 |
| w29 | 12 | -0.110537 | -29.024 |
| w30 | 12 | -0.069166 | -34.516 |
| w31 | 19 | 0.070805 | 9.929 |
| w32 | 12 | 0.145608 | 11.825 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 19 | -0.055345 | -6.835 |
| w23 | 14 | -0.081259 | -39.259 |
| w24 | 20 | 0.092033 | -50.905 |
| w25 | 11 | -0.044234 | -15.037 |
| w26 | 24 | 0.09128 | -5.188 |
| w27 | 10 | 0.008253 | 28.785 |
| w28 | 19 | 0.021925 | -29.22 |
| w29 | 13 | 0.009838 | 30.618 |
| w30 | 19 | -0.059208 | -59.878 |
| w31 | 19 | 0.154889 | 27.631 |
| w32 | 10 | 0.060417 | 3.167 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | 0.044747 | 12.642 |
| w18 | 22 | -0.029145 | -36.412 |
| w19 | 18 | 0.017163 | 15.787 |
| w20 | 19 | 0.034028 | -40.109 |
| w21 | 16 | -0.027986 | -2.036 |
| w22 | 15 | 0.007495 | 26.348 |
| w23 | 17 | 0.045892 | -4.961 |
| w24 | 24 | 0.101969 | -45.568 |
| w25 | 17 | 0.135956 | -15.771 |
| w26 | 14 | 0.106662 | 9.818 |
| w27 | 11 | -0.095383 | -30.332 |
| w28 | 12 | 0.095562 | 7.328 |
| w29 | 19 | -0.203881 | -25.778 |
| w30 | 21 | -0.04975 | -45.743 |
| w31 | 14 | 0.032274 | 6.774 |
| w32 | 19 | -0.053813 | -40.823 |


## The regime (common/regime.md, A regime's measures)

25689 coin-days, 8267 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 400 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 27.5 % | 176 | 29.0 | 40.2 | 1856 | -0.152 % |
| choppy | 23.4 % | 235 | 22.0 | 25.6 | 2026 | -0.170 % |
| falling | 48.6 % | 196 | 63.0 | 63.7 | 4366 | -0.056 % |
| unknown | 0.4 % | 4 | 28.0 | 28.8 | 19 | 0.460 % |

**Agitation**: false changes 24 of 339 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.1 % | 188 | 54.5 | 60.3 | 3748 | -0.006 % |
| agitated | 28.2 % | 145 | 41.0 | 50.0 | 2275 | -0.151 % |
| unknown | 27.6 % | 217 | 19.0 | 32.7 | 2244 | -0.220 % |

**Regime**: false changes 56 of 610 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.8 % | 82 | 18.0 | 24.4 | 520 | -0.286 % |
| rising agitated | 11.6 % | 90 | 26.0 | 33.0 | 772 | -0.116 % |
| choppy calm | 10.1 % | 121 | 19.0 | 21.5 | 913 | -0.078 % |
| choppy agitated | 6.4 % | 86 | 19.0 | 19.0 | 589 | -0.353 % |
| falling calm | 26.3 % | 146 | 31.0 | 46.2 | 2315 | 0.084 % |
| falling agitated | 10.3 % | 79 | 31.0 | 33.5 | 914 | -0.050 % |
| unknown | 27.6 % | 217 | 19.0 | 32.7 | 2244 | -0.220 % |
