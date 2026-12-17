# Backtest of 134-01_low-recent-swing-then-rises_1d

- Plan: `../../../../03_test_plan/n1217_funding_run/plans/134-01_low-recent-swing-then-rises_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO as XRPUSD, NEARUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, XMRUSD, BCHUSD, ATOMUSD, LTCUSD, INJUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 750 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.148334 | -12.219 |
| w13 | 10 | 0.113776 | 3.83 |
| w14 | 9 | 0.039158 | 10.663 |
| w15 | 8 | 0.059333 | 20.735 |
| w16 | 4 | 0.029115 | -10.176 |
| w17 | 3 | 0.108047 | 5.95 |
| w18 | 3 | -0.008188 | -4.943 |
| w19 | 7 | -0.079087 | -4.367 |
| w21 | 0 | -0.082367 | 0.0 |
| w22 | 0 | 0.023275 | 0.0 |
| w23 | 0 | 0.139522 | 0.0 |
| w24 | 11 | 0.078588 | 6.443 |
| w25 | 12 | 0.018264 | 7.031 |
| w26 | 14 | -0.089268 | -8.571 |
| w27 | 11 | -0.138303 | -16.254 |
| w28 | 5 | 0.046815 | 2.782 |
| w29 | 2 | 0.153413 | 5.718 |
| w30 | 7 | -0.066512 | -7.73 |
| w31 | 10 | -0.028279 | -8.072 |
| w32 | 8 | -0.100439 | -7.325 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 7 | 0.012807 | 2.712 |
| w28 | 12 | -0.055059 | -5.429 |
| w29 | 9 | 0.061876 | 6.842 |
| w30 | 16 | 0.057305 | 3.696 |
| w31 | 7 | -0.103779 | -9.727 |
| w32 | 10 | 0.033493 | 15.174 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.029718 | -0.038 |
| w11 | 5 | -0.087287 | -0.371 |
| w12 | 10 | -0.119954 | -7.769 |
| w13 | 10 | -0.025195 | -4.521 |
| w14 | 7 | 0.178924 | 13.709 |
| w15 | 6 | 0.015416 | 3.946 |
| w16 | 9 | 0.035759 | 3.578 |
| w17 | 7 | 0.056653 | 6.952 |
| w18 | 9 | 0.103044 | 12.533 |
| w19 | 11 | -0.197223 | -9.083 |
| w20 | 14 | -0.055879 | -1.737 |
| w21 | 6 | -0.066274 | -4.662 |
| w22 | 9 | 0.009717 | -0.733 |
| w23 | 11 | -0.183267 | -18.557 |
| w24 | 11 | 0.050517 | 7.146 |
| w25 | 8 | -0.142703 | -0.907 |
| w26 | 11 | -0.14018 | -9.905 |
| w27 | 4 | -0.018101 | -2.66 |
| w28 | 4 | 0.103144 | 0.661 |
| w29 | 8 | 0.085196 | 8.372 |
| w30 | 5 | -0.053968 | -15.887 |
| w31 | 6 | 0.098005 | 6.648 |
| w32 | 7 | 0.120819 | 13.688 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 13 | -0.156073 | -12.39 |
| w24 | 12 | 0.140595 | -1.708 |
| w25 | 8 | 0.119935 | 13.339 |
| w26 | 10 | -0.111719 | -3.777 |
| w27 | 4 | -0.069365 | -10.79 |
| w28 | 9 | -0.102798 | -1.349 |
| w29 | 8 | -0.026246 | 5.514 |
| w30 | 7 | -0.02696 | -5.317 |
| w31 | 12 | -0.058777 | -6.9 |
| w32 | 12 | -0.053871 | -0.854 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 15 | 0.105997 | 4.363 |
| w23 | 11 | -0.080442 | -8.583 |
| w24 | 5 | -0.064223 | -7.659 |
| w25 | 8 | 0.154353 | 11.067 |
| w26 | 11 | -0.193879 | -3.372 |
| w27 | 4 | -0.007796 | 5.103 |
| w28 | 8 | -0.070223 | -1.158 |
| w29 | 7 | -0.004928 | 0.219 |
| w30 | 10 | -0.043925 | -11.253 |
| w31 | 12 | -0.074962 | -3.99 |
| w32 | 9 | 0.150147 | 11.777 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 13 | -0.006692 | 5.427 |
| w21 | 14 | 0.041063 | 3.185 |
| w22 | 10 | 0.064636 | 2.135 |
| w23 | 10 | -0.068585 | -5.865 |
| w24 | 7 | -0.059829 | -5.381 |
| w25 | 6 | 0.036741 | -5.867 |
| w26 | 10 | -0.232565 | -8.527 |
| w27 | 8 | -0.127177 | -6.294 |
| w28 | 6 | -0.030165 | -1.404 |
| w29 | 9 | 0.12365 | 13.755 |
| w30 | 6 | -0.073739 | -7.26 |
| w31 | 10 | -0.029726 | -4.551 |
| w32 | 9 | 0.04678 | -1.761 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 10 | -0.027499 | -2.553 |
| w12 | 10 | -0.066083 | -5.597 |
| w13 | 10 | 0.142084 | 6.523 |
| w14 | 10 | 0.031472 | 6.86 |
| w15 | 8 | 0.041171 | -1.476 |
| w16 | 8 | 0.082542 | -3.619 |
| w17 | 5 | 0.052069 | 9.949 |
| w18 | 5 | 0.022878 | -1.485 |
| w19 | 9 | 0.029689 | -0.342 |
| w20 | 8 | -0.012598 | 0.387 |
| w21 | 5 | -0.075427 | -5.283 |
| w22 | 8 | 0.014122 | 3.549 |
| w23 | 12 | -0.212721 | -18.019 |
| w24 | 14 | 0.144526 | 8.482 |
| w25 | 2 | -0.032181 | 14.653 |
| w26 | 10 | -0.022659 | -2.422 |
| w27 | 8 | -0.083434 | -3.22 |
| w28 | 10 | 0.006686 | 6.474 |
| w29 | 9 | 0.06437 | 5.55 |
| w30 | 8 | 0.078986 | 0.17 |
| w31 | 8 | 0.170406 | 14.731 |
| w32 | 6 | 0.072772 | 8.357 |

- BCHUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 7 | -0.099765 | -6.654 |
| w13 | 7 | -0.015698 | -5.442 |
| w14 | 6 | -0.004976 | 2.505 |
| w15 | 8 | 0.021407 | 2.776 |
| w16 | 6 | 0.067176 | -10.07 |
| w17 | 4 | 0.0332 | 7.105 |
| w18 | 6 | 0.038919 | -3.828 |
| w19 | 12 | -0.095964 | -5.662 |
| w20 | 11 | -0.086225 | 3.855 |
| w21 | 8 | -0.109652 | -10.359 |
| w22 | 7 | 0.117246 | 10.268 |
| w23 | 11 | -0.139476 | -22.897 |
| w24 | 16 | -0.003029 | 0.101 |
| w25 | 7 | 0.072267 | -4.177 |
| w26 | 6 | -0.126668 | -3.155 |
| w27 | 10 | -0.004551 | 4.192 |
| w28 | 10 | -0.018836 | 0.888 |
| w29 | 8 | 0.096909 | 4.75 |
| w30 | 13 | -0.059787 | -6.464 |
| w31 | 7 | -0.073178 | -6.607 |
| w32 | 9 | 0.128745 | 17.891 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.031858 | -1.417 |
| w19 | 3 | -0.033171 | -3.187 |
| w20 | 12 | -0.006498 | -1.602 |
| w21 | 10 | 0.00239 | 2.66 |
| w22 | 10 | 0.139945 | 9.666 |
| w23 | 10 | -0.117261 | -12.495 |
| w24 | 8 | 0.00719 | -6.092 |
| w25 | 7 | 0.118005 | 8.854 |
| w26 | 9 | -0.180132 | -4.993 |
| w27 | 5 | -0.070609 | -1.376 |
| w28 | 1 | -0.04982 | -0.857 |
| w29 | 9 | 0.046919 | 4.29 |
| w30 | 9 | -0.114213 | -9.951 |
| w31 | 7 | 0.070814 | 2.126 |
| w32 | 10 | 0.017677 | 3.111 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.117583 | 0.0 |
| w4 | 6 | -0.093373 | -33.955 |
| w5 | 5 | -0.01782 | -7.598 |
| w6 | 5 | 0.092809 | 14.352 |
| w7 | 3 | -0.0925 | -2.925 |
| w8 | 8 | -0.121673 | -11.124 |
| w9 | 8 | -0.052481 | -3.766 |
| w10 | 11 | 0.128346 | 3.153 |
| w11 | 10 | -0.109303 | -8.492 |
| w12 | 8 | -0.13826 | -8.347 |
| w13 | 8 | 0.111459 | 10.245 |
| w14 | 11 | -0.03487 | 4.126 |
| w15 | 10 | 0.051372 | -8.096 |
| w16 | 6 | 0.034397 | -2.396 |
| w17 | 4 | 0.087503 | 7.934 |
| w18 | 10 | 0.126893 | 7.676 |
| w19 | 6 | -0.073793 | -8.648 |
| w20 | 11 | -0.088112 | -5.283 |
| w21 | 7 | -0.073692 | -8.813 |
| w22 | 12 | -0.054098 | 1.989 |
| w23 | 9 | -0.122487 | -10.547 |
| w24 | 10 | 0.000718 | 1.522 |
| w25 | 7 | 0.037462 | 7.561 |
| w26 | 14 | -0.081837 | -6.528 |
| w27 | 6 | -0.042384 | -10.998 |
| w28 | 7 | -0.041601 | -2.212 |
| w29 | 4 | 0.126995 | 5.673 |
| w30 | 9 | 0.01127 | -1.833 |
| w31 | 7 | -0.078949 | -7.791 |
| w32 | 11 | 0.092002 | 1.524 |

- INJUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | -0.041083 | -4.119 |
| w25 | 9 | 0.072649 | 9.679 |
| w26 | 11 | 0.003909 | -1.778 |
| w27 | 3 | -0.028863 | 0.878 |
| w28 | 11 | 0.024418 | 0.993 |
| w29 | 10 | 0.057971 | 3.883 |
| w30 | 9 | -0.040095 | -7.244 |
| w31 | 9 | 0.02938 | -1.795 |
| w32 | 12 | 0.128451 | 11.829 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.063484 | 4.083 |
| w21 | 12 | 0.074398 | 7.859 |
| w22 | 13 | -0.027589 | -5.486 |
| w23 | 16 | -0.091923 | -10.997 |
| w24 | 9 | -0.079205 | -7.886 |
| w25 | 8 | 0.134769 | 13.988 |
| w26 | 6 | -0.202872 | -2.372 |
| w27 | 7 | -0.129294 | -15.054 |
| w28 | 7 | 0.005862 | 3.991 |
| w29 | 4 | 0.04617 | 1.883 |
| w30 | 8 | -0.019884 | -10.297 |
| w31 | 13 | 0.044397 | 0.715 |
| w32 | 13 | 0.153932 | 9.199 |


## The regime (common/regime.md, A regime's measures)

23499 coin-days, 21807 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 63 of 396 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.4 % | 161 | 31.0 | 41.5 | 5976 | 0.002 % |
| choppy | 27.3 % | 244 | 23.0 | 26.2 | 5868 | -0.006 % |
| falling | 44.3 % | 184 | 48.0 | 56.6 | 9963 | -0.011 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 371 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 183 | 63.0 | 58.7 | 9991 | -0.014 % |
| agitated | 34.8 % | 164 | 40.0 | 49.9 | 7458 | 0.007 % |
| unknown | 19.5 % | 217 | 19.0 | 21.1 | 4358 | -0.010 % |

**Regime**: false changes 75 of 680 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.1 % | 87 | 17.0 | 21.8 | 1659 | 0.010 % |
| rising agitated | 14.6 % | 98 | 27.0 | 35.1 | 3026 | 0.016 % |
| choppy calm | 13.6 % | 147 | 19.0 | 21.7 | 2914 | -0.017 % |
| choppy agitated | 8.2 % | 95 | 20.0 | 20.2 | 1761 | 0.003 % |
| falling calm | 24.1 % | 136 | 28.0 | 41.6 | 5418 | -0.020 % |
| falling agitated | 12.0 % | 93 | 31.0 | 30.3 | 2671 | 0.001 % |
| unknown | 19.5 % | 217 | 19.0 | 21.1 | 4358 | -0.010 % |
