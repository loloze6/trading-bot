# Backtest of 133-01.c1.d1.b2_lag-on-market-down-days_1d

- Plan: `../../../../03_test_plan/n1217_market_run/plans/133-01.c1.d1.b2_lag-on-market-down-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.108374 | 3.998 |
| w11 | 18 | 0.102981 | 5.613 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | -0.081336 | -5.302 |
| w14 | 4 | -0.071444 | -1.984 |
| w15 | 4 | -0.17185 | -15.644 |
| w16 | 21 | 0.112009 | 23.113 |
| w17 | 6 | 0.030813 | 0.982 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.137287 | -7.661 |
| w23 | 12 | -0.144875 | -6.39 |
| w24 | 15 | 0.048146 | 1.492 |
| w25 | 17 | 0.090377 | 3.972 |
| w26 | 10 | 0.086091 | 2.484 |
| w27 | 5 | 0.103756 | 3.76 |
| w28 | 3 | 0.067688 | 2.051 |
| w29 | 6 | -0.029175 | -2.02 |
| w30 | 8 | 0.022844 | 0.321 |
| w31 | 3 | -0.074635 | -3.111 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | -0.059678 | -6.649 |
| w14 | 7 | 0.242032 | 25.877 |
| w15 | 27 | 0.094072 | 4.768 |
| w16 | 22 | 0.063511 | 11.829 |
| w17 | 6 | 0.235232 | 18.902 |
| w18 | 22 | 0.065936 | 7.005 |
| w19 | 5 | 0.089797 | 3.449 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.154697 | 12.209 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.181527 | 15.85 |
| w25 | 16 | -0.106374 | -15.382 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.020894 | -0.764 |
| w28 | 6 | -0.023724 | -1.887 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 18 | 0.096237 | 18.8 |
| w7 | 11 | -0.047682 | -1.933 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | -0.003287 | -2.264 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.018921 | 2.288 |
| w14 | 20 | 0.049123 | 7.841 |
| w15 | 13 | -0.052791 | -6.532 |
| w16 | 17 | 0.063442 | 15.471 |
| w17 | 8 | 0.071361 | 3.615 |
| w18 | 9 | -0.016128 | -0.874 |
| w19 | 4 | -0.180403 | -3.878 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.272534 | -9.352 |
| w26 | 7 | -0.164263 | -7.928 |
| w27 | 14 | -0.042897 | -3.016 |
| w28 | 8 | -0.042907 | -1.772 |
| w29 | 1 | -0.052908 | -1.532 |
| w30 | 23 | 0.136783 | 25.855 |
| w31 | 13 | -0.071441 | -6.009 |
| w32 | 14 | -0.113824 | -5.426 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.117786 | 5.953 |
| w18 | 17 | 0.061116 | 6.061 |
| w19 | 11 | -0.231865 | -10.938 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.078737 | -5.727 |
| w23 | 4 | 0.030473 | -0.239 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.120637 | 7.72 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.008753 | 2.163 |
| w28 | 13 | -0.130838 | -9.477 |
| w29 | 16 | 0.013563 | 0.03 |
| w30 | 6 | -0.119447 | -9.365 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.004469 | -0.341 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.003758 | 0.096 |
| w23 | 0 | 0.000242 | 0.0 |
| w24 | 8 | 0.030787 | 3.184 |
| w25 | 31 | -0.003463 | -2.898 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.147262 | -5.267 |
| w28 | 8 | -0.090358 | -5.121 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | 0.171485 | 4.442 |
| w16 | 12 | 0.060565 | 17.692 |
| w17 | 21 | 0.05374 | 1.673 |
| w18 | 1 | 0.018279 | 0.067 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | -0.071363 | -2.024 |
| w22 | 6 | -0.043309 | -1.73 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.106035 | 4.822 |
| w25 | 29 | 0.032116 | 5.292 |
| w26 | 17 | 0.040723 | 0.474 |
| w27 | 4 | 0.041899 | 4.392 |
| w28 | 14 | 0.032646 | -0.8 |
| w29 | 0 | 0.013441 | 0.0 |
| w30 | 12 | -0.12168 | -12.49 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.118863 | -7.972 |
| w23 | 2 | -0.063565 | -0.878 |
| w24 | 7 | -0.053774 | -0.503 |
| w25 | 37 | 0.116801 | 10.496 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.02645 | 0.247 |
| w28 | 7 | -0.04966 | -3.709 |
| w29 | 2 | 0.018055 | 0.317 |
| w30 | 7 | 0.044637 | 1.217 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.093315 | 0.0 |
| w2 | 8 | -0.178971 | -16.828 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | 0.077023 | 3.56 |
| w5 | 16 | -0.064856 | 0.599 |
| w6 | 31 | 0.035503 | 10.46 |
| w7 | 14 | -0.087898 | -4.643 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | -0.025736 | 0.402 |
| w11 | 23 | -0.066795 | -6.01 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.006064 | 0.736 |
| w14 | 4 | 0.020967 | 0.409 |
| w15 | 13 | 0.003936 | 2.157 |
| w16 | 20 | 0.03202 | 6.707 |
| w17 | 5 | 0.110103 | 5.487 |
| w18 | 7 | -0.020302 | -2.807 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.153235 | -4.921 |
| w22 | 15 | -0.06442 | -5.54 |
| w23 | 4 | -0.066237 | -4.56 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.038247 | 2.028 |
| w26 | 3 | -0.037397 | -0.702 |
| w27 | 6 | -0.130898 | -5.943 |
| w28 | 8 | -0.070197 | -4.595 |
| w29 | 5 | -0.181451 | -3.876 |
| w30 | 3 | 0.000882 | -0.577 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.081983 | 4.019 |
| w18 | 15 | 0.030708 | -0.245 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.14071 | -4.125 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.143133 | 13.389 |
| w25 | 25 | 0.056306 | 0.612 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.025811 | -1.28 |
| w28 | 8 | -0.055494 | -3.798 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 17 | 0.051785 | 11.221 |
| w17 | 6 | 0.391575 | 10.534 |
| w18 | 14 | 0.152499 | 15.937 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | 0.021933 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.010706 | -0.054 |
| w23 | 11 | -0.141433 | -8.608 |
| w24 | 5 | 0.069299 | 3.715 |
| w25 | 6 | 0.198946 | 4.289 |
| w26 | 3 | -0.21358 | -5.852 |
| w27 | 7 | -0.04334 | -1.22 |
| w28 | 5 | -0.030688 | -0.534 |
| w29 | 6 | -0.083762 | -1.493 |
| w30 | 3 | 0.288248 | 9.017 |
| w31 | 0 | 0.000136 | 0.0 |
| w32 | 3 | -0.298937 | -9.141 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | 0.117152 | 16.458 |
| w23 | 4 | -0.024503 | -1.497 |
| w24 | 12 | 0.184276 | 16.966 |
| w25 | 17 | -0.212014 | -24.114 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.083704 | -4.111 |
| w28 | 15 | -0.05918 | -8.204 |
| w29 | 1 | 0.007299 | 0.282 |
| w30 | 11 | 0.048493 | -0.674 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.035671 | 3.913 |
| w14 | 25 | 0.105237 | 19.805 |
| w15 | 20 | 0.045966 | 5.918 |
| w16 | 13 | 0.095956 | 12.52 |
| w17 | 13 | 0.019018 | 4.332 |
| w18 | 15 | 0.008707 | -1.795 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.023707 | -0.578 |
| w23 | 6 | 0.122195 | 7.548 |
| w24 | 9 | 0.121761 | 8.217 |
| w25 | 26 | 0.245117 | 21.561 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.03988 | 1.747 |
| w28 | 11 | 0.005219 | 1.16 |
| w29 | 1 | 0.01817 | 0.201 |
| w30 | 12 | -0.142152 | -16.671 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28001 coin-days, 1593 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 431 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.8 % | 190 | 31.0 | 42.4 | 1593 | 0.144 % |
| choppy | 23.5 % | 257 | 22.0 | 25.6 | 0 | - |
| falling | 47.8 % | 214 | 62.0 | 62.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 377 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.3 % | 205 | 60.0 | 61.9 | 347 | -0.021 % |
| agitated | 30.0 % | 163 | 44.0 | 51.6 | 792 | 0.098 % |
| unknown | 24.6 % | 239 | 19.0 | 28.8 | 454 | 0.351 % |

**Regime**: false changes 61 of 682 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.8 % | 90 | 18.0 | 24.4 | 347 | -0.021 % |
| rising agitated | 13.2 % | 102 | 27.0 | 36.1 | 792 | 0.098 % |
| choppy calm | 11.0 % | 141 | 19.0 | 21.9 | 0 | - |
| choppy agitated | 6.3 % | 88 | 19.0 | 20.1 | 0 | - |
| falling calm | 26.5 % | 162 | 30.5 | 45.8 | 0 | - |
| falling agitated | 10.6 % | 90 | 31.0 | 32.9 | 0 | - |
| unknown | 24.6 % | 239 | 19.0 | 28.8 | 454 | 0.351 % |
