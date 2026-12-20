# Backtest of 133-03.b2.b1_agitated-crowd-sell-off-rebounds_1d

- Plan: `../../../../03_test_plan/n1217_tradesize_run/plans/133-03.b2.b1_agitated-crowd-sell-off-rebounds_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | 0.053007 | 8.919 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | 0.046411 | 1.966 |
| w15 | 0 | None | 0.0 |
| w16 | 11 | -0.119703 | -6.498 |
| w17 | 10 | 0.303417 | 24.622 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.047323 | -7.536 |
| w21 | 4 | 0.227949 | 3.814 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.204574 | -5.091 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.019587 | -7.733 |
| w26 | 3 | -0.080571 | -4.692 |
| w27 | 5 | -0.089911 | -10.59 |
| w28 | 2 | 0.039033 | -1.098 |
| w29 | 2 | -0.037724 | -0.964 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.043643 | 0.524 |
| w32 | 8 | 0.030827 | -1.846 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.012699 | 6.887 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.11274 | 4.111 |
| w26 | 8 | -0.037835 | -11.745 |
| w27 | 2 | 0.079455 | 0.106 |
| w28 | 9 | -0.01128 | -15.116 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.055906 | -10.455 |
| w31 | 10 | 0.018487 | 7.838 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.008845 | -0.252 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.027792 | -2.585 |
| w14 | 3 | 0.016078 | 7.274 |
| w15 | 14 | 0.099992 | 18.753 |
| w16 | 6 | 0.072699 | 7.57 |
| w17 | 15 | 0.297421 | 33.546 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.009053 | -2.973 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | 0.258506 | 21.52 |
| w26 | 1 | -0.085232 | -4.576 |
| w27 | 11 | -0.023947 | 11.951 |
| w28 | 19 | 0.108958 | 14.432 |
| w29 | 2 | -0.015935 | -1.095 |
| w30 | 3 | -0.03102 | -4.188 |
| w31 | 6 | -0.138809 | -13.889 |
| w32 | 2 | 0.046534 | 3.251 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.068232 | 3.101 |
| w26 | 11 | 0.050789 | -0.987 |
| w27 | 4 | 0.034827 | 5.602 |
| w28 | 3 | 0.175786 | 10.249 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.086003 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | 0.072511 | -1.903 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.102666 | -10.273 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.034527 | 0.429 |
| w25 | 11 | 0.077978 | 9.575 |
| w26 | 4 | 0.061538 | 2.883 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.087237 | -13.38 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.203936 | -0.312 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | 0.032297 | -2.69 |
| w21 | 0 | -0.021296 | 0.0 |
| w22 | 2 | -0.028392 | -4.329 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.003719 | -0.54 |
| w26 | 14 | -0.105323 | -7.009 |
| w27 | 6 | 0.033454 | 4.682 |
| w28 | 3 | 0.087145 | 0.432 |
| w29 | 1 | -0.184259 | -7.668 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.243621 | 3.511 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.020396 | 4.169 |
| w23 | 1 | -0.020165 | -0.674 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.192597 | -1.153 |
| w26 | 3 | -0.073929 | -11.744 |
| w27 | 2 | -0.017227 | -0.621 |
| w28 | 12 | -0.07973 | -9.851 |
| w29 | 2 | 0.076271 | 2.867 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.050163 | 0.998 |
| w25 | 16 | 0.069981 | -4.006 |
| w26 | 1 | -0.074076 | -1.998 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.121348 | 14.001 |
| w29 | 4 | 0.048256 | 8.703 |
| w30 | 4 | -0.049626 | -3.822 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.042425 | 1.377 |
| w14 | 3 | 0.03369 | -0.158 |
| w15 | 0 | 0.012067 | 0.0 |
| w16 | 16 | 0.09818 | 60.895 |
| w17 | 2 | 0.131403 | -0.401 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.017876 | 0.0 |
| w24 | 2 | -0.052371 | -4.3 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.032809 | 4.528 |
| w28 | 10 | 0.090688 | 32.642 |
| w29 | 6 | 0.11922 | 11.431 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.05369 | 10.391 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.088068 | 3.996 |
| w21 | 2 | 0.104092 | 4.321 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.138152 | 5.064 |
| w26 | 7 | 0.012139 | -19.305 |
| w27 | 10 | 0.072583 | 7.737 |
| w28 | 8 | 0.122917 | 10.353 |
| w29 | 7 | -0.032456 | -4.959 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 29 | 0.168973 | 40.373 |
| w26 | 3 | -0.048622 | -1.032 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.048709 | -10.002 |
| w29 | 7 | -0.122561 | -9.286 |
| w30 | 1 | -0.056934 | 2.365 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.042916 | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.077877 | 10.5 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.024535 | -1.327 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.001315 | -4.24 |
| w26 | 4 | -0.097355 | -6.039 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.088953 | -8.108 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.028675 | 5.055 |
| w31 | 6 | -0.082625 | -18.386 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22042 coin-days, 749 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 51 of 334 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 27.1 % | 149 | 31.0 | 40.1 | 325 | 0.378 % |
| choppy | 23.1 % | 198 | 22.0 | 25.7 | 137 | 0.230 % |
| falling | 49.8 % | 168 | 66.5 | 65.3 | 287 | 0.103 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 22 of 316 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.7 % | 177 | 60.0 | 61.9 | 0 | - |
| agitated | 32.0 % | 139 | 41.0 | 50.8 | 744 | 0.253 % |
| unknown | 18.2 % | 181 | 19.0 | 22.2 | 5 | -0.806 % |

**Regime**: false changes 52 of 576 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.9 % | 79 | 18.0 | 24.7 | 0 | - |
| rising agitated | 13.3 % | 87 | 27.0 | 33.6 | 322 | 0.398 % |
| choppy calm | 11.4 % | 118 | 19.0 | 21.3 | 0 | - |
| choppy agitated | 7.1 % | 80 | 19.0 | 19.5 | 136 | 0.230 % |
| falling calm | 29.5 % | 137 | 33.0 | 47.4 | 0 | - |
| falling agitated | 11.7 % | 75 | 32.0 | 34.4 | 286 | 0.099 % |
| unknown | 18.2 % | 181 | 19.0 | 22.2 | 5 | -0.806 % |
