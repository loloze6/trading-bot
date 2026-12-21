# Backtest of 133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.088367 | 0.0 |
| w2 | 0 | 0.09497 | 0.0 |
| w3 | 1 | -0.235225 | -0.093 |
| w4 | 2 | -0.09372 | -12.72 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | -0.126108 | -17.946 |
| w7 | 3 | -0.048125 | -2.392 |
| w8 | 38 | 0.019201 | 19.675 |
| w9 | 28 | -0.037823 | 30.575 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 20 | -0.047278 | -19.717 |
| w13 | 20 | 0.054115 | -23.283 |
| w14 | 15 | 0.030977 | -19.667 |
| w15 | 1 | -0.162477 | -15.178 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | 0.016979 | -7.65 |
| w19 | 30 | -0.171891 | -23.443 |
| w20 | 10 | 0.039522 | 26.117 |
| w21 | 16 | -0.086233 | -7.936 |
| w22 | 15 | -0.001651 | -14.671 |
| w23 | 17 | -0.099102 | -35.802 |
| w24 | 17 | -0.112294 | -32.045 |
| w25 | 6 | 0.048822 | 40.226 |
| w26 | 10 | 0.06771 | -5.071 |
| w27 | 6 | -0.065521 | 126.549 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.049152 | -27.964 |
| w30 | 8 | -0.371778 | 10.423 |
| w31 | 18 | 0.00961 | 24.843 |
| w32 | 30 | 0.100032 | -14.974 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | -0.008746 | 22.396 |
| w19 | 21 | -0.083083 | -33.641 |
| w20 | 9 | -0.051768 | 16.491 |
| w21 | 13 | -0.098093 | -20.841 |
| w22 | 19 | 0.012255 | 8.105 |
| w23 | 28 | -0.090743 | 47.422 |
| w24 | 27 | -0.017224 | -47.327 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.105491 | -14.184 |
| w27 | 17 | 0.069947 | 232.615 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.023733 | -40.025 |
| w30 | 16 | -0.190045 | 67.12 |
| w31 | 14 | 0.018712 | -11.442 |
| w32 | 23 | -0.035573 | 11.158 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 21 | -0.006188 | -6.165 |
| w9 | 21 | 0.04497 | 53.186 |
| w10 | 8 | 0.050982 | 31.681 |
| w11 | 18 | -0.067412 | -15.951 |
| w12 | 22 | -0.081941 | -0.702 |
| w13 | 21 | -0.010696 | -33.278 |
| w14 | 12 | 0.062879 | 17.409 |
| w15 | 5 | -0.059916 | -2.652 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.039078 | -7.116 |
| w19 | 13 | -0.240739 | -48.917 |
| w20 | 3 | -0.107558 | 1.912 |
| w21 | 19 | -0.071699 | -14.16 |
| w22 | 31 | -0.030572 | -32.181 |
| w23 | 31 | -0.002381 | -21.428 |
| w24 | 28 | -0.121178 | 0.577 |
| w25 | 1 | 0.119439 | 1.675 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.060544 | 8.305 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.251633 | 73.897 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.098902 | 14.398 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 30 | -0.081946 | -15.445 |
| w25 | 3 | 0.193729 | -2.406 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.231749 | -29.668 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.034252 | -39.344 |
| w30 | 4 | -0.163887 | 4.921 |
| w31 | 22 | 0.064475 | -24.562 |
| w32 | 33 | 0.064363 | -47.061 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | 0.149887 | 32.612 |
| w21 | 21 | -0.134553 | 22.859 |
| w22 | 12 | 0.067696 | -21.075 |
| w23 | 16 | 0.083489 | 11.008 |
| w24 | 23 | -0.066322 | 0.9 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.143094 | -7.136 |
| w27 | 23 | 0.035102 | -39.398 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.065824 | -34.301 |
| w30 | 16 | -0.031433 | 21.597 |
| w31 | 2 | -0.231008 | -4.354 |
| w32 | 9 | -0.04329 | -15.26 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.053553 | -7.763 |
| w18 | 34 | -0.020519 | -13.462 |
| w19 | 20 | -0.095183 | -25.132 |
| w20 | 4 | 0.20028 | 14.797 |
| w21 | 12 | 0.222976 | -95.971 |
| w22 | 19 | -0.019299 | -9.565 |
| w23 | 18 | -0.002219 | -2.075 |
| w24 | 25 | -0.020016 | -24.223 |
| w25 | 1 | 0.157336 | 3.22 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.104637 | 170.473 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.01041 | -32.854 |
| w30 | 14 | -0.045981 | 2.421 |
| w31 | 20 | -0.03549 | 7.049 |
| w32 | 25 | 0.078547 | -3.332 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.078713 | -12.307 |
| w27 | 36 | 0.014107 | -51.64 |
| w28 | 3 | -0.103425 | -0.508 |
| w29 | 5 | -0.06398 | 1.786 |
| w30 | 20 | -0.011103 | -30.685 |
| w31 | 16 | -0.083152 | -23.185 |
| w32 | 12 | 0.067781 | -67.146 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 38 | 0.022694 | 16.041 |
| w24 | 20 | 0.123137 | 134.386 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.119754 | -14.739 |
| w27 | 15 | 2.6e-05 | 36.043 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.004152 | -32.432 |
| w30 | 12 | 0.144299 | -20.096 |
| w31 | 21 | -0.043046 | 9.997 |
| w32 | 25 | 0.078356 | 61.991 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.203975 | -6.588 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.112628 | 26.965 |
| w19 | 18 | -0.096001 | 1.132 |
| w20 | 3 | -0.0096 | 12.553 |
| w21 | 25 | -0.117017 | 26.864 |
| w22 | 30 | 0.001279 | -47.191 |
| w23 | 32 | -0.000854 | 19.023 |
| w24 | 21 | 0.145906 | -19.153 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.07481 | -7.216 |
| w27 | 9 | 0.216796 | 167.329 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.025205 | -44.356 |
| w30 | 19 | -0.051994 | 60.822 |
| w31 | 14 | -0.015895 | 14.685 |
| w32 | 26 | 0.192585 | 10.813 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 28 | -0.053513 | -10.859 |
| w19 | 25 | -0.054026 | -22.18 |
| w20 | 10 | -0.054676 | 10.198 |
| w21 | 23 | -0.055324 | -28.685 |
| w22 | 11 | -0.087979 | 17.624 |
| w23 | 14 | -0.009942 | -5.677 |
| w24 | 30 | -0.04855 | 42.909 |
| w25 | 17 | -0.086986 | -11.659 |
| w26 | 13 | 0.008233 | -4.63 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.024713 | -9.67 |
| w30 | 29 | -0.050685 | 17.888 |
| w31 | 34 | 0.035275 | 19.881 |
| w32 | 27 | 0.103314 | 2.483 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | 0.049403 | -29.371 |
| w16 | 5 | -0.00969 | 24.956 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.021447 | 27.721 |
| w19 | 18 | -0.022179 | 27.377 |
| w20 | 22 | 0.079166 | 45.444 |
| w21 | 17 | -0.087046 | -6.141 |
| w22 | 23 | 0.028833 | -13.038 |
| w23 | 31 | 0.000813 | 61.439 |
| w24 | 27 | 0.004252 | -36.239 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.040752 | 11.361 |
| w27 | 10 | -0.011898 | -6.6 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.087756 | -42.302 |
| w30 | 7 | 0.026546 | 30.741 |
| w31 | 20 | -0.108034 | -17.192 |
| w32 | 31 | -0.013053 | 1.917 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 24 | -0.042806 | -17.87 |
| w9 | 27 | -0.098115 | 27.796 |
| w10 | 17 | 0.028687 | 15.439 |
| w11 | 16 | 0.055382 | -33.334 |
| w12 | 19 | -0.072936 | -33.77 |
| w13 | 5 | 0.293848 | 78.158 |
| w14 | 18 | 0.050043 | 14.733 |
| w15 | 5 | -0.04431 | -3.365 |
| w16 | 7 | -0.087041 | -21.312 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | 0.08238 | -9.178 |
| w19 | 27 | 0.060947 | -30.844 |
| w20 | 6 | 0.037993 | 1.985 |
| w21 | 18 | -0.071972 | 9.291 |
| w22 | 31 | -0.092318 | -43.406 |
| w23 | 24 | -0.026506 | -2.046 |
| w24 | 19 | -0.07147 | 0.656 |
| w25 | 7 | 0.024741 | 11.779 |
| w26 | 3 | 0.140975 | -21.129 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.073178 | -13.799 |
| w30 | 7 | 0.088224 | 407.799 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.127903 | 48.076 |


