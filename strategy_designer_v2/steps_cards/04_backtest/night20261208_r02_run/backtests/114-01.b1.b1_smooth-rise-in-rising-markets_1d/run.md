# Backtest of 114-01.b1.b1_smooth-rise-in-rising-markets_1d

- Plan: `../../../../03_test_plan/night20261208_r02_run/plans/114-01.b1.b1_smooth-rise-in-rising-markets_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 17 | -0.017325 | 4.839 |
| w2 | 14 | 0.057693 | 42.573 |
| w3 | 33 | 0.035465 | 79.655 |
| w4 | 23 | -0.102765 | -24.811 |
| w5 | 17 | 0.064489 | 115.091 |
| w6 | 27 | 0.027363 | 81.193 |
| w7 | 3 | -0.14466 | -16.086 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.052464 | -0.7 |
| w11 | 24 | -0.036588 | 25.41 |
| w12 | 0 | 0.007263 | 0.0 |
| w13 | 4 | -0.055965 | -8.218 |
| w14 | 15 | 0.029048 | 40.895 |
| w15 | 16 | 0.120173 | 167.427 |
| w16 | 21 | -0.029859 | 26.044 |
| w17 | 0 | -0.044043 | 0.0 |
| w18 | 8 | -0.04545 | -7.977 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.126306 | 9.188 |
| w23 | 4 | 0.023473 | 1.764 |
| w24 | 10 | -0.056392 | 13.524 |
| w25 | 12 | 0.140818 | 50.683 |
| w26 | 12 | -0.096116 | -20.48 |
| w27 | 11 | 0.142266 | 70.215 |
| w28 | 3 | -0.04933 | -3.356 |
| w29 | 22 | -0.061785 | 2.816 |
| w30 | 5 | 0.020477 | -4.258 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | -0.063029 | -16.587 |
| w14 | 4 | -0.020339 | 86.997 |
| w15 | 10 | -0.218832 | -21.913 |
| w16 | 18 | 0.072942 | 81.761 |
| w17 | 3 | -0.048707 | -26.814 |
| w18 | 9 | -0.030733 | 33.247 |
| w19 | 6 | -0.017818 | -4.879 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.068963 | -2.95 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.152805 | -5.414 |
| w25 | 9 | 0.075773 | 15.93 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.192051 | -25.716 |
| w28 | 0 | -0.193849 | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 15 | 0.075696 | 109.4 |
| w7 | 7 | -0.102002 | -16.694 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 15 | -0.050892 | -19.667 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.13111 | -16.66 |
| w14 | 18 | 0.029096 | 44.958 |
| w15 | 15 | -0.020938 | 27.295 |
| w16 | 19 | -0.038685 | 24.871 |
| w17 | 5 | -0.019627 | -29.042 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | -0.05444 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.034069 | -5.055 |
| w23 | 3 | -0.004331 | -4.12 |
| w24 | 9 | -0.1618 | -5.78 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.144459 | -5.986 |
| w27 | 14 | -0.099959 | -21.465 |
| w28 | 16 | -0.008416 | 29.308 |
| w29 | 8 | 0.165184 | 42.626 |
| w30 | 19 | -0.116511 | -4.243 |
| w31 | 8 | -0.002597 | -12.743 |
| w32 | 1 | 0.128131 | 28.243 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.104268 | -4.967 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.184526 | -1.439 |
| w25 | 12 | 0.095386 | 14.4 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.018549 | 45.573 |
| w28 | 1 | -0.018842 | -0.496 |
| w29 | 16 | -0.131354 | -26.757 |
| w30 | 5 | -0.009755 | -5.395 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.059555 | -0.613 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.021792 | 25.226 |
| w25 | 10 | 0.075924 | 2.559 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.093824 | -13.613 |
| w28 | 0 | -0.124022 | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.002722 | 24.421 |
| w16 | 19 | -0.031252 | 281.983 |
| w17 | 14 | 0.068162 | 9.289 |
| w18 | 2 | -0.027223 | -6.336 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.005105 | -2.675 |
| w22 | 3 | -0.027285 | -7.117 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.012902 | 8.886 |
| w25 | 16 | 0.188122 | 95.966 |
| w26 | 6 | -0.080012 | -18.209 |
| w27 | 9 | 0.186486 | 90.709 |
| w28 | 1 | -0.083794 | -2.276 |
| w29 | 0 | -0.04298 | 0.0 |
| w30 | 8 | -0.02477 | -25.095 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.224587 | -5.81 |
| w18 | 10 | -0.026564 | 10.589 |
| w19 | 2 | -0.075766 | -23.674 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.102029 | -9.43 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.064354 | -9.522 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.102709 | -12.08 |
| w28 | 1 | -0.17193 | -0.134 |
| w29 | 5 | -0.009208 | -4.17 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.112788 | 9.061 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 21 | -0.018966 | 16.332 |
| w7 | 8 | 0.047295 | -10.624 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.032276 | -9.377 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.010282 | -2.122 |
| w14 | 19 | -0.061127 | 31.659 |
| w15 | 6 | -0.147152 | -11.513 |
| w16 | 18 | -0.177988 | 45.887 |
| w17 | 3 | 0.021803 | -23.731 |
| w18 | 3 | -0.06725 | -17.326 |
| w19 | 1 | -0.072804 | -5.296 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.104763 | -0.42 |
| w25 | 1 | -0.137071 | -7.235 |
| w26 | 6 | 0.027993 | 11.685 |
| w27 | 13 | -0.007824 | 51.594 |
| w28 | 0 | -0.001671 | 0.0 |
| w29 | 1 | -0.162038 | -3.092 |
| w30 | 23 | 0.160446 | 290.935 |
| w31 | 2 | -0.078742 | -2.391 |
| w32 | 11 | -0.07058 | 11.604 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.098645 | -6.335 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.116381 | -7.615 |
| w23 | 0 | -0.132487 | 0.0 |
| w24 | 4 | -0.127969 | 18.26 |
| w25 | 9 | 0.201368 | 66.396 |
| w26 | 6 | -0.078208 | -13.734 |
| w27 | 3 | -0.213802 | -26.672 |
| w28 | 0 | -0.201903 | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | -0.018686 | -10.692 |
| w8 | 1 | -0.011921 | -8.218 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.083164 | -6.114 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.125017 | -11.708 |
| w14 | 5 | -0.070773 | -12.819 |
| w15 | 15 | 0.202879 | 151.43 |
| w16 | 13 | -0.001757 | 44.819 |
| w17 | 4 | -0.065744 | -4.383 |
| w18 | 9 | -0.15293 | 3.34 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.006606 | 0.0 |
| w22 | 3 | -0.009766 | -7.297 |
| w23 | 14 | -0.107207 | -20.573 |
| w24 | 6 | -0.178301 | -8.387 |
| w25 | 3 | -0.071938 | -1.628 |
| w26 | 0 | -0.004905 | 0.0 |
| w27 | 8 | 0.11776 | 36.758 |
| w28 | 4 | -0.203554 | -4.512 |
| w29 | 11 | -0.079087 | 1.17 |
| w30 | 2 | -0.021525 | -13.472 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 21 | -0.041931 | 101.138 |
| w17 | 2 | 0.009021 | 1.551 |
| w18 | 14 | -0.163602 | -9.282 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.088163 | -13.965 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.111252 | -2.4 |
| w23 | 23 | -0.099296 | -7.29 |
| w24 | 24 | -0.064255 | 40.773 |
| w25 | 13 | 0.117129 | 42.404 |
| w26 | 15 | -0.154102 | -24.753 |
| w27 | 24 | 0.066528 | 211.075 |
| w28 | 8 | -0.037549 | 2.03 |
| w29 | 34 | 0.011244 | 56.912 |
| w30 | 2 | -0.012018 | -9.991 |
| w31 | 5 | -0.026487 | 4.606 |
| w32 | 25 | -0.042255 | 1.126 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.029713 | 0.0 |
| w2 | 6 | 0.019797 | 29.024 |
| w3 | 0 | None | 0.0 |
| w4 | 2 | 0.017066 | 9.325 |
| w5 | 21 | -0.031398 | 32.707 |
| w6 | 17 | 0.084269 | 93.104 |
| w7 | 11 | -0.084332 | -12.302 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | -0.022443 | 13.925 |
| w11 | 13 | 0.074326 | 9.267 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.070057 | -9.3 |
| w14 | 3 | -0.016121 | -5.776 |
| w15 | 13 | 0.022269 | 50.451 |
| w16 | 28 | -0.12278 | 9.447 |
| w17 | 3 | 0.028706 | -1.559 |
| w18 | 2 | -0.103443 | -8.064 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.106856 | -13.77 |
| w22 | 25 | -0.023301 | 5.076 |
| w23 | 7 | -0.151576 | -21.779 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.133032 | -9.996 |
| w26 | 4 | -0.037782 | -2.393 |
| w27 | 8 | 0.020779 | 12.979 |
| w28 | 7 | -0.27225 | -16.94 |
| w29 | 5 | -0.046919 | -5.622 |
| w30 | 2 | -0.404623 | -15.832 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31524 coin-days, 7803 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 85 of 500 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 222 | 34.0 | 46.9 | 7377 | 0.253 % |
| choppy | 24.3 % | 306 | 22.0 | 25.1 | 426 | 0.182 % |
| falling | 42.6 % | 231 | 48.0 | 58.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 40 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.5 % | 237 | 63.0 | 60.6 | 2483 | 0.225 % |
| agitated | 31.0 % | 188 | 43.0 | 52.1 | 3188 | 0.149 % |
| unknown | 23.4 % | 275 | 19.0 | 26.8 | 2132 | 0.427 % |

**Regime**: false changes 94 of 811 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.3 % | 115 | 20.0 | 28.2 | 2353 | 0.213 % |
| rising agitated | 14.8 % | 124 | 26.5 | 37.5 | 3040 | 0.154 % |
| choppy calm | 11.2 % | 165 | 19.0 | 21.3 | 130 | 0.434 % |
| choppy agitated | 7.2 % | 119 | 19.0 | 19.0 | 148 | 0.057 % |
| falling calm | 24.1 % | 178 | 28.0 | 42.6 | 0 | - |
| falling agitated | 9.1 % | 94 | 25.5 | 30.5 | 0 | - |
| unknown | 23.4 % | 275 | 19.0 | 26.8 | 2132 | 0.427 % |
