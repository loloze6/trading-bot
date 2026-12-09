# Backtest of 115-01.g1_swing-scaled-choppy-depth-slide_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/115-01.g1_swing-scaled-choppy-depth-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 18 | -0.119139 | -16.215 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.074569 | -0.562 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.110451 | -9.867 |
| w13 | 7 | 0.098608 | 50.586 |
| w14 | 5 | -0.128462 | -3.044 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.077967 | -5.852 |
| w18 | 11 | -0.084496 | -18.998 |
| w19 | 4 | -0.018495 | -0.282 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.054975 | 0.0 |
| w23 | 3 | -0.052575 | -7.41 |
| w24 | 5 | 0.025567 | -0.732 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.095831 | -17.443 |
| w27 | 14 | -0.116385 | -27.521 |
| w28 | 7 | -0.189021 | -8.079 |
| w29 | 0 | -0.06976 | 0.0 |
| w30 | 19 | 0.159142 | 22.968 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.044291 | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 15 | -0.112115 | -10.627 |
| w18 | 20 | -0.090269 | -11.128 |
| w19 | 4 | 0.065046 | 0.514 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.006871 | -8.798 |
| w23 | 5 | 0.002776 | 5.648 |
| w24 | 2 | -0.124327 | -2.772 |
| w25 | 7 | -0.054016 | -5.687 |
| w26 | 9 | -0.121546 | 5.976 |
| w27 | 0 | -0.123938 | 0.0 |
| w28 | 7 | -0.03525 | 2.147 |
| w29 | 2 | -0.082833 | -0.196 |
| w30 | 18 | -0.07528 | 0.755 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 14 | -0.177182 | -23.166 |
| w7 | 12 | -0.120201 | -11.307 |
| w8 | 7 | -0.011485 | 7.958 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.06438 | 13.478 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.101857 | 7.306 |
| w14 | 4 | -0.17514 | -3.813 |
| w15 | 24 | -0.224013 | -29.607 |
| w16 | 7 | -0.026421 | -18.285 |
| w17 | 18 | -0.149412 | -16.737 |
| w18 | 14 | 0.039472 | -10.634 |
| w19 | 17 | 0.150374 | 28.17 |
| w20 | 8 | -0.040566 | 1.653 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.134405 | -10.639 |
| w25 | 21 | 0.050617 | 7.618 |
| w26 | 8 | 0.085297 | 5.645 |
| w27 | 7 | 0.005424 | -14.062 |
| w28 | 7 | 0.043788 | 10.709 |
| w29 | 27 | -0.016296 | -10.983 |
| w30 | 0 | -0.024361 | 0.0 |
| w31 | 9 | -0.069072 | -18.969 |
| w32 | 21 | -0.106512 | -29.22 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.077913 | 18.955 |
| w22 | 0 | -0.146388 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.002183 | -4.164 |
| w25 | 6 | -0.006288 | -1.569 |
| w26 | 2 | -0.054527 | -0.242 |
| w27 | 1 | 0.060672 | 6.452 |
| w28 | 17 | -0.146869 | -5.58 |
| w29 | 10 | -0.146667 | -4.729 |
| w30 | 20 | -0.069446 | 4.675 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.149276 | -34.343 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.010003 | 1.353 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.124006 | -0.782 |
| w23 | 9 | -0.051366 | -3.038 |
| w24 | 3 | -0.041302 | -3.337 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.002627 | 8.995 |
| w27 | 2 | -0.158518 | -4.455 |
| w28 | 9 | 0.036483 | 7.755 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.095218 | 11.062 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | 0.003449 | -0.881 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.045356 | -3.856 |
| w18 | 9 | -0.052933 | -2.272 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | -0.02947 | -6.29 |
| w22 | 16 | -0.037961 | -10.972 |
| w23 | 11 | 0.099395 | 19.334 |
| w24 | 3 | -0.107571 | -7.097 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.005693 | 6.408 |
| w27 | 6 | -0.049697 | -41.461 |
| w28 | 5 | -0.106108 | 0.57 |
| w29 | 9 | -0.073239 | -4.154 |
| w30 | 11 | -0.074398 | -2.507 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.011554 | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.118391 | 18.198 |
| w14 | 0 | -0.054776 | 0.0 |
| w15 | 11 | -0.173506 | -24.288 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.057477 | -6.983 |
| w18 | 12 | 0.047636 | 17.849 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.11637 | 8.57 |
| w23 | 7 | 0.033406 | 10.349 |
| w24 | 2 | -0.085708 | -1.828 |
| w25 | 7 | -0.059771 | -5.235 |
| w26 | 3 | -0.022508 | 0.656 |
| w27 | 0 | -0.069052 | 0.0 |
| w28 | 8 | -0.25957 | -23.188 |
| w29 | 10 | 0.000247 | -4.697 |
| w30 | 10 | -0.098982 | -0.643 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.013128 | -0.465 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | -0.115272 | -8.284 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.066391 | -0.771 |
| w11 | 2 | 0.033709 | 0.585 |
| w12 | 9 | -0.044388 | 1.037 |
| w13 | 7 | 0.06315 | 5.631 |
| w14 | 4 | -0.165415 | -0.126 |
| w15 | 22 | -0.066988 | -31.529 |
| w16 | 0 | None | 0.0 |
| w17 | 21 | -0.08079 | -10.172 |
| w18 | 14 | 0.186022 | 51.682 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.171928 | -13.977 |
| w23 | 9 | -0.011046 | -1.883 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.001313 | -13.405 |
| w26 | 15 | -0.075703 | -7.205 |
| w27 | 4 | -0.171047 | -8.131 |
| w28 | 9 | 0.03386 | 1.673 |
| w29 | 18 | -0.137249 | -24.949 |
| w30 | 11 | -0.129193 | -24.032 |
| w31 | 14 | -0.029899 | 2.711 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.168707 | 1.644 |
| w2 | 15 | -0.128543 | -8.224 |
| w3 | 12 | -0.020657 | -3.279 |
| w4 | 20 | 0.060513 | -20.575 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | -0.00889 | 3.237 |
| w8 | 8 | 0.072615 | 1.517 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.090976 | -2.364 |
| w11 | 10 | 0.03981 | 5.418 |
| w12 | 2 | -0.049922 | -2.789 |
| w13 | 11 | 0.087111 | 26.817 |
| w14 | 2 | -0.116359 | -2.846 |
| w15 | 8 | 0.073219 | 1.21 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | -0.066448 | -4.848 |
| w18 | 15 | 0.040703 | 8.929 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.292144 | -19.902 |
| w22 | 8 | -0.231149 | -23.805 |
| w23 | 30 | -0.021267 | -11.531 |
| w24 | 9 | -0.04846 | -6.581 |
| w25 | 13 | -0.057051 | -24.172 |
| w26 | 8 | -0.025241 | 3.734 |
| w27 | 12 | -0.095209 | -29.874 |
| w28 | 8 | -0.008466 | 5.083 |
| w29 | 10 | -0.060467 | -9.006 |
| w30 | 19 | -0.129491 | -7.921 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.00123 | -0.254 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.033986 | 3.101 |
| w8 | 8 | 0.082748 | 12.433 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | -0.071272 | -0.519 |
| w11 | 12 | -0.097941 | -39.623 |
| w12 | 14 | -0.062853 | 4.949 |
| w13 | 7 | 0.076813 | 13.778 |
| w14 | 8 | -0.175851 | -6.382 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 20 | -0.153637 | -23.649 |
| w18 | 18 | 0.013393 | 29.146 |
| w19 | 7 | 0.075746 | 9.718 |
| w20 | 16 | 0.02984 | -0.333 |
| w21 | 5 | -0.044598 | -1.973 |
| w22 | 14 | -0.054098 | -12.512 |
| w23 | 28 | -0.002192 | 0.204 |
| w24 | 9 | -0.024852 | 3.616 |
| w25 | 18 | -0.175939 | -27.996 |
| w26 | 3 | -0.330454 | -9.09 |
| w27 | 24 | -0.105485 | -31.917 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.016945 | -16.545 |
| w30 | 5 | -0.148389 | -12.208 |
| w31 | 12 | -0.085925 | -12.102 |
| w32 | 10 | -0.192078 | 3.214 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.040825 | -13.262 |
| w23 | 10 | -0.02371 | 4.866 |
| w24 | 0 | -0.194918 | 0.0 |
| w25 | 1 | None | -0.071 |
| w26 | 12 | -0.076416 | 7.074 |
| w27 | 3 | -0.09818 | -5.089 |
| w28 | 10 | 0.005393 | 5.675 |
| w29 | 9 | -0.156239 | -4.416 |
| w30 | 4 | -0.010423 | 6.894 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.224316 | -4.449 |
| w18 | 23 | -0.069135 | -10.466 |
| w19 | 2 | 0.000678 | 4.408 |
| w20 | 22 | -0.052469 | -5.703 |
| w21 | 2 | 0.067152 | -2.796 |
| w22 | 16 | -0.287577 | -38.012 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.100008 | -4.407 |
| w26 | 22 | -0.049906 | -35.79 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.026175 | 0.365 |
| w31 | 9 | 0.13784 | 10.738 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31043 coin-days, 5662 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 462 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.6 % | 217 | 35.0 | 49.5 | 279 | -0.166 % |
| choppy | 22.8 % | 282 | 21.5 | 25.0 | 4879 | -0.118 % |
| falling | 42.6 % | 218 | 57.5 | 60.7 | 504 | 0.053 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 439 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 229 | 61.0 | 60.6 | 2394 | -0.056 % |
| agitated | 31.5 % | 190 | 43.0 | 51.5 | 1818 | -0.141 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1450 | -0.141 % |

**Regime**: false changes 76 of 783 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.0 % | 116 | 20.0 | 29.4 | 143 | -0.073 % |
| rising agitated | 15.3 % | 121 | 28.0 | 39.3 | 49 | 0.153 % |
| choppy calm | 10.5 % | 156 | 19.0 | 21.0 | 2056 | -0.069 % |
| choppy agitated | 6.7 % | 109 | 19.0 | 19.1 | 1591 | -0.169 % |
| falling calm | 23.2 % | 163 | 28.0 | 44.2 | 195 | 0.090 % |
| falling agitated | 9.5 % | 98 | 28.5 | 30.2 | 178 | 0.036 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1450 | -0.141 % |