## The regime (common/regime.md, A regime's measures)

24963 coin-days, 12841 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 388 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 164 | 34.0 | 45.3 | 2336 | 0.147 % |
| choppy | 24.3 % | 239 | 22.0 | 25.4 | 3288 | 0.086 % |
| falling | 45.9 % | 190 | 61.0 | 60.4 | 7217 | -0.047 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 358 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.5 % | 195 | 65.0 | 62.1 | 11629 | -0.016 % |
| agitated | 33.2 % | 157 | 44.0 | 52.7 | 0 | - |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 1212 | 0.390 % |

**Regime**: false changes 66 of 661 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.5 % | 83 | 18.0 | 25.5 | 1988 | 0.071 % |
| rising agitated | 15.8 % | 103 | 30.0 | 38.3 | 0 | - |
| choppy calm | 12.2 % | 143 | 19.0 | 21.4 | 2848 | 0.003 % |
| choppy agitated | 7.3 % | 94 | 19.0 | 19.3 | 0 | - |
| falling calm | 27.8 % | 150 | 33.0 | 46.3 | 6793 | -0.049 % |
| falling agitated | 10.1 % | 82 | 31.0 | 30.8 | 0 | - |
| unknown | 18.3 % | 211 | 19.0 | 21.7 | 1212 | 0.390 % |
