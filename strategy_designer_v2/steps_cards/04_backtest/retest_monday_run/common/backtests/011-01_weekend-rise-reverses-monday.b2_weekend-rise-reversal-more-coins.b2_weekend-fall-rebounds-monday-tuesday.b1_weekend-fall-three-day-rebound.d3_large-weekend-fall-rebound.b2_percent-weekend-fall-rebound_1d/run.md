# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b2_percent-weekend-fall-rebound_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b2_percent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | 0.086231 | 5.449 |
| w2 | 8 | 0.064076 | -2.902 |
| w3 | 17 | 0.011466 | 23.024 |
| w4 | 4 | 0.012091 | 1.679 |
| w5 | 18 | 0.147535 | 38.848 |
| w6 | 11 | 0.129345 | 25.839 |
| w7 | 15 | -0.107812 | -8.0 |
| w8 | 3 | 0.05608 | -7.869 |
| w9 | 3 | -0.046145 | -1.982 |
| w10 | 13 | 0.066663 | 3.453 |
| w11 | 11 | 0.11428 | 23.247 |
| w12 | 9 | 0.170833 | 20.658 |
| w13 | 12 | 0.171134 | 16.776 |
| w14 | 17 | 0.113285 | 23.21 |
| w15 | 13 | -0.094034 | 4.294 |
| w16 | 16 | -0.04088 | 10.942 |
| w17 | 9 | 0.174854 | 6.548 |
| w18 | 6 | -0.19071 | -4.067 |
| w19 | 15 | 0.174492 | 18.777 |
| w20 | 12 | -0.324958 | -30.417 |
| w21 | 11 | 0.0119 | -14.041 |
| w22 | 7 | -0.02221 | 0.47 |
| w23 | 9 | -0.03576 | 1.414 |
| w24 | 7 | 0.066048 | 7.619 |
| w25 | 5 | 0.048465 | 4.695 |
| w26 | 11 | -0.064037 | -4.156 |
| w27 | 13 | -0.000836 | 13.719 |
| w28 | 14 | 0.04584 | 20.03 |
| w29 | 10 | -0.015995 | 3.928 |
| w30 | 8 | -0.163282 | -4.72 |
| w31 | 18 | 0.273194 | 22.502 |
| w32 | 9 | 0.067442 | -0.28 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | 0.025567 | 4.501 |
| w2 | 13 | 0.09755 | -3.806 |
| w3 | 11 | 0.047318 | 12.351 |
| w4 | 14 | 0.039969 | 9.181 |
| w5 | 14 | -0.1211 | 7.137 |
| w6 | 16 | 0.176861 | 16.857 |
| w7 | 10 | -0.118407 | -4.336 |
| w8 | 14 | 0.057817 | -9.424 |
| w9 | 5 | 0.006924 | -4.749 |
| w10 | 17 | 0.023984 | 7.367 |
| w11 | 16 | 0.082368 | 10.258 |
| w12 | 8 | 0.170314 | 14.17 |
| w13 | 15 | 0.076957 | 3.18 |
| w14 | 16 | 0.148758 | 14.339 |
| w15 | 10 | 0.023809 | -2.124 |
| w16 | 15 | -0.165403 | 5.209 |
| w17 | 9 | 0.399428 | 30.203 |
| w18 | 11 | -0.047895 | -2.225 |
| w19 | 15 | 0.075553 | 8.905 |
| w20 | 7 | -0.196302 | -0.672 |
| w21 | 17 | -0.01954 | 4.723 |
| w22 | 6 | -0.060883 | 4.021 |
| w23 | 9 | -0.050595 | -7.133 |
| w24 | 12 | -0.029505 | 4.66 |
| w25 | 11 | 0.213287 | 11.833 |
| w26 | 12 | -0.021423 | -2.928 |
| w27 | 19 | -0.009709 | 12.157 |
| w28 | 16 | -0.081188 | 7.738 |
| w29 | 8 | -0.025016 | 0.393 |
| w30 | 13 | -0.188529 | -7.099 |
| w31 | 23 | 0.081427 | 6.817 |
| w32 | 11 | -0.023852 | -5.628 |

- XRPUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7 (the coin's history is shorter than the plan's warm-up: 244 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.056024 | -6.757 |
| w9 | 4 | 0.070385 | -0.549 |
| w10 | 15 | 0.227532 | 3.687 |
| w11 | 11 | 0.109072 | 37.098 |
| w12 | 10 | -0.018515 | -3.793 |
| w13 | 15 | 0.104592 | 7.605 |
| w14 | 14 | 0.076555 | 2.563 |
| w15 | 10 | 0.127124 | -6.205 |
| w16 | 15 | -0.042219 | 5.308 |
| w17 | 10 | 0.255325 | 15.91 |
| w18 | 8 | -0.048568 | 2.904 |
| w19 | 16 | 0.001497 | -0.452 |
| w21 | 17 | 0.198561 | 6.601 |
| w22 | 13 | -0.004457 | 6.546 |
| w23 | 7 | -0.030623 | -2.104 |
| w24 | 12 | -0.016336 | 1.587 |
| w25 | 16 | 0.299151 | 14.573 |
| w26 | 19 | 0.04719 | 38.345 |
| w27 | 16 | 0.026014 | 13.451 |
| w28 | 20 | 0.032746 | 16.198 |
| w29 | 9 | 0.175127 | 8.267 |
| w30 | 6 | -0.164737 | -1.9 |
| w31 | 19 | 0.134192 | 6.047 |
| w32 | 12 | 0.003248 | -2.548 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 7 | 0.052345 | -6.063 |
| w9 | 6 | -0.164388 | -14.945 |
| w10 | 19 | 0.005213 | 3.865 |
| w11 | 9 | 0.076433 | -0.409 |
| w12 | 9 | 0.097501 | 0.036 |
| w13 | 15 | 0.086823 | 4.809 |
| w14 | 17 | 0.223308 | 15.481 |
| w15 | 9 | 0.096435 | 2.92 |
| w16 | 13 | 0.042993 | 8.999 |
| w17 | 8 | 0.362242 | 32.631 |
| w18 | 11 | -0.017301 | -1.437 |
| w19 | 13 | 0.059637 | 7.439 |
| w20 | 12 | -0.179547 | -26.175 |
| w21 | 16 | 0.066168 | -26.628 |
| w22 | 10 | 0.004622 | 0.937 |
| w23 | 13 | 0.186792 | 9.492 |
| w24 | 15 | 0.023878 | 12.37 |
| w25 | 17 | 0.051122 | -5.287 |
| w26 | 14 | 0.077532 | 1.846 |
| w27 | 15 | 0.142627 | 19.112 |
| w28 | 18 | -0.020431 | -3.182 |
| w29 | 11 | -0.037633 | 0.372 |
| w30 | 6 | -0.092344 | -7.695 |
| w31 | 18 | 0.148776 | 15.35 |
| w32 | 17 | 0.029794 | -10.464 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 12 | 0.044195 | 0.035 |
| w3 | 16 | -0.086823 | 9.976 |
| w4 | 10 | -0.16562 | -1.597 |
| w5 | 12 | 0.013665 | 16.758 |
| w6 | 13 | 0.2395 | 44.411 |
| w7 | 11 | -0.147829 | -6.97 |
| w8 | 8 | -0.012015 | -8.622 |
| w9 | 4 | -0.015404 | -1.575 |
| w10 | 18 | 0.120099 | 4.042 |
| w11 | 12 | 0.045283 | 11.024 |
| w12 | 9 | 0.204915 | 13.079 |
| w13 | 13 | 0.117658 | 8.79 |
| w14 | 15 | 0.106134 | 13.202 |
| w15 | 7 | -0.092867 | -7.343 |
| w16 | 14 | 0.005498 | 16.352 |
| w17 | 5 | 0.31916 | 17.259 |
| w18 | 9 | -0.080277 | -0.923 |
| w19 | 15 | 0.144342 | 18.715 |
| w20 | 10 | -0.17955 | -26.067 |
| w21 | 13 | 0.043764 | -18.406 |
| w22 | 9 | -0.044961 | 6.215 |
| w23 | 8 | -0.023837 | -2.199 |
| w24 | 13 | -0.072081 | 3.394 |
| w25 | 8 | 0.077682 | 7.983 |
| w26 | 11 | 0.03921 | -3.789 |
| w27 | 16 | 0.106225 | 10.549 |
| w28 | 22 | -0.034213 | 0.549 |
| w29 | 8 | 0.11255 | 7.037 |
| w30 | 5 | -0.133557 | -4.73 |
| w31 | 17 | 0.241103 | 15.224 |
| w32 | 8 | 0.052849 | -6.226 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 9 | 0.027856 | -2.774 |
| w13 | 14 | 0.097464 | 10.846 |
| w14 | 19 | 0.137583 | 26.918 |
| w15 | 9 | 0.024882 | -0.662 |
| w16 | 12 | -0.067707 | 16.302 |
| w17 | 6 | 0.202051 | 26.557 |
| w18 | 9 | -0.129289 | -8.76 |
| w19 | 15 | -0.021862 | 8.895 |
| w20 | 10 | -0.098726 | -2.351 |
| w21 | 15 | 0.033356 | -22.44 |
| w22 | 11 | -0.04781 | 4.61 |
| w23 | 14 | 0.034664 | 6.762 |
| w24 | 14 | 0.065157 | 6.491 |
| w25 | 18 | 0.225254 | 17.448 |
| w26 | 20 | 0.064564 | 6.383 |
| w27 | 18 | -0.088817 | 16.499 |
| w28 | 22 | -0.004403 | 5.206 |
| w29 | 7 | 0.053133 | 0.858 |
| w30 | 6 | -0.097591 | -6.113 |
| w31 | 21 | 0.16968 | 13.821 |
| w32 | 14 | 0.018209 | -6.934 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 17 | 0.04223 | -7.544 |
| w14 | 14 | -0.108659 | 1.301 |
| w15 | 11 | -0.033613 | -12.112 |
| w16 | 12 | 0.032156 | 7.667 |
| w17 | 9 | 0.072047 | 5.302 |
| w18 | 12 | -0.028973 | 8.378 |
| w19 | 21 | 0.236738 | 16.003 |
| w20 | 12 | -0.126301 | -9.558 |
| w21 | 14 | 0.085417 | -17.865 |
| w22 | 8 | -0.038197 | 1.484 |
| w23 | 7 | 0.046277 | 1.637 |
| w24 | 11 | -0.017011 | -0.883 |
| w25 | 15 | 0.144269 | 12.134 |
| w26 | 15 | 0.120192 | -11.176 |
| w27 | 14 | 0.12502 | 17.153 |
| w28 | 19 | -0.047778 | -1.463 |
| w29 | 11 | -0.025823 | 1.156 |
| w30 | 11 | -0.075416 | -5.699 |
| w31 | 26 | 0.125493 | 3.12 |
| w32 | 13 | 0.05839 | -4.338 |

- ALGOUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 9 | -0.181441 | -9.967 |
| w17 | 8 | 0.235108 | 17.741 |
| w18 | 8 | -0.080484 | -5.023 |
| w19 | 19 | 0.155058 | 4.356 |
| w20 | 9 | -0.142047 | -10.749 |
| w21 | 12 | 0.032535 | -16.209 |
| w22 | 8 | -0.038209 | 11.862 |
| w23 | 10 | 0.089978 | -0.812 |
| w24 | 10 | -0.043457 | 2.095 |
| w25 | 14 | 0.211379 | 22.981 |
| w26 | 16 | 0.14902 | 6.743 |
| w27 | 16 | 0.058872 | 26.07 |
| w28 | 23 | 0.065243 | 5.581 |
| w29 | 8 | 0.049769 | 1.463 |
| w30 | 8 | -0.15532 | -3.173 |
| w31 | 21 | 0.125886 | 12.089 |
| w32 | 14 | 0.040047 | -3.178 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 13 | -0.166609 | -3.59 |
| w17 | 8 | 0.270928 | 20.75 |
| w18 | 8 | -0.063677 | 0.833 |
| w19 | 12 | -0.016131 | 1.72 |
| w20 | 7 | 0.00847 | 1.787 |
| w21 | 14 | 0.011985 | -11.231 |
| w22 | 3 | 0.021203 | 0.445 |
| w23 | 16 | -0.102308 | -6.934 |
| w24 | 6 | -0.14207 | 4.527 |
| w25 | 11 | -0.062931 | -5.564 |
| w26 | 13 | 0.036059 | 9.899 |
| w27 | 11 | -0.074258 | -5.924 |
| w28 | 18 | 0.08159 | 11.711 |
| w29 | 7 | 0.162818 | 3.01 |
| w30 | 3 | -0.021999 | -2.717 |
| w31 | 14 | -0.008032 | 1.302 |
| w32 | 4 | -0.075802 | -2.4 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.267607 | 12.211 |
| w18 | 11 | -0.10364 | 4.127 |
| w19 | 15 | 0.040132 | 7.84 |
| w20 | 9 | -0.097545 | -9.012 |
| w21 | 14 | 0.03435 | -13.102 |
| w22 | 11 | -0.049994 | 0.733 |
| w23 | 10 | 0.001231 | -5.334 |
| w24 | 9 | -0.039494 | -4.589 |
| w25 | 14 | 0.194256 | 15.369 |
| w26 | 16 | -0.059995 | -6.839 |
| w27 | 16 | 0.076564 | 12.991 |
| w28 | 20 | -0.040616 | -10.343 |
| w29 | 10 | 0.02189 | 2.148 |
| w30 | 14 | -0.086029 | -5.116 |
| w31 | 19 | 0.032168 | 0.311 |
| w32 | 15 | 0.100029 | -3.689 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.049343 | -19.545 |
| w22 | 9 | -0.061957 | 3.449 |
| w23 | 12 | 0.035299 | -0.626 |
| w24 | 15 | -0.098467 | -3.772 |
| w25 | 16 | 0.184625 | 15.016 |
| w26 | 16 | 0.038853 | -0.131 |
| w27 | 14 | 0.024809 | 9.1 |
| w28 | 22 | -0.011977 | 5.687 |
| w29 | 10 | -0.042374 | 1.21 |
| w30 | 5 | -0.126007 | -0.736 |
| w31 | 20 | 0.1407 | 8.716 |
| w32 | 17 | 0.094371 | 5.995 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 19 | 0.065705 | -1.794 |
| w24 | 13 | 0.038892 | 19.28 |
| w25 | 15 | 0.136379 | 25.316 |
| w26 | 17 | -0.004636 | -1.986 |
| w27 | 16 | 0.140893 | 9.106 |
| w28 | 18 | -0.026535 | -9.862 |
| w29 | 11 | 0.032773 | 2.75 |
| w30 | 9 | -0.10386 | 1.205 |
| w31 | 19 | 0.102318 | 3.761 |
| w32 | 15 | 0.128126 | 8.535 |

- SUIUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 17 | 0.143448 | 15.983 |
| w27 | 8 | 0.007516 | 5.481 |
| w28 | 20 | 0.060708 | 16.038 |
| w29 | 8 | 0.191663 | 3.773 |
| w30 | 7 | -0.155116 | -6.493 |
| w31 | 21 | 0.136736 | -0.017 |
| w32 | 16 | 0.094533 | -0.904 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 16 | 0.032684 | 15.77 |
| w7 | 10 | -0.078741 | -3.668 |
| w8 | 11 | 0.043687 | -5.919 |
| w9 | 7 | -0.055796 | -2.835 |
| w10 | 17 | 0.054172 | 0.258 |
| w11 | 11 | 0.021645 | 21.65 |
| w12 | 13 | 0.066543 | -8.74 |
| w13 | 9 | 0.143601 | 9.071 |
| w14 | 19 | -0.015807 | 16.391 |
| w15 | 9 | 0.174243 | 5.838 |
| w16 | 12 | -0.091913 | 0.799 |
| w17 | 10 | 0.220732 | 18.853 |
| w18 | 5 | -0.07956 | -4.085 |
| w19 | 13 | 0.095737 | 28.904 |
| w20 | 6 | 0.059255 | -3.159 |
| w21 | 13 | 0.084313 | -24.397 |
| w22 | 12 | -0.091287 | -2.928 |
| w23 | 12 | 0.008668 | -8.142 |
| w24 | 13 | -0.04698 | -1.2 |
| w25 | 19 | 0.113969 | 3.143 |
| w26 | 12 | -0.029607 | 16.152 |
| w27 | 10 | -0.057095 | -6.447 |
| w28 | 18 | -0.005224 | -0.687 |
| w29 | 9 | 0.03107 | 3.927 |
| w30 | 7 | -0.136323 | -10.923 |
| w31 | 17 | 0.103466 | 6.899 |
| w32 | 5 | 0.056891 | 0.292 |

- XMRUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 11 | -0.114159 | -3.646 |
| w8 | 9 | 0.037843 | -6.875 |
| w9 | 6 | 0.032279 | -0.852 |
| w10 | 14 | 0.113191 | 7.998 |
| w11 | 11 | 0.098097 | 14.237 |
| w12 | 12 | 0.174082 | 21.836 |
| w13 | 13 | 0.168853 | 11.114 |
| w14 | 18 | 0.137102 | 15.954 |
| w15 | 9 | 0.134663 | 5.27 |
| w16 | 13 | 0.062399 | 34.331 |
| w17 | 9 | 0.021113 | 3.765 |
| w18 | 6 | -0.15974 | -1.573 |
| w19 | 13 | 0.064824 | 4.934 |
| w20 | 5 | -0.198191 | -7.502 |
| w21 | 15 | 0.010983 | -3.05 |
| w22 | 3 | -0.078764 | 0.615 |
| w23 | 3 | -0.017903 | -1.367 |
| w24 | 9 | 0.037131 | 2.512 |
| w25 | 8 | 0.050838 | 3.866 |
| w26 | 8 | 0.06968 | 3.535 |
| w27 | 9 | -0.014359 | -14.229 |
| w28 | 15 | 0.040391 | 16.332 |
| w29 | 4 | 0.10514 | -2.095 |
| w30 | 9 | -0.019032 | 4.098 |
| w31 | 19 | 0.070398 | 3.207 |
| w32 | 6 | -0.007047 | 1.95 |

- CRVUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.144213 | 21.398 |
| w19 | 18 | 0.032798 | 9.269 |
| w20 | 10 | 0.072631 | 3.219 |
| w21 | 16 | 0.055951 | -13.591 |
| w22 | 11 | 0.143443 | 8.022 |
| w23 | 9 | -0.204297 | -8.338 |
| w24 | 7 | -0.157912 | -3.856 |
| w25 | 15 | 0.250319 | 25.103 |
| w26 | 20 | 0.171502 | 14.012 |
| w27 | 17 | 0.062056 | 18.174 |
| w28 | 20 | 0.098657 | 17.873 |
| w29 | 12 | 0.021455 | -2.009 |
| w30 | 11 | -0.149218 | -7.602 |
| w31 | 20 | 0.154188 | 8.311 |
| w32 | 13 | 0.152155 | 2.838 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.102826 | 6.529 |
| w19 | 20 | 0.005429 | 13.537 |
| w20 | 13 | -0.154581 | -13.751 |
| w21 | 17 | 0.126153 | -31.215 |
| w22 | 13 | 0.075595 | 5.224 |
| w23 | 10 | -0.200311 | -9.894 |
| w24 | 15 | -0.114843 | -3.774 |
| w25 | 18 | 0.167812 | 29.255 |
| w26 | 14 | 0.181764 | 34.166 |
| w27 | 14 | 0.092181 | 27.343 |
| w28 | 18 | 0.122085 | 3.089 |
| w29 | 10 | 0.112336 | 5.055 |
| w30 | 10 | -0.160679 | -9.421 |
| w31 | 20 | 0.20057 | 23.769 |
| w32 | 15 | -0.005341 | -1.515 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 15 | -0.186376 | -15.498 |
| w21 | 14 | 0.21381 | 3.605 |
| w22 | 10 | -0.068115 | 9.121 |
| w23 | 15 | -0.006068 | 4.542 |
| w24 | 11 | -0.038939 | 1.13 |
| w25 | 12 | 0.274996 | 7.147 |
| w26 | 20 | 0.17219 | 11.942 |
| w27 | 11 | 0.038985 | 19.683 |
| w28 | 18 | 0.058001 | 4.78 |
| w29 | 12 | 0.086159 | 6.391 |
| w30 | 13 | -0.137338 | -6.68 |
| w31 | 19 | 0.06772 | -1.583 |
| w32 | 21 | 0.163543 | 6.177 |

- LDOUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | -0.054386 | 0.75 |
| w24 | 9 | -0.041902 | -0.651 |
| w25 | 14 | 0.13037 | 22.937 |
| w26 | 17 | 0.068247 | -0.993 |
| w27 | 13 | 0.164796 | 17.667 |
| w28 | 19 | 0.076972 | 9.743 |
| w29 | 10 | -0.099899 | -5.09 |
| w30 | 10 | -0.113023 | -2.353 |
| w31 | 22 | 0.172755 | 22.939 |
| w32 | 15 | 0.148918 | 1.74 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 22 | 0.075079 | 18.406 |
| w29 | 10 | 0.021839 | 1.92 |
| w30 | 9 | -0.120927 | -10.229 |
| w31 | 21 | 0.137559 | 12.797 |
| w32 | 8 | -0.040648 | 0.835 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 16 | 0.067735 | -2.376 |
| w19 | 11 | -0.070259 | -2.3 |
| w20 | 11 | -0.058974 | -8.209 |
| w21 | 13 | 0.008276 | -22.328 |
| w22 | 8 | -0.058236 | 2.373 |
| w23 | 10 | -0.153173 | -8.93 |
| w24 | 10 | -0.07923 | -3.13 |
| w25 | 15 | 0.0876 | -1.179 |
| w26 | 13 | 0.198505 | 6.498 |
| w27 | 18 | 0.089531 | 14.052 |
| w28 | 16 | -0.004432 | -1.591 |
| w29 | 10 | 0.059949 | 2.96 |
| w30 | 12 | -0.058473 | -7.992 |
| w31 | 22 | 0.119772 | 7.789 |
| w32 | 21 | 0.109232 | 4.528 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.098489 | -0.313 |
| w19 | 14 | -0.009531 | 5.87 |
| w20 | 12 | -0.01592 | -8.724 |
| w21 | 8 | 0.010695 | -32.325 |
| w22 | 11 | -0.045607 | 3.223 |
| w23 | 12 | -0.062338 | -3.728 |
| w24 | 12 | -0.088175 | 4.295 |
| w25 | 16 | 0.082862 | 6.503 |
| w26 | 18 | 0.072681 | 1.013 |
| w27 | 10 | 0.156488 | 22.868 |
| w28 | 16 | 0.03556 | 1.92 |
| w29 | 10 | 0.094588 | 5.809 |
| w30 | 13 | -0.084862 | -7.606 |
| w31 | 23 | 0.096517 | 1.464 |
| w32 | 18 | 0.136361 | 1.152 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 8 | 0.182506 | 0.689 |
| w30 | 13 | -0.086624 | -9.006 |
| w31 | 17 | 0.137473 | 3.159 |
| w32 | 9 | 0.021521 | 0.322 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | 0.146122 | 11.894 |
| w16 | 15 | -0.052723 | 2.492 |
| w17 | 10 | 0.007614 | 4.106 |
| w18 | 9 | -0.037313 | 0.252 |
| w19 | 15 | 0.071598 | 4.097 |
| w20 | 11 | -0.267836 | -10.827 |
| w21 | 17 | -0.023622 | -15.915 |
| w22 | 10 | 0.241514 | 5.224 |
| w23 | 11 | -0.00879 | -8.476 |
| w24 | 18 | -0.040617 | -2.044 |
| w25 | 14 | 0.060283 | -3.77 |
| w26 | 19 | 0.105526 | 1.279 |
| w27 | 14 | 0.006516 | 17.686 |
| w28 | 24 | -0.007719 | 1.034 |
| w29 | 11 | -0.042328 | 1.952 |
| w30 | 8 | -0.196345 | -4.817 |
| w31 | 18 | 0.015872 | 4.221 |
| w32 | 11 | 0.036141 | -3.487 |

- PEPEUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25 (the coin's history is shorter than the plan's warm-up: 244 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 16 | 0.13155 | 12.251 |
| w27 | 12 | 0.008766 | 13.541 |
| w28 | 22 | 0.039357 | 3.926 |
| w29 | 9 | -0.02378 | -0.366 |
| w30 | 8 | -0.098363 | -5.674 |
| w31 | 24 | 0.104382 | 5.369 |
| w32 | 18 | 0.093303 | 3.171 |

