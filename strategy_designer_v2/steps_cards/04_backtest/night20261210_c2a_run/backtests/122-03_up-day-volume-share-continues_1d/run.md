# Backtest of 122-03_up-day-volume-share-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/122-03_up-day-volume-share-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.015127 | 0.0 |
| w2 | 23 | 0.015442 | 6.032 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | 0.023581 | 5.196 |
| w5 | 44 | -0.068971 | 44.704 |
| w6 | 28 | 0.038337 | 76.127 |
| w7 | 23 | -0.076292 | -9.126 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | -0.043025 | 6.236 |
| w11 | 32 | -0.023804 | -1.197 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.139994 | -5.54 |
| w14 | 6 | -0.012873 | -0.047 |
| w15 | 13 | 0.052842 | 22.691 |
| w16 | 31 | 0.055997 | 39.555 |
| w17 | 8 | -0.082599 | -7.046 |
| w18 | 4 | -0.157277 | -11.455 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | -0.100883 | -4.447 |
| w22 | 28 | -0.019063 | 6.444 |
| w23 | 5 | -0.147726 | -16.12 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | -0.078637 | -5.096 |
| w26 | 15 | 0.005103 | -3.656 |
| w27 | 5 | -0.012054 | 9.749 |
| w28 | 23 | -0.079833 | -11.303 |
| w29 | 7 | -0.088218 | -4.144 |
| w30 | 11 | -0.066953 | -15.653 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.18162 | -11.027 |
| w16 | 29 | 0.033911 | 60.585 |
| w17 | 7 | -0.120205 | -11.099 |
| w18 | 18 | -0.177461 | -15.115 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.116705 | 35.675 |
| w25 | 20 | 0.090207 | 12.152 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.128036 | -4.51 |
| w28 | 15 | -0.115095 | -14.09 |
| w29 | 2 | -0.108157 | -5.046 |
| w30 | 4 | 0.013546 | -5.178 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 24 | -0.16024 | -6.662 |
| w7 | 16 | -0.143726 | -10.934 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.021597 | -1.803 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | -0.168636 | -16.736 |
| w14 | 25 | -0.019844 | 19.606 |
| w15 | 9 | -0.228695 | -23.188 |
| w16 | 23 | 0.003527 | 47.075 |
| w17 | 8 | -0.116293 | -6.945 |
| w18 | 11 | -0.05125 | -2.128 |
| w19 | 4 | -0.14552 | -7.135 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.148256 | -6.182 |
| w25 | 2 | -0.206857 | -9.544 |
| w26 | 11 | 0.020573 | 7.874 |
| w27 | 22 | 0.010242 | 20.585 |
| w28 | 8 | -0.091357 | -8.531 |
| w29 | 1 | -0.171145 | -9.321 |
| w30 | 34 | 0.098834 | 132.829 |
| w31 | 8 | -0.184359 | -15.711 |
| w32 | 20 | -0.096265 | 16.02 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.142691 | -10.699 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.13273 | -1.807 |
| w25 | 33 | -0.024564 | -6.914 |
| w26 | 0 | None | 0.0 |
| w27 | 26 | 0.006579 | 48.364 |
| w28 | 14 | -0.042126 | -13.111 |
| w29 | 23 | -0.115746 | -2.454 |
| w30 | 14 | -0.061593 | -16.617 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.083107 | -4.01 |
| w23 | 1 | -0.03402 | -2.605 |
| w24 | 6 | 0.061827 | 19.204 |
| w25 | 17 | 0.145451 | 14.594 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.12292 | -4.491 |
| w28 | 8 | -0.027723 | -5.586 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | 0.006014 | 6.433 |
| w16 | 35 | 0.054103 | 284.087 |
| w17 | 34 | -0.010796 | -2.285 |
| w18 | 4 | -0.104573 | -7.77 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.092447 | -5.126 |
| w22 | 9 | -0.100775 | -8.381 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.051338 | 14.698 |
| w25 | 30 | 0.203567 | 69.11 |
| w26 | 10 | -0.032598 | -5.844 |
| w27 | 10 | 0.078868 | 46.401 |
| w28 | 16 | -0.080929 | -15.607 |
| w29 | 1 | -0.030968 | -0.693 |
| w30 | 11 | 0.015333 | -6.114 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.11021 | -4.195 |
| w11 | 28 | -0.037622 | -5.253 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.089822 | -8.186 |
| w14 | 6 | -0.12391 | -10.288 |
| w15 | 8 | 0.020232 | 2.099 |
| w16 | 27 | 0.072349 | 71.367 |
| w17 | 6 | -0.04651 | -0.852 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.166836 | -15.993 |
| w23 | 19 | -0.206532 | -10.36 |
| w24 | 39 | -0.027197 | 11.481 |
| w25 | 35 | 0.102518 | 52.11 |
| w26 | 20 | 0.00015 | -7.585 |
| w27 | 11 | -0.051365 | -2.747 |
| w28 | 10 | -0.090698 | -13.172 |
| w29 | 16 | -0.055975 | 5.87 |
| w30 | 24 | -0.112622 | -16.319 |
| w31 | 7 | -0.020036 | -4.714 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 26 | 0.081853 | 79.417 |
| w7 | 23 | -0.085185 | -8.889 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 32 | -0.123338 | -8.475 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.204976 | -27.993 |
| w14 | 21 | 0.016806 | 39.858 |
| w15 | 29 | -0.154088 | 17.178 |
| w16 | 22 | 0.077143 | 74.841 |
| w17 | 10 | -0.182318 | -22.335 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.056438 | -2.675 |
| w20 | 2 | -0.098493 | 0.352 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.151412 | -19.197 |
| w23 | 10 | -0.061285 | -7.177 |
| w24 | 19 | -0.123068 | -6.766 |
| w25 | 1 | -0.095641 | -6.675 |
| w26 | 18 | -0.073393 | 3.924 |
| w27 | 17 | -0.115605 | -11.711 |
| w28 | 28 | -0.014525 | 27.998 |
| w29 | 30 | 0.041087 | 6.39 |
| w30 | 18 | -0.146572 | -3.071 |
| w31 | 14 | -0.041253 | 1.248 |
| w32 | 1 | 0.131051 | 15.729 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 17 | -0.014984 | -7.065 |
| w14 | 6 | 0.124281 | 40.736 |
| w15 | 32 | -0.170287 | -19.337 |
| w16 | 33 | 0.002367 | 50.823 |
| w17 | 5 | -0.101739 | -9.733 |
| w18 | 20 | -0.11611 | -2.469 |
| w19 | 4 | -0.080644 | -6.934 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.098267 | -5.922 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.007856 | 8.316 |
| w25 | 25 | 0.039882 | -1.038 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.244395 | -12.481 |
| w28 | 9 | -0.050994 | -5.429 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 32 | 0.00364 | 73.649 |
| w17 | 20 | -0.135751 | -11.337 |
| w18 | 16 | -0.039054 | -15.762 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.150867 | -13.777 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.042701 | 1.696 |
| w23 | 26 | 0.098824 | 21.431 |
| w24 | 39 | -0.037667 | 47.417 |
| w25 | 30 | 0.080641 | 28.181 |
| w26 | 21 | -0.24263 | -22.418 |
| w27 | 44 | -0.047529 | 116.554 |
| w28 | 36 | -0.18559 | -7.406 |
| w29 | 41 | 0.042646 | 52.919 |
| w30 | 19 | -0.073136 | -15.588 |
| w31 | 14 | -0.033904 | 1.741 |
| w32 | 49 | 0.005048 | 0.407 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 40 | -0.03391 | 9.45 |
| w3 | 19 | 0.068295 | -4.893 |
| w4 | 19 | 0.195751 | 141.354 |
| w5 | 37 | 0.043418 | 77.841 |
| w6 | 30 | -0.032389 | 41.914 |
| w7 | 26 | -0.044206 | 1.356 |
| w8 | 1 | -0.066726 | 0.27 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.063955 | -3.835 |
| w11 | 33 | 0.11221 | 24.474 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.315126 | -26.472 |
| w14 | 25 | 0.168688 | 76.373 |
| w15 | 30 | -0.124882 | 15.08 |
| w16 | 28 | 0.08295 | 94.063 |
| w17 | 20 | -0.11177 | -0.357 |
| w18 | 31 | -0.052841 | -5.358 |
| w19 | 1 | -0.103907 | -3.555 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.123291 | 6.938 |
| w23 | 31 | 0.062253 | -3.936 |
| w24 | 11 | 0.006225 | 9.351 |
| w25 | 32 | 0.007995 | 27.57 |
| w26 | 20 | 0.080832 | 6.054 |
| w27 | 6 | -0.119938 | -4.687 |
| w28 | 10 | -0.03487 | -12.796 |
| w29 | 9 | -0.060919 | 9.183 |
| w30 | 23 | -0.054615 | -14.453 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 23 | -0.273945 | -9.297 |
| w23 | 7 | -0.136004 | -8.587 |
| w24 | 10 | -0.064442 | 1.654 |
| w25 | 26 | -0.048506 | -25.096 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.12147 | -6.255 |
| w28 | 17 | -0.028312 | -12.205 |
| w29 | 1 | -0.050506 | -1.009 |
| w30 | 12 | -0.050175 | -11.005 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 10335 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 10225 | 0.117 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 110 | -0.295 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 3002 | 0.106 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 4361 | 0.089 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2972 | 0.154 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 2969 | 0.106 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 4321 | 0.092 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 33 | 0.076 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 40 | -0.257 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2972 | 0.154 % |
