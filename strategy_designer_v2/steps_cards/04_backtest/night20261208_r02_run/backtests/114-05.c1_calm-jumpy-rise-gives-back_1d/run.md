# Backtest of 114-05.c1_calm-jumpy-rise-gives-back_1d

- Plan: `../../../../03_test_plan/night20261208_r02_run/plans/114-05.c1_calm-jumpy-rise-gives-back_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | -0.055156 | -18.015 |
| w2 | 20 | -0.112099 | -51.464 |
| w3 | 21 | -0.033304 | -48.121 |
| w4 | 5 | 0.208774 | 7.824 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 6 | 0.060699 | -15.948 |
| w9 | 8 | 0.041401 | 98.725 |
| w10 | 8 | -0.109169 | -43.01 |
| w11 | 9 | -0.167237 | -36.166 |
| w12 | 7 | 0.083428 | 21.078 |
| w13 | 9 | -0.030966 | -27.79 |
| w14 | 15 | -0.078407 | -35.349 |
| w15 | 23 | -0.102306 | -58.363 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.094572 | -13.585 |
| w19 | 10 | 0.062827 | 5.989 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.038999 | 26.298 |
| w22 | 20 | -0.159587 | -75.794 |
| w23 | 8 | -0.071277 | -10.758 |
| w24 | 17 | -0.059704 | -53.311 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.059558 | -2.43 |
| w28 | 3 | 0.011486 | -3.972 |
| w29 | 10 | 0.008546 | -0.099 |
| w30 | 5 | -0.046283 | 14.576 |
| w31 | 2 | 0.125682 | 62.405 |
| w32 | 8 | -0.076697 | -26.777 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | 0.050181 | -12.688 |
| w16 | 5 | -0.02933 | -24.468 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.168575 | -40.203 |
| w19 | 7 | 0.173305 | 26.626 |
| w20 | 4 | 0.003584 | -14.798 |
| w21 | 6 | 0.021468 | 11.501 |
| w22 | 11 | -0.025272 | -32.825 |
| w23 | 3 | -0.003279 | 6.998 |
| w24 | 20 | 0.05671 | -34.536 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.072013 | -5.183 |
| w30 | 2 | -0.025232 | 7.592 |
| w31 | 7 | 0.081568 | 29.902 |
| w32 | 14 | -0.026724 | 8.281 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 1 | -0.058148 | -4.655 |
| w9 | 6 | -0.017748 | 53.833 |
| w10 | 7 | -0.033561 | -17.86 |
| w11 | 13 | -0.077972 | -20.639 |
| w12 | 3 | 0.085462 | 52.327 |
| w13 | 16 | -0.014479 | -25.347 |
| w14 | 13 | -0.059248 | -27.365 |
| w15 | 7 | 0.178035 | -16.28 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.049782 | 22.086 |
| w19 | 8 | 0.152315 | 77.312 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.031627 | 10.714 |
| w22 | 17 | -0.027498 | -11.462 |
| w23 | 15 | 0.012765 | 16.169 |
| w24 | 14 | 0.056404 | -24.141 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.084731 | -22.834 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.258976 | -28.395 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.184582 | 7.192 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.091518 | 20.494 |
| w22 | 21 | 0.003495 | -38.833 |
| w23 | 2 | 0.011805 | 2.8 |
| w24 | 18 | -0.04766 | -56.299 |
| w25 | 9 | -0.218708 | -33.468 |
| w26 | 6 | 0.00809 | -4.277 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.10819 | -8.895 |
| w30 | 2 | 0.06679 | 30.705 |
| w31 | 2 | 0.097312 | 35.274 |
| w32 | 8 | -0.088635 | -26.833 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.132161 | 61.061 |
| w22 | 4 | -0.145443 | -51.646 |
| w23 | 1 | -0.022465 | 5.975 |
| w24 | 20 | -0.01642 | -59.054 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.144344 | 13.366 |
| w27 | 13 | 0.002646 | -42.516 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.146501 | 16.263 |
| w30 | 3 | 0.025972 | 50.488 |
| w31 | 1 | 0.05718 | 12.555 |
| w32 | 9 | 0.122592 | 29.834 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.040181 | 6.797 |
| w18 | 3 | 0.003922 | 7.392 |
| w19 | 8 | 0.043685 | 21.969 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.261776 | -95.631 |
| w22 | 3 | -0.020674 | -15.006 |
| w23 | 7 | -0.07118 | -13.224 |
| w24 | 28 | -0.14129 | -51.134 |
| w25 | 1 | 0.02157 | 7.358 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.095208 | -22.819 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.015893 | -23.404 |
| w30 | 6 | -0.068309 | -1.605 |
| w31 | 8 | 0.036033 | 18.874 |
| w32 | 12 | -0.096164 | -18.113 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | 0.057367 | 35.151 |
| w21 | 3 | 0.095441 | 32.678 |
| w22 | 12 | 0.027208 | -45.424 |
| w23 | 1 | 0.034956 | 9.516 |
| w24 | 16 | 0.06593 | -27.301 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.228643 | -64.468 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.133665 | -36.98 |
| w30 | 1 | 0.015136 | 28.625 |
| w31 | 7 | 0.020066 | 22.129 |
| w32 | 20 | -0.050642 | -38.508 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 8 | -0.015285 | 21.049 |
| w9 | 5 | 0.102373 | 60.872 |
| w10 | 16 | 0.006899 | -26.342 |
| w11 | 12 | -0.10117 | -10.303 |
| w12 | 3 | 0.098328 | 81.408 |
| w13 | 4 | -0.22573 | -68.614 |
| w14 | 7 | 0.002416 | -16.336 |
| w15 | 0 | None | 0.0 |
| w16 | 4 | -0.108791 | -19.574 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.163956 | -28.531 |
| w19 | 14 | -0.081305 | -34.841 |
| w20 | 1 | 0.081288 | 13.523 |
| w21 | 2 | 0.028034 | 10.989 |
| w22 | 13 | 0.109605 | 10.825 |
| w23 | 7 | 0.002549 | 25.678 |
| w24 | 21 | 0.038236 | -29.28 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.126159 | 15.267 |
| w30 | 9 | -0.037815 | -53.617 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.065318 | -28.774 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.151006 | 75.791 |
| w22 | 7 | -0.040379 | -29.127 |
| w23 | 3 | 0.114517 | 39.275 |
| w24 | 16 | -0.085249 | -62.229 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.164507 | 20.895 |
| w27 | 12 | -0.005404 | -43.936 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.110095 | -14.96 |
| w30 | 4 | 0.023008 | 83.867 |
| w31 | 4 | 0.13598 | 44.074 |
| w32 | 9 | -0.008572 | 4.74 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | 0.092541 | 0.372 |
| w11 | 8 | -0.130519 | -37.119 |
| w12 | 8 | 0.012608 | -1.253 |
| w13 | 8 | -0.069506 | -25.187 |
| w14 | 15 | -0.106579 | -36.426 |
| w15 | 9 | -0.113607 | -98.552 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.035075 | -4.735 |
| w18 | 10 | -0.005238 | 29.384 |
| w19 | 6 | 0.085339 | 25.571 |
| w21 | 0 | -0.10784 | 0.0 |
| w22 | 0 | 0.124823 | 0.0 |
| w23 | 0 | 0.011274 | 0.0 |
| w24 | 11 | 0.039451 | -20.181 |
| w25 | 5 | -0.136472 | -34.546 |
| w26 | 5 | -0.174617 | -39.241 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.10763 | -52.443 |
| w30 | 2 | 0.03341 | 27.901 |
| w31 | 1 | 0.089223 | 33.538 |
| w32 | 7 | -0.030506 | -0.821 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 16 | -0.078328 | -12.173 |
| w19 | 13 | 0.135074 | 9.922 |
| w20 | 3 | -0.04448 | -1.172 |
| w21 | 7 | 0.014029 | 40.663 |
| w22 | 21 | -0.07709 | -36.138 |
| w23 | 11 | 0.051243 | 7.947 |
| w24 | 22 | -0.088667 | -49.383 |
| w25 | 11 | 0.101017 | 22.091 |
| w26 | 19 | -0.037183 | -40.455 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.004749 | -30.347 |
| w30 | 8 | 0.008514 | 11.847 |
| w31 | 28 | -0.080374 | -29.142 |
| w32 | 20 | 0.003043 | -0.043 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.021379 | 0.0 |
| w2 | 0 | -0.073776 | 0.0 |
| w3 | 1 | 0.189932 | -0.11 |
| w4 | 2 | 0.106288 | 12.581 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.020119 | -16.074 |
| w7 | 1 | -0.00108 | 2.022 |
| w8 | 6 | -0.048444 | 11.217 |
| w9 | 3 | 0.143695 | 99.988 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.092117 | 51.345 |
| w13 | 15 | -0.077299 | -34.579 |
| w14 | 19 | -0.059175 | -39.196 |
| w15 | 1 | 0.133768 | 18.679 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.054425 | -11.773 |
| w19 | 9 | 0.051095 | 51.817 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.052244 | -26.925 |
| w22 | 11 | 0.026344 | 1.223 |
| w23 | 10 | 0.119685 | 5.069 |
| w24 | 11 | 0.017468 | -25.424 |
| w25 | 15 | -0.058252 | -41.249 |
| w26 | 5 | 0.295007 | 12.862 |
| w27 | 4 | -0.00757 | -32.837 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.010255 | -36.459 |
| w30 | 3 | 0.07831 | 22.413 |
| w31 | 3 | 0.002327 | 1.268 |
| w32 | 14 | -0.031912 | -6.481 |


## The regime (common/regime.md, A regime's measures)

28858 coin-days, 9092 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 77 of 451 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.8 % | 201 | 34.0 | 47.1 | 2752 | -0.209 % |
| choppy | 24.3 % | 278 | 22.0 | 25.2 | 2475 | -0.302 % |
| falling | 42.9 % | 209 | 48.0 | 59.2 | 3865 | -0.014 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 37 of 422 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 230 | 63.5 | 61.2 | 8522 | -0.154 % |
| agitated | 33.3 % | 182 | 44.0 | 52.8 | 0 | - |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 570 | -0.114 % |

**Regime**: false changes 89 of 783 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.1 % | 113 | 20.0 | 28.4 | 2496 | -0.198 % |
| rising agitated | 16.0 % | 122 | 27.0 | 37.9 | 0 | - |
| choppy calm | 12.1 % | 164 | 19.0 | 21.2 | 2278 | -0.335 % |
| choppy agitated | 7.5 % | 111 | 19.0 | 19.6 | 0 | - |
| falling calm | 25.6 % | 172 | 28.0 | 42.9 | 3748 | -0.015 % |
| falling agitated | 9.8 % | 91 | 26.0 | 30.9 | 0 | - |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 570 | -0.114 % |
