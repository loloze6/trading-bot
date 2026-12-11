# Backtest of 127-03_early-rise-volume-spell-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/127-03_early-rise-volume-spell-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 14 | -0.204469 | -20.518 |
| w3 | 0 | None | 0.0 |
| w4 | 2 | -0.029016 | -0.217 |
| w5 | 29 | -0.051503 | 14.354 |
| w6 | 20 | 0.014822 | 8.537 |
| w7 | 14 | 0.073027 | 3.059 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.032281 | 3.72 |
| w11 | 30 | 0.005126 | 4.986 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.041785 | 3.377 |
| w14 | 7 | -0.023834 | -1.219 |
| w15 | 17 | 0.122388 | 29.924 |
| w16 | 24 | -0.0965 | 1.296 |
| w17 | 8 | -0.052396 | -3.233 |
| w18 | 7 | -0.072716 | -10.753 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.015465 | 1.447 |
| w23 | 3 | -0.029037 | -5.457 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.062859 | -7.426 |
| w26 | 2 | -0.05411 | -1.486 |
| w27 | 7 | -0.106579 | 6.804 |
| w28 | 19 | -0.152549 | -13.813 |
| w29 | 7 | -0.033964 | -3.524 |
| w30 | 8 | 0.017672 | 0.382 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 24 | -0.085643 | 5.206 |
| w17 | 6 | -0.031928 | -3.972 |
| w18 | 12 | -0.060135 | -5.669 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.10009 | 12.552 |
| w25 | 11 | 0.126576 | 10.646 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.033263 | 0.276 |
| w28 | 11 | 0.082988 | 2.373 |
| w29 | 4 | -0.094477 | -4.615 |
| w30 | 3 | 0.054714 | -0.721 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 18 | 0.058504 | 23.902 |
| w7 | 2 | -0.090451 | -6.486 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.102566 | -9.576 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.030036 | -0.848 |
| w14 | 38 | -0.0726 | 6.172 |
| w15 | 9 | -0.092512 | -10.327 |
| w16 | 20 | -0.215492 | -6.991 |
| w17 | 8 | -0.133662 | -15.034 |
| w18 | 8 | 0.061718 | 17.675 |
| w19 | 1 | -0.068884 | -1.083 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.148407 | -8.122 |
| w25 | 2 | -0.180965 | 1.695 |
| w26 | 6 | 0.166707 | 11.137 |
| w27 | 23 | 0.049952 | 18.414 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | 0.223466 | 127.598 |
| w31 | 8 | -0.048165 | -2.456 |
| w32 | 15 | -0.149799 | -4.618 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.118625 | -8.835 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.157459 | -8.12 |
| w25 | 12 | 0.044174 | 3.549 |
| w26 | 0 | None | 0.0 |
| w27 | 25 | 0.021473 | 33.146 |
| w28 | 11 | -0.072038 | -9.739 |
| w29 | 20 | -0.163128 | -12.905 |
| w30 | 4 | -0.002983 | 1.335 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.075982 | 1.43 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.144704 | 23.169 |
| w25 | 9 | 0.10724 | 8.259 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.021252 | 3.737 |
| w28 | 3 | -0.04505 | -3.067 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 11 | 0.14659 | 10.58 |
| w16 | 21 | 0.005882 | 66.213 |
| w17 | 12 | 0.065433 | 9.16 |
| w18 | 1 | -0.005612 | -0.46 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.018597 | -0.529 |
| w22 | 7 | -0.069001 | -5.774 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.055561 | -0.154 |
| w25 | 25 | 0.114783 | 46.225 |
| w26 | 5 | 0.011106 | -1.317 |
| w27 | 6 | 0.288423 | 43.603 |
| w28 | 8 | -0.072852 | -4.906 |
| w29 | 2 | -0.001365 | -0.795 |
| w30 | 10 | -0.246969 | -11.594 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.061237 | 2.206 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.022926 | -0.363 |
| w14 | 5 | -0.089321 | -3.87 |
| w15 | 8 | 0.042498 | 3.168 |
| w16 | 22 | -0.0715 | 11.563 |
| w17 | 7 | -0.10392 | 0.477 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.021107 | -8.353 |
| w23 | 6 | -0.048146 | -3.722 |
| w24 | 27 | -0.021184 | -0.483 |
| w25 | 20 | 0.108002 | 27.968 |
| w26 | 5 | 0.008585 | -3.733 |
| w27 | 7 | 0.006454 | 3.104 |
| w28 | 4 | -0.086957 | -9.592 |
| w29 | 16 | -0.021518 | 6.107 |
| w30 | 21 | -0.097766 | -12.476 |
| w31 | 10 | -0.008814 | -2.987 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 24 | 0.000912 | 10.144 |
| w7 | 14 | -0.034234 | -6.194 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 16 | -0.110117 | -15.032 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.029679 | -3.338 |
| w14 | 26 | 0.044833 | 13.475 |
| w15 | 40 | 0.066208 | 22.966 |
| w16 | 27 | 0.044955 | 45.214 |
| w17 | 1 | -0.137365 | -3.1 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.060604 | -2.974 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.09964 | -12.979 |
| w23 | 4 | -0.013536 | -1.883 |
| w24 | 20 | -0.091715 | -12.122 |
| w25 | 2 | -0.117844 | -18.882 |
| w26 | 18 | -0.067522 | -1.604 |
| w27 | 8 | 0.006744 | 1.374 |
| w28 | 26 | -0.021804 | 3.508 |
| w29 | 18 | -0.032694 | -2.345 |
| w30 | 22 | -0.01129 | 5.878 |
| w31 | 9 | -0.19835 | -16.25 |
| w32 | 5 | 0.090088 | 9.567 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | -0.098666 | -15.074 |
| w14 | 7 | 0.024694 | 9.329 |
| w15 | 28 | 0.04073 | 2.678 |
| w16 | 25 | 0.000552 | 24.475 |
| w17 | 3 | -0.010705 | -0.545 |
| w18 | 22 | 0.077543 | 13.929 |
| w19 | 7 | 0.024405 | -0.469 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.021752 | 1.375 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.079604 | -4.006 |
| w25 | 16 | 0.189381 | 12.678 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.017346 | -1.75 |
| w28 | 3 | -0.057696 | -4.627 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 33 | -0.092654 | 28.254 |
| w17 | 6 | 0.088178 | -3.573 |
| w18 | 20 | 0.159742 | 12.968 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.017385 | -1.758 |
| w23 | 32 | -0.12547 | -11.176 |
| w24 | 33 | 0.127671 | 37.962 |
| w25 | 33 | -0.11338 | -18.279 |
| w26 | 17 | -0.125185 | -4.498 |
| w27 | 20 | -0.07842 | 34.798 |
| w28 | 26 | 0.128504 | 8.581 |
| w29 | 23 | 0.014807 | 16.384 |
| w30 | 13 | 0.077602 | 2.283 |
| w31 | 4 | 0.019461 | 2.89 |
| w32 | 33 | -0.131932 | -8.51 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 19 | -0.04172 | -5.509 |
| w3 | 5 | 0.038001 | 0.158 |
| w4 | 11 | 0.236564 | 74.291 |
| w5 | 16 | 0.023262 | 26.386 |
| w6 | 22 | 0.056025 | 18.612 |
| w7 | 17 | -0.070601 | -8.468 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.181205 | 21.465 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.237291 | -19.011 |
| w14 | 15 | 0.100555 | 25.537 |
| w15 | 35 | 0.023144 | 14.009 |
| w16 | 24 | 0.126527 | 53.14 |
| w17 | 13 | -0.051365 | -7.785 |
| w18 | 37 | 0.088759 | 4.921 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.192243 | 30.571 |
| w23 | 19 | -0.018805 | -1.689 |
| w24 | 9 | -0.040249 | 4.311 |
| w25 | 32 | 0.003117 | 9.712 |
| w26 | 8 | 0.026588 | 2.01 |
| w27 | 8 | -0.063659 | 0.304 |
| w28 | 10 | -0.033201 | -10.241 |
| w29 | 15 | -0.05115 | 6.93 |
| w30 | 12 | 0.027289 | 0.287 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 17 | -0.096894 | 0.435 |
| w23 | 3 | -0.259099 | -7.089 |
| w24 | 2 | 0.038464 | -0.217 |
| w25 | 12 | 0.028321 | 4.021 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.091289 | -0.026 |
| w28 | 14 | 0.062084 | 1.652 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.037991 | -1.137 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 5007 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 4894 | 0.129 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 113 | 0.667 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 1578 | 0.158 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 1877 | 0.087 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1552 | 0.189 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 1548 | 0.147 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 1832 | 0.072 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 30 | 0.714 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 45 | 0.703 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1552 | 0.189 % |
