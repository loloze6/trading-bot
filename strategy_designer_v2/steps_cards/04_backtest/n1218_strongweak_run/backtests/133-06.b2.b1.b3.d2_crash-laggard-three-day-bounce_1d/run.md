# Backtest of 133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce_1d

- Plan: `../../../../03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | 0.032193 | -3.207 |
| w2 | 8 | -0.253218 | -7.73 |
| w3 | 0 | None | 0.0 |
| w4 | 10 | 0.02726 | 17.095 |
| w5 | 15 | -0.021722 | 1.856 |
| w6 | 13 | 0.174998 | 11.622 |
| w7 | 7 | -0.043694 | -4.184 |
| w8 | 13 | 0.109742 | -5.423 |
| w9 | 12 | 0.06255 | -15.192 |
| w10 | 5 | 0.042874 | 4.295 |
| w11 | 17 | 0.110728 | 6.681 |
| w12 | 11 | -0.125536 | -7.269 |
| w13 | 14 | 0.005728 | -5.197 |
| w14 | 5 | 0.034923 | 6.299 |
| w15 | 14 | -0.063224 | -6.531 |
| w16 | 10 | -0.042649 | 2.609 |
| w17 | 5 | 0.237403 | 1.818 |
| w18 | 10 | 0.001092 | -1.182 |
| w19 | 5 | 0.064879 | -3.909 |
| w20 | 18 | 0.083202 | -1.477 |
| w21 | 4 | 0.097763 | 6.482 |
| w22 | 8 | 0.095096 | 9.466 |
| w23 | 5 | 0.024114 | 0.939 |
| w24 | 2 | -0.026028 | 0.164 |
| w25 | 8 | 0.035742 | 5.187 |
| w26 | 5 | -0.038108 | -6.159 |
| w27 | 4 | -0.142043 | 0.755 |
| w28 | 9 | -0.050032 | 8.325 |
| w29 | 3 | -0.007272 | 1.616 |
| w30 | 6 | -0.101263 | -0.948 |
| w31 | 2 | -0.046329 | -0.279 |
| w32 | 2 | 0.023081 | -12.78 |

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | 0.109525 | 2.256 |
| w11 | 17 | 0.180841 | 16.037 |
| w12 | 3 | 0.069767 | 1.332 |
| w13 | 15 | 0.195315 | 8.13 |
| w14 | 6 | 0.096264 | 2.536 |
| w15 | 14 | 0.083708 | -2.499 |
| w16 | 6 | 0.174681 | 12.018 |
| w17 | 7 | 0.064139 | 3.011 |
| w18 | 1 | -0.008163 | -0.734 |
| w19 | 5 | 0.087018 | -1.139 |
| w20 | 14 | 0.088524 | -7.383 |
| w21 | 5 | 0.059307 | -2.801 |
| w22 | 4 | 0.123671 | 8.325 |
| w23 | 2 | 0.017786 | -8.18 |
| w24 | 2 | 0.105961 | 9.051 |
| w25 | 11 | 0.125877 | -10.88 |
| w26 | 10 | 0.095106 | 0.926 |
| w27 | 4 | 0.114452 | 0.049 |
| w28 | 14 | 0.059651 | -0.952 |
| w29 | 8 | 0.037712 | 7.137 |
| w30 | 5 | 0.140855 | 0.405 |
| w31 | 3 | -0.095268 | -4.508 |
| w32 | 4 | -0.218759 | -29.13 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 14 | -0.016902 | 0.316 |
| w6 | 16 | 0.247338 | 20.038 |
| w7 | 18 | 0.146907 | -2.291 |
| w8 | 18 | 0.195359 | 2.951 |
| w9 | 18 | 0.002071 | -18.974 |
| w10 | 4 | 0.005848 | -1.978 |
| w11 | 10 | 0.004244 | 11.96 |
| w12 | 5 | 0.07033 | 3.94 |
| w13 | 14 | 0.135741 | 7.795 |
| w14 | 6 | 0.106031 | 5.389 |
| w15 | 4 | 0.179527 | 4.421 |
| w16 | 8 | 0.014516 | 4.171 |
| w17 | 15 | 0.467695 | 1.117 |
| w18 | 7 | 0.052525 | 2.65 |
| w19 | 7 | 0.030763 | -7.658 |
| w20 | 8 | -0.079238 | -14.619 |
| w21 | 4 | 0.122433 | 6.492 |
| w22 | 2 | 0.064812 | 4.042 |
| w23 | 1 | 0.073958 | 6.608 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.130744 | -1.072 |
| w26 | 2 | 0.038746 | 3.226 |
| w27 | 2 | 0.044627 | 10.874 |
| w28 | 1 | -0.206652 | -0.117 |
| w29 | 1 | -0.047883 | 2.382 |
| w30 | 2 | -0.058354 | -0.126 |
| w31 | 4 | 0.189707 | 6.817 |
| w32 | 1 | -0.113287 | 1.286 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | -0.056367 | -14.905 |
| w20 | 17 | -0.045229 | -1.721 |
| w21 | 11 | 0.10848 | -4.269 |
| w22 | 10 | 0.001842 | 8.61 |
| w23 | 3 | 0.029585 | 1.576 |
| w24 | 2 | 0.188907 | 6.958 |
| w25 | 9 | 0.02406 | -8.288 |
| w26 | 9 | 0.011058 | 3.372 |
| w27 | 7 | -0.016069 | 0.272 |
| w28 | 14 | -0.087677 | -5.645 |
| w29 | 13 | 0.01991 | 15.439 |
| w30 | 11 | -0.048979 | -0.068 |
| w31 | 5 | -0.031378 | -5.744 |
| w32 | 1 | -0.087994 | 0.024 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 31 | 0.253955 | 10.47 |
| w18 | 14 | -0.030223 | -5.374 |
| w19 | 12 | -0.006114 | -11.172 |
| w20 | 22 | -0.034757 | -5.175 |
| w21 | 8 | 0.071694 | -12.394 |
| w22 | 10 | 0.108989 | 4.283 |
| w23 | 4 | 0.115174 | 5.105 |
| w24 | 4 | 0.253552 | 17.871 |
| w25 | 14 | 0.160391 | 6.5 |
| w26 | 9 | -0.050123 | -5.274 |
| w27 | 8 | -0.102066 | 0.566 |
| w28 | 17 | -0.076646 | -7.781 |
| w29 | 11 | 0.025447 | 5.069 |
| w30 | 6 | -0.052289 | -6.5 |
| w31 | 3 | 0.220527 | -0.495 |
| w32 | 3 | -0.094907 | -13.932 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | 0.007588 | 1.268 |
| w15 | 7 | 0.112472 | 4.388 |
| w16 | 8 | 0.402595 | 34.452 |
| w17 | 14 | 0.233167 | 19.262 |
| w18 | 3 | 0.01766 | -0.217 |
| w19 | 6 | 0.07403 | 2.108 |
| w20 | 13 | -0.054366 | -0.13 |
| w21 | 6 | -0.159656 | -2.512 |
| w22 | 4 | 0.00263 | 0.631 |
| w23 | 4 | 0.163897 | 7.529 |
| w24 | 4 | 0.115665 | 10.384 |
| w25 | 15 | 0.146061 | 4.366 |
| w26 | 10 | -0.005816 | 3.542 |
| w27 | 8 | -0.068356 | 11.935 |
| w28 | 15 | 0.024314 | 1.951 |
| w29 | 13 | 0.03044 | 9.093 |
| w30 | 5 | -0.041123 | 6.802 |
| w31 | 3 | -0.009757 | -2.494 |
| w32 | 2 | -0.040854 | -17.003 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 8 | 0.103528 | 10.461 |
| w16 | 10 | -0.043927 | -1.852 |
| w17 | 9 | 0.322739 | 7.684 |
| w18 | 4 | 0.061886 | -3.272 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.174433 | 11.909 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.346457 | 7.16 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.01681 | 2.586 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.063911 | -5.658 |
| w22 | 7 | 0.086049 | 2.306 |
| w23 | 2 | 0.007071 | -2.16 |
| w24 | 4 | 0.30954 | 10.196 |
| w25 | 7 | -0.053566 | -8.681 |
| w26 | 7 | 0.012828 | -2.759 |
| w27 | 8 | -0.072122 | -2.218 |
| w28 | 16 | -0.057311 | -2.878 |
| w29 | 12 | -0.009527 | 1.089 |
| w30 | 12 | -0.01654 | 12.401 |
| w31 | 5 | 0.12895 | -1.72 |
| w32 | 2 | -0.118142 | -7.661 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 8 | -0.004352 | -1.184 |
| w13 | 14 | 0.076697 | 3.848 |
| w14 | 7 | 0.280295 | 33.099 |
| w15 | 8 | 0.093053 | -0.687 |
| w16 | 13 | 0.091919 | 7.559 |
| w17 | 28 | 0.217602 | 6.404 |
| w18 | 17 | -0.030243 | 13.546 |
| w19 | 13 | 0.294805 | 3.276 |
| w20 | 20 | 0.111137 | -12.394 |
| w21 | 9 | 0.320895 | 11.272 |
| w22 | 6 | 0.056921 | 0.125 |
| w23 | 4 | 0.119639 | -1.491 |
| w24 | 3 | 0.407145 | 22.328 |
| w25 | 7 | 0.0355 | -5.121 |
| w26 | 6 | -0.130876 | -14.842 |
| w27 | 7 | -0.13875 | -1.125 |
| w28 | 5 | 0.004728 | -2.708 |
| w29 | 4 | -0.074263 | -0.561 |
| w30 | 5 | 0.0335 | 19.932 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 9 | -0.033616 | 0.552 |
| w17 | 28 | 0.164728 | 4.277 |
| w18 | 17 | -0.035367 | 20.615 |
| w19 | 10 | -0.062476 | -8.653 |
| w20 | 14 | 0.112587 | -14.733 |
| w21 | 3 | 0.021564 | -5.162 |
| w22 | 5 | -0.027787 | -0.203 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.192504 | 15.965 |
| w25 | 11 | 0.05386 | -15.804 |
| w26 | 7 | 0.077106 | 15.956 |
| w27 | 5 | -0.061634 | 1.023 |
| w28 | 9 | 0.005915 | -3.462 |
| w29 | 9 | -0.01259 | 4.116 |
| w30 | 10 | -0.035343 | 11.88 |
| w31 | 2 | -0.07029 | -6.049 |
| w32 | 4 | -0.073537 | -8.907 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.091324 | 10.138 |
| w18 | 14 | 0.083613 | -1.924 |
| w19 | 9 | -0.003124 | -16.025 |
| w20 | 15 | -0.054494 | -6.053 |
| w21 | 9 | -0.117307 | -15.487 |
| w22 | 10 | 0.032246 | 7.485 |
| w23 | 6 | 0.065123 | 2.976 |
| w24 | 3 | 0.11291 | 14.504 |
| w25 | 15 | 0.080958 | 6.338 |
| w26 | 7 | 0.013229 | -3.182 |
| w27 | 7 | -0.07375 | 4.554 |
| w28 | 11 | -0.137177 | -5.125 |
| w29 | 12 | 0.055424 | 9.959 |
| w30 | 6 | -0.071635 | 29.897 |
| w31 | 5 | 0.133498 | -0.084 |
| w32 | 4 | -0.005364 | -8.309 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 7 | -0.026074 | 0.712 |
| w7 | 18 | 0.026064 | 1.349 |
| w8 | 20 | 0.16716 | -7.596 |
| w9 | 8 | 0.197954 | 5.718 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.000368 | -1.36 |
| w12 | 1 | 0.199959 | 8.703 |
| w13 | 7 | -0.054082 | -2.023 |
| w14 | 1 | -0.072575 | 0.231 |
| w15 | 13 | 0.180442 | 5.319 |
| w16 | 8 | 0.035526 | 10.394 |
| w17 | 11 | 0.190992 | 6.062 |
| w18 | 4 | -0.039757 | -0.269 |
| w19 | 5 | 0.036398 | -1.081 |
| w21 | 5 | 0.284914 | 4.599 |
| w22 | 2 | -0.028523 | -1.654 |
| w23 | 2 | -0.005544 | 2.431 |
| w24 | 2 | -0.004608 | 1.213 |
| w25 | 5 | 0.194737 | 11.291 |
| w26 | 4 | 0.094483 | 3.92 |
| w27 | 3 | -0.076351 | -0.827 |
| w28 | 9 | 0.063589 | 3.995 |
| w29 | 5 | -0.009049 | 1.564 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.507279 | 17.837 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29460 coin-days, 3125 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 440 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.1 % | 190 | 35.5 | 46.7 | 1048 | 0.186 % |
| choppy | 22.8 % | 263 | 22.0 | 25.5 | 730 | 0.393 % |
| falling | 44.0 % | 217 | 58.0 | 59.8 | 1207 | -0.030 % |
| unknown | 3.1 % | 12 | 85.0 | 76.0 | 140 | 0.030 % |

**Agitation**: false changes 32 of 388 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 209 | 64.0 | 61.4 | 958 | 0.028 % |
| agitated | 27.7 % | 166 | 40.0 | 49.1 | 974 | 0.119 % |
| unknown | 28.8 % | 255 | 19.0 | 33.3 | 1193 | 0.258 % |

**Regime**: false changes 69 of 696 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.5 % | 95 | 20.0 | 26.5 | 181 | 0.244 % |
| rising agitated | 13.0 % | 101 | 27.0 | 37.8 | 504 | 0.016 % |
| choppy calm | 10.9 % | 148 | 19.0 | 21.8 | 244 | 0.682 % |
| choppy agitated | 5.8 % | 88 | 19.0 | 19.3 | 189 | 0.079 % |
| falling calm | 24.0 % | 166 | 28.0 | 42.7 | 533 | -0.345 % |
| falling agitated | 8.9 % | 85 | 28.0 | 31.0 | 281 | 0.331 % |
| unknown | 28.8 % | 255 | 19.0 | 33.3 | 1193 | 0.258 % |
