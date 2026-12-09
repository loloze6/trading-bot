# Backtest of 114-03.g2_young-decline-bounce-continues_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03.g2_young-decline-bounce-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 8 | 0.072321 | 4.131 |
| w8 | 27 | -0.006247 | -0.764 |
| w9 | 29 | 0.024355 | 18.577 |
| w10 | 12 | 0.035891 | 5.29 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.124924 | 1.505 |
| w13 | 14 | -0.0153 | 1.777 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.017935 | -3.226 |
| w18 | 0 | None | 0.0 |
| w19 | 23 | -0.080027 | -8.853 |
| w20 | 26 | 0.034905 | 26.627 |
| w21 | 26 | -0.060069 | 2.241 |
| w22 | 4 | 0.237934 | 17.668 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.12282 | -0.564 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.048699 | 4.693 |
| w28 | 3 | 0.127714 | 5.544 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.142296 | -4.251 |
| w31 | 25 | 0.045154 | 21.973 |
| w32 | 20 | 0.064194 | -7.824 |

- DOTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 23 | -0.110166 | -6.054 |
| w22 | 2 | 0.187415 | 15.277 |
| w23 | 19 | 0.042874 | 4.912 |
| w24 | 23 | 0.137867 | 12.731 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.063853 | -0.198 |
| w27 | 20 | 0.067145 | -2.512 |
| w28 | 13 | -0.036193 | -4.851 |
| w29 | 26 | 0.027861 | -3.78 |
| w30 | 13 | -0.111227 | -4.166 |
| w31 | 29 | -0.076992 | 5.606 |
| w32 | 31 | -0.046496 | -11.459 |

- ZECUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 26 | -0.099111 | -1.494 |
| w10 | 15 | 0.060167 | 12.297 |
| w11 | 3 | -0.096657 | -1.977 |
| w12 | 22 | -0.051076 | -2.949 |
| w13 | 9 | 0.210937 | 10.559 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.031295 | 4.253 |
| w18 | 9 | 0.028435 | 1.406 |
| w19 | 12 | -0.002212 | 6.379 |
| w20 | 29 | -0.075628 | 0.005 |
| w21 | 30 | -0.080017 | 8.994 |
| w22 | 24 | -0.099322 | 2.919 |
| w23 | 22 | 0.011114 | -1.072 |
| w24 | 14 | 0.02107 | -6.521 |
| w25 | 5 | 0.107586 | 7.067 |
| w26 | 9 | 0.019666 | -7.085 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | -0.10604 | -3.141 |
| w29 | 1 | 0.078206 | 0.858 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.054156 | -0.694 |
| w32 | 0 | None | 0.0 |

- INJUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | -0.067897 | -14.407 |
| w27 | 13 | -0.006676 | -8.259 |
| w28 | 18 | -0.018098 | -1.358 |
| w29 | 25 | -0.095615 | -2.401 |
| w30 | 17 | -0.140146 | 2.762 |
| w31 | 29 | 0.043124 | 7.004 |
| w32 | 4 | 0.082499 | 7.762 |

- GRTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.031921 | 5.091 |
| w23 | 6 | 0.087723 | -0.408 |
| w24 | 16 | 0.056784 | 0.284 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.047588 | -3.323 |
| w27 | 15 | 0.060236 | -1.974 |
| w28 | 15 | -0.027461 | -1.792 |
| w29 | 25 | -0.061348 | 7.599 |
| w30 | 21 | -0.183277 | -9.207 |
| w31 | 26 | -0.035712 | 2.387 |
| w32 | 28 | -0.035011 | -3.243 |

- DOGEUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 33 | -0.125304 | -2.946 |
| w20 | 27 | 0.023154 | 11.876 |
| w21 | 15 | 0.021159 | 29.644 |
| w22 | 4 | 0.045027 | 2.969 |
| w23 | 14 | -0.140269 | -4.195 |
| w24 | 13 | 0.113379 | 2.812 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.041184 | -0.931 |
| w27 | 14 | 0.002407 | -3.933 |
| w28 | 13 | -0.069511 | -7.471 |
| w29 | 23 | 0.082061 | 9.177 |
| w30 | 16 | -0.085376 | 2.687 |
| w31 | 30 | -0.070807 | 9.13 |
| w32 | 30 | 0.139044 | 6.497 |

- ADAUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.084055 | -5.416 |
| w19 | 23 | -0.015103 | -3.398 |
| w20 | 34 | -0.060765 | -0.02 |
| w21 | 22 | -0.064302 | 5.688 |
| w22 | 12 | 0.131335 | 10.989 |
| w23 | 11 | 0.032162 | 1.658 |
| w24 | 13 | 0.064951 | -0.293 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.105357 | 3.647 |
| w27 | 17 | 0.052906 | -18.574 |
| w28 | 3 | 0.0124 | 0.753 |
| w29 | 13 | 0.119097 | 11.109 |
| w30 | 16 | -0.045821 | 9.63 |
| w31 | 32 | -0.121024 | 4.712 |
| w32 | 26 | 0.005806 | -18.253 |

- BCHUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 12 | 0.026453 | 4.265 |
| w13 | 9 | 0.050171 | 13.293 |
| w14 | 24 | -0.079515 | -10.235 |
| w15 | 2 | 0.019 | 3.203 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.032622 | 0.336 |
| w18 | 17 | 0.015183 | -6.192 |
| w19 | 33 | -0.029751 | -6.315 |
| w20 | 29 | 0.066376 | 26.151 |
| w21 | 29 | -0.158685 | -5.381 |
| w22 | 7 | 0.201756 | 3.916 |
| w23 | 6 | 0.100982 | 72.761 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.090531 | -1.547 |
| w27 | 20 | -0.077501 | -14.548 |
| w28 | 14 | -0.036538 | -8.723 |
| w29 | 2 | -0.005655 | -1.312 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.058934 | -1.408 |
| w32 | 24 | 0.151794 | 40.09 |

- LTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 15 | -0.148435 | -13.726 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | 0.109863 | 3.507 |
| w8 | 17 | -0.070859 | -0.137 |
| w9 | 27 | -0.05812 | -5.009 |
| w10 | 8 | -0.007904 | -1.518 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | -0.004003 | -2.331 |
| w13 | 13 | -0.014921 | -2.517 |
| w14 | 22 | -0.073545 | -9.638 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.018941 | 2.258 |
| w18 | 9 | -0.007357 | -2.967 |
| w19 | 27 | -0.078357 | -7.504 |
| w20 | 31 | -0.041584 | 10.99 |
| w21 | 11 | 0.002149 | -2.583 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.001226 | 0.761 |
| w24 | 25 | -0.05846 | -10.628 |
| w25 | 7 | -0.014798 | -2.471 |
| w26 | 17 | -0.079664 | -6.434 |
| w27 | 15 | 0.005103 | -7.588 |
| w28 | 6 | 0.004134 | -0.262 |
| w29 | 11 | -0.010708 | 12.155 |
| w30 | 4 | -0.06313 | -1.477 |
| w31 | 28 | -0.035227 | 13.452 |
| w32 | 27 | 0.041748 | -12.049 |

- XMRUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 12 | -0.00936 | -5.589 |
| w11 | 0 | None | 0.0 |
| w12 | 19 | 0.023352 | 3.829 |
| w13 | 9 | 0.034675 | -2.508 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.041943 | 3.893 |
| w18 | 12 | 0.107577 | -1.462 |
| w19 | 14 | -0.096957 | -5.728 |
| w20 | 19 | -0.156276 | -5.869 |
| w21 | 23 | -0.140433 | -6.266 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.236108 | -4.787 |
| w24 | 12 | -0.154408 | -1.614 |
| w25 | 16 | -0.029148 | -0.685 |
| w26 | 4 | -0.139397 | -2.38 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.024154 | 5.696 |
| w32 | 9 | -0.076772 | -2.767 |

- AVAXUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.003639 | 0.445 |
| w27 | 11 | 0.012242 | -7.842 |
| w28 | 18 | -0.112167 | -4.338 |
| w29 | 22 | -0.031236 | 0.195 |
| w30 | 12 | -0.12189 | -0.261 |
| w31 | 26 | -0.039179 | 3.513 |
| w32 | 28 | 0.023547 | 0.645 |

- TRXUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 640 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 29 | -0.083872 | -9.937 |
| w20 | 4 | 0.046403 | -0.923 |
| w21 | 24 | -0.049327 | 6.115 |
| w22 | 4 | -0.008984 | -2.715 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.050426 | -8.027 |
| w31 | 19 | 0.095803 | 9.267 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26416 coin-days, 11235 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 394 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.0 % | 185 | 36.0 | 50.0 | 0 | - |
| choppy | 23.2 % | 242 | 21.0 | 25.3 | 522 | 0.105 % |
| falling | 41.8 % | 184 | 58.0 | 60.1 | 10713 | 0.012 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 35 of 389 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 201 | 64.0 | 61.4 | 6519 | 0.028 % |
| agitated | 34.6 % | 173 | 45.0 | 52.9 | 2718 | -0.006 % |
| unknown | 18.7 % | 232 | 19.0 | 21.2 | 1998 | 0.007 % |

**Regime**: false changes 70 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 103 | 20.0 | 29.8 | 0 | - |
| rising agitated | 17.1 % | 113 | 28.0 | 39.9 | 0 | - |
| choppy calm | 11.1 % | 140 | 19.0 | 21.0 | 350 | 0.073 % |
| choppy agitated | 7.4 % | 99 | 19.0 | 19.7 | 127 | -0.051 % |
| falling calm | 24.0 % | 142 | 28.0 | 44.6 | 6169 | 0.026 % |
| falling agitated | 10.2 % | 89 | 29.0 | 30.2 | 2591 | -0.004 % |
| unknown | 18.7 % | 232 | 19.0 | 21.2 | 1998 | 0.007 % |
