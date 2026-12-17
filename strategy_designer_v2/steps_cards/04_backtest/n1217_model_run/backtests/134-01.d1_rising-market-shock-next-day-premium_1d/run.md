# Backtest of 134-01.d1_rising-market-shock-next-day-premium_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/134-01.d1_rising-market-shock-next-day-premium_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 12 | 0.019428 | 0.928 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.006758 | -0.877 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.114862 | -3.466 |
| w14 | 6 | 0.073424 | 3.86 |
| w15 | 18 | 0.008678 | 33.735 |
| w16 | 14 | 0.078532 | 24.328 |
| w17 | 6 | 0.125208 | 4.977 |
| w18 | 4 | -0.147459 | -6.681 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.006523 | 0.0 |
| w22 | 1 | -0.164208 | -5.76 |
| w23 | 20 | -0.079516 | -0.956 |
| w24 | 8 | 0.070112 | 4.747 |
| w25 | 4 | 0.039849 | 0.97 |
| w26 | 1 | 0.005934 | 0.121 |
| w27 | 6 | 0.075487 | 6.102 |
| w28 | 16 | 0.010807 | -1.007 |
| w29 | 12 | 0.127787 | 11.4 |
| w30 | 7 | -0.013255 | -2.729 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | -0.009779 | -3.097 |
| w14 | 6 | 0.291833 | 32.062 |
| w15 | 19 | 0.184223 | 13.459 |
| w16 | 23 | -0.036286 | 4.982 |
| w17 | 7 | 0.131881 | 9.699 |
| w18 | 16 | -0.010077 | -1.454 |
| w19 | 5 | -0.06185 | -4.948 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.045914 | -3.936 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.177432 | 10.3 |
| w25 | 24 | 0.098355 | 2.921 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.110378 | -4.7 |
| w28 | 5 | -0.135529 | -6.857 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 16 | 0.125897 | 20.533 |
| w7 | 9 | -0.051656 | -1.765 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | 0.016523 | -0.306 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.074607 | -3.953 |
| w14 | 21 | 0.108244 | 16.516 |
| w15 | 5 | -0.158511 | -10.25 |
| w16 | 21 | -0.041449 | 10.47 |
| w17 | 4 | -0.082864 | -9.55 |
| w18 | 4 | 0.06883 | 3.003 |
| w19 | 2 | -0.173274 | -4.888 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.05304 | 1.085 |
| w25 | 2 | -0.183755 | -7.396 |
| w26 | 5 | 0.002769 | 1.031 |
| w27 | 16 | 0.021305 | 4.006 |
| w28 | 5 | -0.017682 | -1.723 |
| w29 | 1 | -0.04868 | -1.018 |
| w30 | 23 | 0.104454 | 40.459 |
| w31 | 9 | -0.04596 | -4.498 |
| w32 | 14 | -0.092039 | -1.9 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 18 | 0.117959 | 14.627 |
| w23 | 2 | -0.098276 | -4.316 |
| w24 | 6 | -0.115227 | -4.764 |
| w25 | 18 | -0.130372 | -18.325 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.11515 | -4.049 |
| w28 | 10 | -0.020936 | -5.436 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.05793 | 0.601 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | 0.145228 | 7.493 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.01321 | 1.767 |
| w23 | 9 | -0.011605 | -3.874 |
| w24 | 7 | -0.058856 | -1.686 |
| w25 | 25 | 0.040691 | 7.486 |
| w26 | 7 | 0.10248 | 3.357 |
| w27 | 6 | -0.108541 | -5.439 |
| w28 | 5 | -0.087629 | -6.651 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | 0.077826 | 6.441 |
| w16 | 13 | 0.290979 | 205.292 |
| w17 | 13 | 0.122055 | 3.994 |
| w18 | 2 | -0.005414 | -0.448 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.019701 | 0.784 |
| w22 | 5 | -0.084795 | -4.725 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.127812 | -5.228 |
| w25 | 23 | 0.073797 | 19.983 |
| w26 | 9 | -0.016888 | -3.684 |
| w27 | 9 | 0.162518 | 22.201 |
| w28 | 8 | -0.013983 | -4.066 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.105318 | 4.205 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 24 | -0.175276 | -8.024 |
| w17 | 6 | 0.145112 | 6.235 |
| w18 | 16 | 0.063379 | 4.139 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.006122 | -0.086 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.009595 | -0.198 |
| w23 | 24 | -0.040589 | -1.713 |
| w24 | 22 | 0.132823 | 20.881 |
| w25 | 23 | -0.049424 | -9.961 |
| w26 | 7 | -0.07545 | -4.021 |
| w27 | 18 | 0.123009 | 82.537 |
| w28 | 25 | -0.038356 | -5.481 |
| w29 | 20 | -0.076174 | -1.138 |
| w30 | 10 | -0.038508 | -7.195 |
| w31 | 4 | -0.017603 | -1.279 |
| w32 | 23 | -0.059743 | -13.541 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.202932 | 19.856 |
| w25 | 23 | -0.203278 | -16.766 |
| w26 | 10 | -0.172925 | -13.187 |
| w27 | 4 | -0.096929 | -4.216 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.153405 | 5.798 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.043447 | -2.957 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.041671 | 0.0 |
| w2 | 14 | -0.143452 | -12.932 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | -0.034209 | -0.422 |
| w5 | 22 | 0.007895 | 7.922 |
| w6 | 21 | 0.114993 | 23.044 |
| w7 | 16 | -0.072913 | -5.393 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.011338 | 1.194 |
| w11 | 17 | 0.048279 | 3.289 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.185788 | -13.17 |
| w14 | 5 | 0.069458 | 4.725 |
| w15 | 12 | 0.047707 | 3.232 |
| w16 | 26 | 0.031548 | 8.566 |
| w17 | 6 | -0.01374 | -1.734 |
| w18 | 4 | -0.06346 | -3.304 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.113031 | -4.558 |
| w22 | 20 | -0.119671 | -12.245 |
| w23 | 2 | 0.023507 | 0.644 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.128493 | -6.81 |
| w26 | 5 | 0.015446 | -0.358 |
| w27 | 6 | -0.026062 | 0.026 |
| w28 | 12 | -0.036883 | -4.79 |
| w29 | 6 | 0.025171 | 1.168 |
| w30 | 7 | -0.132762 | -12.232 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.10918 | -5.818 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.001915 | 1.974 |
| w25 | 20 | 0.027734 | 3.516 |
| w26 | 0 | None | 0.0 |
| w27 | 26 | 0.080485 | 25.85 |
| w28 | 8 | -0.079364 | -7.706 |
| w29 | 18 | -0.001624 | 3.134 |
| w30 | 8 | -0.084933 | -9.26 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.179459 | -13.871 |
| w14 | 22 | 0.063291 | 14.234 |
| w15 | 13 | -0.014188 | -1.213 |
| w16 | 20 | 0.151239 | 41.359 |
| w17 | 15 | 0.190724 | 44.705 |
| w18 | 12 | 0.007298 | -4.349 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.079967 | -2.893 |
| w23 | 8 | 0.039188 | 0.209 |
| w24 | 8 | 0.256731 | 32.887 |
| w25 | 20 | 0.107627 | 4.995 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.055445 | -1.169 |
| w28 | 13 | 0.015461 | 0.829 |
| w29 | 1 | 0.078381 | 1.642 |
| w30 | 8 | 0.042432 | -1.763 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 24 | 0.0178 | -3.924 |
| w2 | 15 | 0.072623 | 18.322 |
| w3 | 17 | 0.084726 | 17.286 |
| w4 | 23 | -0.130118 | -19.905 |
| w5 | 25 | 0.006208 | 28.804 |
| w6 | 29 | 0.051743 | 25.887 |
| w7 | 9 | -0.231697 | -13.919 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.038006 | -0.813 |
| w11 | 25 | -0.029976 | 8.642 |
| w12 | 3 | -0.154408 | -8.434 |
| w13 | 2 | -0.149073 | -12.333 |
| w14 | 18 | 0.010105 | 5.267 |
| w15 | 26 | 0.024974 | 22.705 |
| w16 | 28 | -0.013727 | 9.14 |
| w17 | 4 | 0.042723 | 2.252 |
| w18 | 15 | -0.059344 | -5.957 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.062433 | -0.304 |
| w23 | 16 | -0.033106 | -9.477 |
| w24 | 9 | 0.095162 | 11.555 |
| w25 | 24 | 0.164036 | 28.313 |
| w26 | 14 | -0.111977 | -10.791 |
| w27 | 14 | 0.047235 | 12.17 |
| w28 | 15 | -0.206718 | -21.342 |
| w29 | 22 | 0.026092 | 0.285 |
| w30 | 9 | 0.054469 | 1.124 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 2660 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 2660 | 0.237 % |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 0 | - |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 848 | 0.115 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 1240 | 0.164 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 572 | 0.576 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 848 | 0.115 % |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 1240 | 0.164 % |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 0 | - |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 0 | - |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 0 | - |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 572 | 0.576 % |
