# Backtest of 135-01_rising-market-shock-next-rise_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/135-01_rising-market-shock-next-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 38 | -0.145651 | -11.82 |
| w8 | 1 | -0.011921 | -0.23 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 26 | -0.04902 | -4.379 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.140288 | -5.076 |
| w14 | 15 | -0.028303 | 0.347 |
| w15 | 62 | 0.047398 | 43.283 |
| w16 | 48 | -0.009048 | 33.688 |
| w17 | 38 | -0.090204 | -6.528 |
| w18 | 23 | -0.163042 | -11.925 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.036985 | 0.0 |
| w22 | 14 | -0.087398 | -3.335 |
| w23 | 65 | -0.018785 | 37.559 |
| w24 | 35 | -0.030611 | -1.381 |
| w25 | 15 | -0.071577 | -6.611 |
| w26 | 6 | -0.031994 | -0.689 |
| w27 | 21 | 0.043443 | 9.497 |
| w28 | 65 | 0.01238 | 4.036 |
| w29 | 42 | 0.046094 | 5.233 |
| w30 | 28 | -0.002453 | -8.012 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 31 | -0.022949 | -7.987 |
| w14 | 24 | 0.263213 | 45.035 |
| w15 | 72 | 0.017814 | -2.387 |
| w16 | 74 | -0.028496 | 22.486 |
| w17 | 14 | -0.068746 | -6.145 |
| w18 | 57 | 0.056508 | 9.501 |
| w19 | 13 | -0.041227 | -5.233 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.011554 | 0.216 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.049767 | 6.151 |
| w25 | 62 | 0.01671 | -4.958 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.14673 | -7.193 |
| w28 | 19 | -0.076612 | -6.059 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 49 | -0.034589 | 12.948 |
| w7 | 27 | -0.174599 | -12.896 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 26 | -0.126152 | -12.453 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | -0.148694 | -9.279 |
| w14 | 56 | 0.019161 | 16.573 |
| w15 | 28 | -0.136039 | -12.32 |
| w16 | 53 | -0.07639 | 25.141 |
| w17 | 14 | -0.102073 | -12.737 |
| w18 | 28 | 0.060853 | 7.538 |
| w19 | 4 | -0.134793 | -6.269 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.107289 | -3.743 |
| w25 | 4 | -0.219535 | -9.999 |
| w26 | 19 | -0.04728 | -0.948 |
| w27 | 47 | -0.008335 | 15.29 |
| w28 | 18 | -0.098545 | -6.795 |
| w29 | 1 | -0.157613 | -4.865 |
| w30 | 76 | -0.038131 | 59.185 |
| w31 | 24 | -0.142067 | -13.349 |
| w32 | 44 | -0.135898 | 0.897 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 59 | -0.031819 | 6.806 |
| w23 | 8 | -0.056498 | -2.912 |
| w24 | 27 | 0.038943 | 6.311 |
| w25 | 51 | -0.059069 | -15.183 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.125142 | -5.645 |
| w28 | 32 | 0.058308 | -2.806 |
| w29 | 5 | -0.013073 | -0.31 |
| w30 | 20 | 0.036141 | -2.711 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | -0.041309 | -4.458 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 43 | -0.130167 | -4.377 |
| w23 | 24 | -0.040883 | -8.681 |
| w24 | 32 | 0.034462 | 9.484 |
| w25 | 75 | -0.048919 | 8.091 |
| w26 | 28 | 0.091118 | 1.492 |
| w27 | 16 | -0.216386 | -12.396 |
| w28 | 12 | 0.020012 | -2.379 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 30 | 0.00158 | 5.088 |
| w16 | 65 | 0.163918 | 263.018 |
| w17 | 63 | 0.048184 | 1.201 |
| w18 | 8 | -0.12142 | -5.15 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.085793 | -4.157 |
| w22 | 19 | -0.116709 | -10.06 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | -0.072651 | -3.109 |
| w25 | 79 | -0.068256 | 10.509 |
| w26 | 32 | 0.026438 | -2.56 |
| w27 | 40 | 0.064238 | 26.829 |
| w28 | 41 | -0.01697 | -9.572 |
| w29 | 5 | -0.022535 | -0.509 |
| w30 | 24 | -0.013838 | -9.136 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 73 | -0.160753 | 25.131 |
| w17 | 34 | 0.009289 | -0.218 |
| w18 | 48 | 0.079081 | 0.234 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.085618 | -4.66 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.108626 | -7.07 |
| w23 | 77 | -0.018453 | 5.954 |
| w24 | 73 | 0.029959 | 29.243 |
| w25 | 63 | -0.034059 | -3.933 |
| w26 | 33 | -0.237807 | -18.689 |
| w27 | 73 | 0.085106 | 101.448 |
| w28 | 76 | -0.071195 | 0.19 |
| w29 | 72 | 0.006939 | 26.864 |
| w30 | 34 | -0.029508 | -10.585 |
| w31 | 21 | -0.056528 | -3.366 |
| w32 | 86 | -0.07564 | -11.688 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 27 | 0.172867 | 27.443 |
| w25 | 83 | -0.059372 | 14.805 |
| w26 | 27 | -0.097535 | -12.141 |
| w27 | 11 | -0.175458 | -9.241 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.021912 | -2.748 |
| w31 | 0 | None | 0.0 |
| w32 | 47 | -0.105705 | -5.765 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.01102 | 0.0 |
| w2 | 53 | -0.130379 | -11.359 |
| w3 | 0 | None | 0.0 |
| w4 | 15 | 0.076316 | 4.956 |
| w5 | 61 | -0.0853 | 24.749 |
| w6 | 80 | 0.107086 | 53.486 |
| w7 | 46 | -0.138487 | -10.941 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 34 | -0.068928 | 0.282 |
| w11 | 66 | 0.137787 | 9.874 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.150914 | -11.146 |
| w14 | 12 | 7.3e-05 | 1.19 |
| w15 | 27 | 0.162039 | 27.78 |
| w16 | 77 | 0.005097 | 16.12 |
| w17 | 14 | -0.061408 | -4.194 |
| w18 | 14 | -0.102803 | -6.98 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 15 | -0.115966 | -5.59 |
| w22 | 61 | -0.137266 | -10.089 |
| w23 | 9 | -0.088975 | -7.899 |
| w24 | 0 | None | 0.0 |
| w25 | 29 | -0.123974 | -8.425 |
| w26 | 25 | 0.003965 | -3.624 |
| w27 | 29 | -0.010241 | 3.699 |
| w28 | 41 | -0.04038 | -7.595 |
| w29 | 20 | -0.018619 | -0.383 |
| w30 | 28 | -0.03683 | -9.204 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.150512 | -9.892 |
| w23 | 0 | None | 0.0 |
| w24 | 34 | -0.06479 | 3.569 |
| w25 | 68 | 0.057349 | 3.939 |
| w26 | 0 | None | 0.0 |
| w27 | 68 | -0.064151 | 22.477 |
| w28 | 31 | -0.054573 | -10.303 |
| w29 | 35 | -0.105862 | -2.862 |
| w30 | 23 | -0.052965 | -11.799 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.207582 | -18.988 |
| w14 | 70 | 0.130125 | 37.727 |
| w15 | 50 | -0.114184 | -8.618 |
| w16 | 78 | 0.050111 | 52.213 |
| w17 | 62 | 0.093034 | 39.05 |
| w18 | 51 | 0.07206 | -6.362 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.124778 | -5.306 |
| w23 | 22 | 0.035211 | -3.425 |
| w24 | 26 | 0.184753 | 37.221 |
| w25 | 62 | 0.025625 | -7.945 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.124408 | -2.822 |
| w28 | 33 | 0.00453 | -0.548 |
| w29 | 6 | 0.011416 | 0.482 |
| w30 | 30 | -0.002347 | -10.793 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 83 | 0.04118 | 2.944 |
| w2 | 81 | 0.000618 | 22.008 |
| w3 | 88 | 0.040223 | 48.123 |
| w4 | 77 | -0.060484 | 0.967 |
| w5 | 67 | 0.042555 | 58.578 |
| w6 | 79 | -0.056998 | 36.277 |
| w7 | 31 | -0.274511 | -18.78 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.080565 | -2.232 |
| w11 | 78 | -0.088223 | 23.31 |
| w12 | 15 | -0.076332 | -10.053 |
| w13 | 4 | -0.102955 | -8.575 |
| w14 | 61 | 0.012052 | 15.62 |
| w15 | 87 | -0.075922 | 43.163 |
| w16 | 77 | 0.055668 | 34.569 |
| w17 | 14 | -0.062181 | -4.912 |
| w18 | 37 | -0.160313 | -15.829 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 55 | -0.078971 | 8.643 |
| w23 | 57 | 0.031976 | -5.167 |
| w24 | 39 | 0.062115 | 18.519 |
| w25 | 73 | 0.020089 | 19.946 |
| w26 | 38 | -0.052543 | -9.467 |
| w27 | 45 | 0.093369 | 26.166 |
| w28 | 39 | -0.100898 | -13.259 |
| w29 | 71 | -0.114255 | -4.585 |
| w30 | 31 | -0.020649 | -8.78 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 9881 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 9881 | 0.076 % |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 0 | - |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 3034 | 0.051 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 4628 | 0.050 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 2219 | 0.166 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 3034 | 0.051 % |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 4628 | 0.050 % |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 0 | - |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 0 | - |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 0 | - |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 2219 | 0.166 % |
