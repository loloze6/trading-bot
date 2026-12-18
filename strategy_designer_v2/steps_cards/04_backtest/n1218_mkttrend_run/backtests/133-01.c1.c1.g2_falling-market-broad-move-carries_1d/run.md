# Backtest of 133-01.c1.c1.g2_falling-market-broad-move-carries_1d

- Plan: `../../../../03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.g2_falling-market-broad-move-carries_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 49 | -0.031976 | -9.871 |
| w9 | 63 | 0.283497 | 30.191 |
| w10 | 45 | 0.080541 | 48.977 |
| w11 | 0 | None | 0.0 |
| w12 | 43 | -0.077862 | 13.467 |
| w13 | 36 | -0.038045 | 2.792 |
| w14 | 39 | -0.051464 | 22.27 |
| w15 | 15 | 0.034954 | 1.705 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.035961 | 13.335 |
| w18 | 35 | -0.056048 | -7.586 |
| w19 | 65 | 0.1145 | -13.376 |
| w20 | 67 | -0.03179 | -6.791 |
| w21 | 66 | -0.139905 | -45.617 |
| w22 | 8 | 0.182482 | 30.447 |
| w23 | 14 | 0.050854 | 49.345 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.030115 | -5.233 |
| w27 | 42 | 0.040077 | -35.741 |
| w28 | 25 | -0.111615 | -6.966 |
| w29 | 5 | -0.009558 | 2.304 |
| w30 | 0 | None | 0.0 |
| w31 | 24 | -0.097786 | -11.283 |
| w32 | 62 | 0.194706 | 37.311 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.037789 | 6.474 |
| w16 | 0 | None | 0.0 |
| w17 | 23 | -0.053069 | 2.068 |
| w18 | 0 | None | 0.0 |
| w19 | 46 | 0.01656 | -4.583 |
| w20 | 65 | -0.042492 | -16.631 |
| w21 | 45 | -0.035715 | -17.914 |
| w22 | 45 | 0.00247 | -9.078 |
| w23 | 65 | 0.03591 | 43.932 |
| w24 | 40 | 0.023217 | -11.561 |
| w25 | 0 | None | 0.0 |
| w26 | 54 | 0.042064 | 24.694 |
| w27 | 42 | 0.011517 | -35.464 |
| w28 | 20 | 0.003426 | -8.959 |
| w29 | 50 | 0.016421 | -13.013 |
| w30 | 39 | -0.025593 | -14.127 |
| w31 | 63 | -0.05367 | -12.626 |
| w32 | 35 | 0.199878 | -6.111 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 3 | 0.030552 | 1.865 |
| w8 | 55 | -0.034449 | -26.294 |
| w9 | 67 | 0.111121 | 8.633 |
| w10 | 45 | -0.060084 | 19.341 |
| w11 | 0 | None | 0.0 |
| w12 | 43 | -0.07358 | 9.891 |
| w13 | 18 | 0.075893 | -10.322 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.030115 | -3.632 |
| w18 | 23 | -0.082722 | 10.023 |
| w19 | 39 | 0.054657 | 6.281 |
| w20 | 38 | -0.056134 | -2.798 |
| w21 | 53 | 0.026836 | -40.753 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.283333 | 30.786 |
| w24 | 23 | -0.052404 | -16.604 |
| w25 | 38 | -0.006341 | -28.885 |
| w26 | 14 | 0.00661 | -0.269 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | -0.110964 | -0.925 |
| w32 | 29 | -0.027139 | -4.776 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 43 | -0.019826 | -24.802 |
| w19 | 56 | 0.210197 | 6.292 |
| w20 | 66 | -0.025311 | 0.007 |
| w21 | 45 | -0.005967 | -0.246 |
| w22 | 11 | 0.222354 | 41.691 |
| w23 | 28 | -0.016779 | 48.154 |
| w24 | 20 | 0.105964 | -12.856 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | -0.004285 | 13.652 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | -0.023038 | -0.075 |
| w29 | 7 | 0.167167 | 13.445 |
| w30 | 32 | -0.078523 | -25.06 |
| w31 | 63 | -0.05189 | -15.718 |
| w32 | 59 | 0.027787 | 12.706 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 48 | 0.027011 | -16.731 |
| w19 | 65 | 0.234429 | 25.913 |
| w20 | 62 | 0.083384 | -3.681 |
| w21 | 59 | 0.050504 | -26.533 |
| w22 | 15 | 0.138434 | 10.645 |
| w23 | 53 | 0.047099 | 35.1 |
| w24 | 40 | 0.04564 | -12.399 |
| w25 | 0 | None | 0.0 |
| w26 | 60 | 0.022488 | 30.906 |
| w27 | 43 | 0.04781 | -41.204 |
| w28 | 36 | -0.074381 | -22.243 |
| w29 | 79 | -0.099554 | -26.132 |
| w30 | 56 | -0.066989 | -0.192 |
| w31 | 65 | -0.049124 | -11.941 |
| w32 | 49 | 0.18718 | 29.121 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 20 | -0.038021 | -15.272 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.182179 | 1.667 |
| w19 | 68 | 0.081288 | 4.298 |
| w20 | 61 | 0.005468 | 19.948 |
| w21 | 29 | 0.038844 | 54.306 |
| w22 | 6 | 0.013031 | 9.469 |
| w23 | 44 | -0.039791 | 2.932 |
| w24 | 33 | 0.110655 | 22.66 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.078027 | 5.937 |
| w27 | 29 | 0.03483 | -4.278 |
| w28 | 20 | -0.034614 | -0.912 |
| w29 | 54 | 0.063921 | 10.647 |
| w30 | 32 | -0.020987 | -15.54 |
| w31 | 64 | -0.08522 | -6.939 |
| w32 | 60 | 0.130604 | 7.04 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.114414 | 12.412 |
| w23 | 18 | -0.002937 | -1.24 |
| w24 | 32 | 0.034285 | -17.838 |
| w25 | 1 | None | -0.092 |
| w26 | 65 | -0.042952 | 18.641 |
| w27 | 51 | 0.054132 | -38.371 |
| w28 | 21 | -0.035311 | -2.125 |
| w29 | 51 | 0.084363 | -4.95 |
| w30 | 33 | -0.028279 | -8.228 |
| w31 | 62 | -0.070061 | 3.755 |
| w32 | 40 | 0.190077 | 30.925 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 19 | 0.050865 | 10.409 |
| w8 | 57 | -0.019999 | -25.011 |
| w9 | 67 | 0.128795 | 26.216 |
| w10 | 61 | -0.011047 | 33.496 |
| w11 | 17 | 0.068708 | 18.981 |
| w12 | 61 | 0.029277 | 14.854 |
| w13 | 22 | 0.160758 | 30.229 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 24 | 0.035341 | 3.559 |
| w18 | 12 | 0.06852 | 0.744 |
| w19 | 25 | 0.109065 | -7.586 |
| w20 | 56 | -0.052823 | -10.706 |
| w21 | 65 | -0.070687 | -46.901 |
| w22 | 65 | -0.127813 | -1.312 |
| w23 | 68 | 0.047094 | 54.927 |
| w24 | 42 | 0.072809 | 6.35 |
| w25 | 26 | 0.067335 | 15.068 |
| w26 | 21 | 0.06859 | 23.41 |
| w27 | 0 | None | 0.0 |
| w28 | 34 | -0.104735 | -44.554 |
| w29 | 11 | 0.02017 | 7.899 |
| w30 | 0 | None | 0.0 |
| w31 | 18 | 0.020755 | 0.56 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 32 | -0.021993 | -22.77 |
| w19 | 67 | 0.073979 | -11.167 |
| w20 | 67 | -0.033086 | -25.844 |
| w21 | 55 | 0.036983 | -36.129 |
| w22 | 14 | 0.036617 | 3.06 |
| w23 | 21 | 0.232504 | 21.788 |
| w24 | 39 | 0.075453 | -6.606 |
| w25 | 0 | None | 0.0 |
| w26 | 34 | 0.110964 | 5.607 |
| w27 | 43 | 0.101437 | -30.683 |
| w28 | 40 | -0.032925 | -18.959 |
| w29 | 77 | -0.068907 | -14.527 |
| w30 | 47 | -0.065939 | -25.194 |
| w31 | 66 | -0.046242 | -9.611 |
| w32 | 60 | 0.211746 | 36.701 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.020844 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 32 | 0.109987 | 21.818 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.096042 | 9.492 |
| w8 | 55 | -0.038905 | -16.259 |
| w9 | 65 | 0.051515 | -6.101 |
| w10 | 27 | 0.007273 | -10.424 |
| w11 | 0 | None | 0.0 |
| w12 | 62 | 0.008858 | 15.33 |
| w13 | 45 | 0.036296 | 10.499 |
| w14 | 39 | -0.092444 | 24.17 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 41 | -0.036912 | -2.783 |
| w18 | 16 | 0.059206 | -7.465 |
| w19 | 66 | 0.16934 | -7.902 |
| w20 | 65 | -0.111775 | -1.211 |
| w21 | 32 | -0.060191 | 3.476 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.070885 | -0.031 |
| w24 | 59 | 0.006992 | -1.495 |
| w25 | 14 | -0.024067 | -7.086 |
| w26 | 41 | 0.11007 | 28.809 |
| w27 | 30 | 0.066077 | -7.601 |
| w28 | 15 | -0.00609 | 0.322 |
| w29 | 34 | -0.026194 | 9.178 |
| w30 | 19 | -0.091109 | -6.619 |
| w31 | 68 | -0.110012 | -8.78 |
| w32 | 58 | 0.165031 | 24.041 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.076037 | -1.219 |
| w18 | 0 | None | 0.0 |
| w19 | 66 | 0.209065 | 29.979 |
| w20 | 7 | 0.125914 | -21.681 |
| w21 | 59 | -0.041726 | -40.335 |
| w22 | 11 | 0.114479 | 22.03 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 26 | 0.059665 | -4.314 |
| w31 | 29 | 0.062794 | 8.773 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 13 | -0.003095 | 4.599 |
| w8 | 71 | 0.007077 | 4.329 |
| w9 | 68 | 0.127803 | 8.645 |
| w10 | 50 | 0.011714 | 30.433 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | -0.213154 | -5.327 |
| w13 | 39 | 0.009202 | -16.525 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 36 | -0.052466 | -5.924 |
| w18 | 0 | None | 0.0 |
| w19 | 55 | 0.071433 | -20.399 |
| w20 | 68 | 0.020125 | 20.954 |
| w21 | 61 | -0.011888 | -45.612 |
| w22 | 9 | 0.148727 | 38.758 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.082456 | -8.462 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.052703 | 2.579 |
| w28 | 5 | 0.118926 | 0.502 |
| w29 | 0 | None | 0.0 |
| w30 | 26 | -0.125152 | -19.074 |
| w31 | 65 | -0.08037 | 6.402 |
| w32 | 57 | 0.008597 | 9.209 |


## The regime (common/regime.md, A regime's measures)

30674 coin-days, 13350 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 71 of 468 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.6 % | 211 | 35.0 | 48.9 | 0 | - |
| choppy | 23.3 % | 284 | 22.0 | 25.2 | 296 | 0.193 % |
| falling | 43.1 % | 225 | 48.0 | 58.7 | 13054 | 0.014 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 432 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.4 % | 227 | 60.0 | 60.0 | 7317 | 0.074 % |
| agitated | 31.7 % | 186 | 44.5 | 52.3 | 3141 | -0.048 % |
| unknown | 23.9 % | 271 | 19.0 | 27.1 | 2892 | -0.053 % |

**Regime**: false changes 75 of 773 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.3 % | 110 | 19.5 | 28.7 | 0 | - |
| rising agitated | 14.8 % | 118 | 26.5 | 38.3 | 0 | - |
| choppy calm | 10.5 % | 153 | 19.0 | 21.1 | 175 | 0.475 % |
| choppy agitated | 6.8 % | 111 | 19.0 | 18.7 | 63 | -0.354 % |
| falling calm | 23.6 % | 164 | 30.0 | 44.1 | 7142 | 0.064 % |
| falling agitated | 10.2 % | 98 | 30.5 | 31.8 | 3078 | -0.042 % |
| unknown | 23.9 % | 271 | 19.0 | 27.1 | 2892 | -0.053 % |
