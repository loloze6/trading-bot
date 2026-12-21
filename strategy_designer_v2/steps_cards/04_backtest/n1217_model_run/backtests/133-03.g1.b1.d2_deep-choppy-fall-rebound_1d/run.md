# Backtest of 133-03.g1.b1.d2_deep-choppy-fall-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/133-03.g1.b1.d2_deep-choppy-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | 0.052213 | 4.31 |
| w8 | 7 | -0.070558 | -11.253 |
| w9 | 22 | -0.103568 | -21.142 |
| w10 | 0 | None | 0.0 |
| w11 | 15 | 0.06778 | 6.161 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | -0.095195 | -25.465 |
| w14 | 6 | 0.131648 | 13.039 |
| w15 | 6 | 0.011984 | 1.062 |
| w16 | 13 | -0.043547 | 2.718 |
| w17 | 13 | 0.138135 | 25.399 |
| w18 | 29 | 0.066829 | -3.927 |
| w19 | 5 | -0.000172 | -1.385 |
| w21 | 5 | -0.019452 | 2.125 |
| w22 | 30 | 0.127381 | 45.223 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | 0.030543 | 14.977 |
| w25 | 27 | 0.082135 | 16.006 |
| w26 | 12 | -0.044635 | -6.69 |
| w27 | 28 | -0.028899 | 25.966 |
| w28 | 6 | 0.187844 | 10.328 |
| w29 | 10 | -0.096516 | -11.79 |
| w30 | 13 | -0.018787 | -9.797 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.015561 | -1.652 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | 0.026058 | -10.172 |
| w14 | 5 | -0.073669 | -8.165 |
| w15 | 3 | 0.27987 | 28.409 |
| w16 | 4 | -0.041286 | -1.816 |
| w17 | 22 | -0.027699 | 0.743 |
| w18 | 8 | 0.032862 | 5.017 |
| w19 | 32 | 0.12185 | 0.23 |
| w20 | 0 | None | 0.0 |
| w21 | 24 | -0.035356 | -14.996 |
| w22 | 25 | 0.040828 | 1.448 |
| w23 | 7 | 0.117009 | 3.156 |
| w24 | 12 | -0.003431 | 0.28 |
| w25 | 8 | -0.141411 | -13.622 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.203324 | 20.351 |
| w28 | 9 | -0.037139 | -7.274 |
| w29 | 17 | -0.077861 | -18.101 |
| w30 | 15 | 0.058194 | -3.088 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | -0.149754 | -33.189 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 16 | 0.045224 | 13.583 |
| w7 | 20 | 0.205104 | 21.842 |
| w8 | 9 | 0.003617 | -2.796 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 25 | 0.093027 | 10.659 |
| w12 | 0 | None | 0.0 |
| w13 | 22 | -0.040918 | -4.745 |
| w14 | 12 | 0.12513 | 19.482 |
| w15 | 25 | 0.165607 | 30.774 |
| w16 | 8 | -0.031077 | 1.544 |
| w17 | 21 | 0.128339 | 16.685 |
| w18 | 20 | -0.046391 | -13.099 |
| w19 | 24 | -0.017523 | -6.039 |
| w20 | 6 | 0.102745 | 6.746 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.178997 | 30.172 |
| w25 | 37 | 0.048034 | -4.962 |
| w26 | 19 | -0.007359 | -0.506 |
| w27 | 20 | -0.064618 | -6.289 |
| w28 | 10 | 0.031362 | -0.079 |
| w29 | 37 | 0.046991 | 9.15 |
| w30 | 1 | -0.014205 | 0.808 |
| w31 | 24 | -0.001906 | -5.534 |
| w32 | 20 | 0.170183 | 34.667 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | 0.160773 | 19.989 |
| w23 | 39 | 0.096918 | 6.713 |
| w24 | 12 | 0.202531 | 37.996 |
| w25 | 16 | 0.042916 | -0.412 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.055016 | 4.496 |
| w28 | 11 | -0.03134 | -6.65 |
| w29 | 11 | -0.073074 | -10.776 |
| w30 | 8 | 0.044143 | 0.463 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.02938 | -0.026 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | 0.128703 | 14.721 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.278143 | 59.369 |
| w23 | 18 | -0.044741 | -14.582 |
| w24 | 8 | 0.05716 | 13.717 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.080975 | 4.215 |
| w27 | 5 | 0.060284 | 5.911 |
| w28 | 9 | -0.133915 | -17.622 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.064166 | -2.501 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 20 | 0.010177 | 11.622 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.065806 | 7.458 |
| w18 | 17 | -0.056116 | -13.771 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | -0.007111 | -3.056 |
| w22 | 24 | 0.032469 | 6.566 |
| w23 | 21 | -0.100913 | -18.677 |
| w24 | 9 | 0.033768 | 9.589 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | -0.106255 | -25.189 |
| w27 | 6 | -0.015949 | 4.628 |
| w28 | 8 | -0.008244 | -4.565 |
| w29 | 13 | -0.006934 | -1.474 |
| w30 | 8 | -0.001864 | -4.495 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.014258 | -3.083 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.101596 | 16.178 |
| w18 | 18 | 0.037544 | 2.634 |
| w19 | 1 | -0.033018 | -0.22 |
| w20 | 42 | 0.212549 | 41.051 |
| w21 | 2 | -0.076183 | -5.612 |
| w22 | 19 | 0.172677 | 30.62 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.054688 | 3.108 |
| w26 | 27 | 0.079123 | 16.863 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.192071 | 10.638 |
| w31 | 17 | -0.145292 | -15.986 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.050896 | -5.184 |
| w24 | 6 | 0.097884 | 21.534 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | -0.042674 | -17.892 |
| w27 | 11 | 0.019688 | 3.58 |
| w28 | 16 | -0.051903 | -16.748 |
| w29 | 16 | -0.005393 | -4.587 |
| w30 | 25 | -0.094384 | -19.051 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | 0.046343 | 28.518 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.258975 | 28.848 |
| w2 | 17 | 0.073472 | 5.487 |
| w3 | 25 | 0.063746 | 17.822 |
| w4 | 39 | -0.020348 | 9.707 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 15 | 0.050032 | 5.872 |
| w8 | 8 | -0.094458 | -16.124 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.112098 | 15.272 |
| w11 | 8 | -0.026979 | -3.563 |
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.001824 | -11.727 |
| w14 | 7 | 0.128337 | 15.047 |
| w15 | 21 | 0.060369 | 23.931 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.013676 | -1.666 |
| w18 | 26 | -0.080043 | -23.056 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.058663 | -14.618 |
| w22 | 8 | 0.214089 | 23.511 |
| w23 | 30 | -0.039351 | -9.904 |
| w24 | 10 | 0.028774 | 2.475 |
| w25 | 17 | 0.049042 | 1.167 |
| w26 | 8 | -0.003087 | -5.227 |
| w27 | 13 | -0.051292 | -7.926 |
| w28 | 8 | 0.090918 | 6.342 |
| w29 | 15 | -0.007915 | -0.052 |
| w30 | 19 | -0.042325 | -12.37 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.065185 | -8.934 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 12 | -0.115928 | -22.887 |
| w19 | 10 | -0.05447 | -8.697 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | -0.064869 | -11.365 |
| w22 | 26 | 0.103142 | 25.092 |
| w23 | 29 | -0.093991 | -19.895 |
| w24 | 17 | 0.026784 | 8.817 |
| w25 | 9 | 0.122526 | 7.121 |
| w26 | 34 | -0.089093 | -9.238 |
| w27 | 1 | 0.157501 | 10.029 |
| w28 | 13 | 0.11007 | 8.472 |
| w29 | 17 | 0.094542 | 21.54 |
| w30 | 10 | -0.005063 | -6.601 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.003539 | 0.371 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 15 | 0.043209 | -1.25 |
| w14 | 3 | -0.011732 | 0.108 |
| w15 | 12 | 0.052669 | 11.212 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.042038 | 5.545 |
| w18 | 8 | -0.067611 | -20.624 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | 0.012589 | 9.398 |
| w23 | 16 | -0.037933 | -12.241 |
| w24 | 6 | -0.003945 | 2.984 |
| w25 | 11 | 0.040836 | 1.309 |
| w26 | 4 | 0.000176 | -1.02 |
| w27 | 3 | -0.034703 | -0.335 |
| w28 | 22 | 0.064801 | 6.75 |
| w29 | 23 | -0.012847 | -2.725 |
| w30 | 5 | 0.006645 | -6.428 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.025174 | -3.793 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 18 | 0.212345 | 28.316 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.134995 | 12.026 |
| w11 | 0 | None | 0.0 |
| w12 | 21 | 0.091435 | 8.763 |
| w13 | 20 | 0.146775 | 22.614 |
| w14 | 4 | -0.176036 | -4.456 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 23 | 0.16819 | 31.752 |
| w18 | 18 | 0.021425 | -0.136 |
| w19 | 7 | -0.036422 | -4.286 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.075345 | 14.553 |
| w23 | 7 | -0.160514 | -14.336 |
| w24 | 10 | -0.004853 | 5.578 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | 0.014543 | -3.692 |
| w27 | 17 | -0.049341 | 1.408 |
| w28 | 18 | 0.246482 | 35.623 |
| w29 | 2 | -0.04221 | -1.438 |
| w30 | 15 | -0.162442 | -28.184 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.071518 | 5.364 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 3018 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 0 | - |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 3018 | 0.228 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 1389 | 0.231 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 862 | 0.221 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 767 | 0.230 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 0 | - |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 0 | - |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 1389 | 0.231 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 862 | 0.221 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 0 | - |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 0 | - |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 767 | 0.230 % |
