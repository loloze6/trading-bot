# Backtest of 103-02.d1.b1_wide-day-uptrend-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/103-02.d1.b1_wide-day-uptrend-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 49 | -0.04088 | 36.57 |
| w17 | 8 | 0.08741 | 2.586 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.107703 | -3.58 |
| w24 | 16 | 0.061482 | 14.253 |
| w25 | 36 | 0.065605 | 69.126 |
| w26 | 13 | -0.017214 | -8.252 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.09629 | -3.868 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.050518 | -2.674 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | -0.029525 | -4.78 |
| w16 | 30 | -0.213295 | -4.748 |
| w17 | 2 | -0.03246 | 1.163 |
| w18 | 13 | -0.137613 | -20.319 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.050522 | -0.344 |
| w25 | 32 | 0.096179 | 8.667 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.106012 | -3.354 |
| w28 | 4 | -0.161822 | -4.343 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | -0.044348 | -5.11 |
| w14 | 14 | 0.023905 | 0.054 |
| w15 | 6 | -0.059494 | -3.131 |
| w16 | 47 | -0.070348 | 34.634 |
| w17 | 10 | -0.01515 | -10.182 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.173323 | -13.614 |
| w26 | 12 | -0.02372 | 7.303 |
| w27 | 10 | -0.167443 | -21.519 |
| w28 | 4 | -0.189714 | -6.043 |
| w29 | 0 | None | 0.0 |
| w30 | 28 | -0.05104 | 17.007 |
| w31 | 6 | -0.140801 | -9.48 |
| w32 | 6 | -0.135635 | -3.618 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 24 | -0.055914 | -18.438 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.102249 | -1.34 |
| w28 | 10 | -0.121149 | -13.291 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.058553 | -4.278 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 33 | 0.208025 | 24.116 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.047141 | -3.326 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.076811 | 0.779 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.06667 | -5.75 |
| w22 | 5 | 0.084542 | 6.472 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | -0.043403 | -0.055 |
| w26 | 12 | -0.010251 | -4.075 |
| w27 | 12 | -0.103885 | -5.28 |
| w28 | 11 | 0.019829 | -3.804 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 40 | 0.077592 | 37.874 |
| w26 | 18 | 0.036379 | 1.751 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.07558 | -4.124 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.157877 | -19.611 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.046175 | 5.068 |
| w28 | 5 | -0.109378 | -3.255 |
| w29 | 17 | -0.019389 | -0.772 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | 0.175475 | 20.289 |
| w5 | 47 | 0.052358 | 79.068 |
| w6 | 13 | -0.074855 | -3.767 |
| w7 | 4 | 0.004611 | -1.134 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 21 | 0.010957 | 13.989 |
| w15 | 30 | 0.048447 | 36.168 |
| w16 | 46 | -0.168227 | 32.304 |
| w17 | 21 | -0.04914 | -5.964 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 43 | 0.029759 | 12.675 |
| w26 | 9 | 0.015394 | -2.784 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.157391 | -14.985 |
| w29 | 7 | -0.097228 | 1.106 |
| w30 | 2 | 0.025355 | -3.62 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.14195 | -11.707 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.027256 | 7.559 |
| w25 | 36 | 0.199416 | 52.633 |
| w26 | 16 | 0.026896 | 0.432 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.110547 | -8.345 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 20 | 0.107501 | 30.13 |
| w25 | 28 | 0.105694 | 23.495 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.026098 | -1.983 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | -0.066289 | -0.625 |
| w2 | 10 | -0.055282 | -7.346 |
| w3 | 3 | 0.008222 | 5.244 |
| w4 | 41 | 0.040895 | 17.824 |
| w5 | 53 | 0.049927 | 82.111 |
| w6 | 64 | 0.013851 | 96.381 |
| w7 | 4 | -0.125345 | -17.447 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 33 | -0.050511 | 2.903 |
| w12 | 11 | 0.01942 | -19.299 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | -0.143575 | -5.608 |
| w15 | 0 | None | 0.0 |
| w16 | 49 | -0.231283 | -4.98 |
| w17 | 1 | -0.203951 | -6.891 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 48 | -0.077796 | 14.73 |
| w26 | 17 | -0.044219 | -2.745 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.004207 | -2.438 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 2930 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 2904 | 0.139 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 26 | 0.080 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 2878 | 0.138 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 52 | 0.146 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 2852 | 0.138 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 26 | 0.080 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 52 | 0.146 % |
