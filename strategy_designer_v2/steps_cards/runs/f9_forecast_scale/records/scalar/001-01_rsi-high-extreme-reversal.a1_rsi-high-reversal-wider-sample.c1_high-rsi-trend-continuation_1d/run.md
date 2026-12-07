# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 47 | -0.037274 | 0.685 |
| w2 | 25 | 0.164414 | 84.948 |
| w3 | 53 | -0.006347 | 90.812 |
| w4 | 33 | -0.010341 | 5.66 |
| w5 | 41 | 0.040227 | 98.793 |
| w6 | 43 | 0.095386 | 107.499 |
| w7 | 26 | -0.026046 | -4.968 |
| w8 | 19 | 0.074245 | 4.883 |
| w9 | 13 | -0.083267 | -11.668 |
| w10 | 33 | 0.066941 | 36.528 |
| w11 | 47 | 0.103012 | 52.489 |
| w12 | 16 | -0.017334 | -3.49 |
| w13 | 38 | 0.009642 | 14.664 |
| w14 | 34 | -0.016065 | 19.164 |
| w15 | 32 | 0.09811 | 141.038 |
| w16 | 46 | -0.008843 | 23.781 |
| w17 | 28 | 0.088208 | 13.36 |
| w18 | 33 | 0.057804 | 7.695 |
| w19 | 24 | -0.021482 | -6.561 |
| w20 | 17 | 0.010235 | -4.288 |
| w21 | 20 | -0.127736 | -17.641 |
| w22 | 37 | 0.021099 | 64.515 |
| w23 | 21 | 0.060331 | 6.213 |
| w24 | 35 | 0.018215 | 50.163 |
| w25 | 31 | 0.120691 | 56.503 |
| w26 | 28 | -0.071514 | -9.076 |
| w27 | 42 | 0.010307 | 56.047 |
| w28 | 19 | -0.008634 | -2.19 |
| w29 | 44 | 0.034454 | 12.637 |
| w30 | 17 | -0.000719 | -7.878 |
| w31 | 36 | -0.012294 | -8.545 |
| w32 | 27 | 0.157146 | 29.131 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | -0.103532 | -14.678 |
| w2 | 24 | 0.100921 | 27.426 |
| w3 | 31 | -0.161079 | -29.334 |
| w4 | 36 | 0.100159 | 69.375 |
| w5 | 61 | -0.002172 | 39.643 |
| w6 | 28 | 0.131048 | 112.825 |
| w7 | 28 | -0.088925 | -10.663 |
| w8 | 11 | 0.013277 | -2.702 |
| w9 | 19 | -0.164797 | -13.1 |
| w10 | 40 | -0.060626 | 20.14 |
| w11 | 33 | 0.04224 | 4.203 |
| w12 | 17 | -0.018575 | -4.393 |
| w13 | 37 | 0.018622 | 18.13 |
| w14 | 43 | -0.090245 | -1.487 |
| w15 | 44 | -0.011092 | 24.009 |
| w16 | 53 | -0.040119 | 11.974 |
| w17 | 27 | 0.056702 | 6.342 |
| w18 | 35 | 0.008929 | -2.072 |
| w19 | 21 | -0.012407 | -7.412 |
| w20 | 24 | -0.032199 | -8.097 |
| w21 | 38 | -0.07348 | -10.567 |
| w22 | 49 | -0.064123 | -4.056 |
| w23 | 31 | -0.130133 | -21.939 |
| w24 | 34 | -0.110379 | -12.571 |
| w25 | 34 | 0.003136 | 8.975 |
| w26 | 18 | -0.168144 | -10.944 |
| w27 | 47 | -0.017778 | 20.504 |
| w28 | 35 | -0.142088 | -18.139 |
| w29 | 45 | 0.010952 | 15.039 |
| w30 | 19 | -0.182873 | -27.059 |
| w31 | 22 | -0.048936 | -9.855 |
| w32 | 24 | 0.044662 | 1.434 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 201 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 18 | 0.072169 | 5.903 |
| w8 | 8 | -0.019321 | -2.426 |
| w9 | 26 | 0.028526 | 3.156 |
| w10 | 17 | -0.136053 | -17.409 |
| w11 | 31 | 0.002287 | 1.945 |
| w12 | 27 | -0.084434 | -11.633 |
| w13 | 34 | 0.00651 | 8.003 |
| w14 | 37 | 0.055286 | 32.764 |
| w15 | 32 | 0.206202 | 139.231 |
| w16 | 39 | 0.026495 | 65.176 |
| w17 | 28 | 0.038211 | 13.879 |
| w18 | 31 | -0.11213 | -16.077 |
| w19 | 27 | -0.075426 | -12.557 |
| w21 | 5 | -0.024696 | -4.366 |
| w22 | 34 | -0.088147 | -4.856 |
| w23 | 18 | -0.070344 | -6.464 |
| w24 | 30 | 0.010093 | 16.807 |
| w25 | 28 | -0.052397 | -8.2 |
| w26 | 23 | 0.026066 | 10.494 |
| w27 | 27 | 0.344225 | 296.614 |
| w28 | 27 | -0.120262 | -11.918 |
| w29 | 32 | 0.099645 | 36.662 |
| w30 | 15 | -0.060919 | -6.856 |
| w31 | 24 | -0.018956 | -6.531 |
| w32 | 15 | 0.113226 | 15.852 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 15 | 0.020602 | -3.686 |
| w9 | 18 | 0.027302 | -2.939 |
| w10 | 22 | 0.094789 | 41.851 |
| w11 | 24 | -0.04427 | -7.52 |
| w12 | 24 | 0.019516 | -2.827 |
| w13 | 29 | 0.04064 | 34.763 |
| w14 | 40 | -0.12371 | -10.513 |
| w15 | 42 | -0.10483 | -17.64 |
| w16 | 46 | 0.054679 | 47.935 |
| w17 | 32 | 0.019116 | 5.067 |
| w18 | 28 | -0.070873 | -14.714 |
| w19 | 18 | 0.018152 | -5.312 |
| w20 | 17 | -0.029442 | -5.676 |
| w21 | 32 | -0.18759 | -20.383 |
| w22 | 36 | 0.010434 | 12.91 |
| w23 | 17 | 0.221254 | 67.552 |
| w24 | 34 | -0.152601 | -21.151 |
| w25 | 40 | 0.106325 | 69.314 |
| w26 | 20 | -0.091155 | -10.334 |
| w27 | 44 | -0.022031 | 1.797 |
| w28 | 17 | -0.072084 | -10.465 |
| w29 | 73 | -0.209546 | -12.515 |
| w30 | 51 | -0.218599 | -25.456 |
| w31 | 16 | -0.050976 | -8.942 |
| w32 | 14 | 0.0322 | 2.923 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 29 | -0.007532 | 3.546 |
| w3 | 28 | 0.046433 | -2.739 |
| w4 | 47 | 0.007205 | 184.667 |
| w5 | 38 | 0.148327 | 117.599 |
| w6 | 37 | -0.011502 | 35.381 |
| w7 | 28 | 0.102895 | 22.767 |
| w8 | 14 | 0.029336 | -2.466 |
| w9 | 14 | -0.054588 | -4.524 |
| w10 | 32 | -0.019619 | 1.471 |
| w11 | 31 | 0.118292 | 31.54 |
| w12 | 22 | -0.038374 | -6.97 |
| w13 | 41 | 0.03306 | 42.959 |
| w14 | 51 | -0.025622 | 53.528 |
| w15 | 46 | -0.033658 | 16.012 |
| w16 | 52 | -0.052401 | 57.402 |
| w17 | 26 | 0.112557 | 54.103 |
| w18 | 44 | -0.055698 | -10.9 |
| w19 | 17 | 0.038283 | -0.67 |
| w20 | 17 | 0.030595 | -0.535 |
| w21 | 16 | -0.028371 | -7.267 |
| w22 | 46 | -0.046055 | 20.566 |
| w23 | 28 | -0.1945 | -22.63 |
| w24 | 35 | -0.015612 | 25.2 |
| w25 | 23 | 0.143667 | 62.504 |
| w26 | 16 | -0.003287 | -4.261 |
| w27 | 40 | -0.018718 | 12.345 |
| w28 | 5 | -0.055899 | -3.421 |
| w29 | 40 | -0.016188 | 56.817 |
| w30 | 16 | -0.082335 | -7.698 |
| w31 | 33 | -0.063503 | -15.358 |
| w32 | 31 | 0.095405 | 20.597 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 30 | -0.110013 | -13.863 |
| w12 | 25 | -0.063179 | -8.043 |
| w13 | 36 | 0.066964 | 39.512 |
| w14 | 51 | -0.014204 | 39.742 |
| w15 | 44 | -0.026977 | 5.276 |
| w16 | 48 | 0.093325 | 96.64 |
| w17 | 24 | 0.064533 | 58.398 |
| w18 | 9 | -0.125703 | -11.884 |
| w19 | 15 | 0.050803 | 2.792 |
| w20 | 25 | -0.056097 | -12.351 |
| w21 | 12 | -0.158411 | -12.427 |
| w22 | 43 | -0.042303 | 11.616 |
| w23 | 13 | -0.239882 | -12.776 |
| w24 | 31 | 0.138639 | 144.999 |
| w25 | 23 | 0.107615 | 13.535 |
| w26 | 18 | -0.070396 | -8.341 |
| w27 | 29 | 0.232794 | 147.497 |
| w28 | 17 | -0.162846 | -13.837 |
| w29 | 32 | 0.011433 | 9.579 |
| w30 | 12 | -0.0397 | -7.398 |
| w31 | 11 | -0.169491 | -8.254 |
| w32 | 25 | 0.03116 | 0.018 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 32 | -0.046204 | -13.992 |
| w14 | 45 | -0.024832 | 44.427 |
| w15 | 35 | -0.090398 | -11.348 |
| w16 | 53 | -0.024745 | 31.545 |
| w17 | 32 | 0.033127 | 16.866 |
| w18 | 46 | -0.161981 | -19.391 |
| w19 | 31 | -0.067912 | -14.103 |
| w20 | 36 | -0.052654 | -11.187 |
| w21 | 21 | -0.046863 | -11.428 |
| w22 | 40 | -0.006334 | 2.131 |
| w23 | 9 | -0.121365 | -6.711 |
| w24 | 37 | -0.049827 | 16.251 |
| w25 | 20 | 0.106832 | 15.298 |
| w26 | 7 | -0.183632 | -3.57 |
| w27 | 28 | 0.126329 | 47.923 |
| w28 | 16 | -0.09757 | -6.999 |
| w29 | 33 | -0.082555 | -16.724 |
| w30 | 7 | -0.015515 | -4.23 |
| w31 | 38 | -0.009144 | -5.841 |
| w32 | 35 | -0.084615 | -19.293 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 26 | -0.113602 | -17.642 |
| w16 | 57 | 0.016257 | 55.545 |
| w17 | 32 | -0.087992 | -16.168 |
| w18 | 38 | -0.029939 | 4.933 |
| w19 | 12 | 0.004026 | -6.576 |
| w20 | 19 | -0.072391 | -10.78 |
| w21 | 13 | 0.025622 | -7.76 |
| w22 | 36 | -0.081839 | -9.578 |
| w23 | 4 | -0.098597 | -3.537 |
| w24 | 40 | 0.052485 | 73.762 |
| w25 | 31 | 0.109754 | 18.071 |
| w26 | 15 | -0.034937 | -6.288 |
| w27 | 30 | 0.233166 | 144.792 |
| w28 | 16 | -0.035546 | -5.21 |
| w29 | 31 | 0.055874 | 16.008 |
| w30 | 6 | -0.169232 | -5.745 |
| w31 | 30 | 0.009665 | -2.484 |
| w32 | 26 | -0.038281 | -10.023 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 53 | -0.01767 | 60.358 |
| w17 | 23 | 0.062307 | 14.324 |
| w18 | 34 | -0.111748 | -20.642 |
| w19 | 16 | -0.009846 | -5.427 |
| w20 | 47 | -0.117787 | -15.279 |
| w21 | 28 | -0.166426 | -18.618 |
| w22 | 49 | -0.078331 | -0.906 |
| w23 | 36 | -0.056593 | -1.855 |
| w24 | 48 | -0.082363 | 26.124 |
| w25 | 27 | 0.113035 | 33.256 |
| w26 | 44 | 0.06556 | 40.66 |
| w27 | 51 | 0.094752 | 189.223 |
| w28 | 42 | -0.244288 | -27.393 |
| w29 | 64 | -0.030015 | 40.543 |
| w30 | 17 | -0.133428 | -7.774 |
| w31 | 47 | -0.000795 | 17.449 |
| w32 | 37 | 0.07925 | 9.43 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 30 | 0.017322 | 7.497 |
| w18 | 32 | -0.049782 | -10.787 |
| w19 | 19 | 0.021544 | -3.992 |
| w20 | 19 | 0.019537 | -2.578 |
| w21 | 11 | -0.119263 | -15.219 |
| w22 | 39 | -0.047754 | 5.371 |
| w23 | 20 | -0.121182 | -12.736 |
| w24 | 44 | 0.029954 | 32.722 |
| w25 | 18 | 0.133206 | 23.897 |
| w26 | 18 | -0.139166 | -11.579 |
| w27 | 31 | 0.1527 | 59.664 |
| w28 | 13 | -0.079261 | -6.093 |
| w29 | 26 | -0.017551 | -7.099 |
| w30 | 20 | -0.015176 | -10.239 |
| w31 | 18 | -0.126086 | -9.481 |
| w32 | 19 | -0.033896 | -7.329 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | -0.044966 | -6.976 |
| w22 | 41 | 0.027576 | 26.039 |
| w23 | 13 | -0.058569 | -5.606 |
| w24 | 36 | 0.214616 | 149.091 |
| w25 | 33 | 0.048059 | 4.831 |
| w26 | 20 | -0.075875 | -9.206 |
| w27 | 42 | 0.049319 | 35.491 |
| w28 | 15 | -0.042604 | -5.973 |
| w29 | 40 | -0.029503 | -3.271 |
| w30 | 13 | 0.07844 | 5.741 |
| w31 | 24 | -0.106507 | -12.206 |
| w32 | 14 | 0.058039 | 4.385 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | -0.109668 | -7.033 |
| w24 | 34 | 0.082074 | 102.518 |
| w25 | 39 | 0.100589 | 46.406 |
| w26 | 36 | -0.057129 | -9.534 |
| w27 | 36 | 0.042873 | 17.032 |
| w28 | 13 | -0.076959 | -5.861 |
| w29 | 32 | 0.004258 | -1.449 |
| w30 | 24 | -0.032723 | -8.308 |
| w31 | 42 | -0.079437 | -10.699 |
| w32 | 32 | 0.057374 | 40.01 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 44 | -0.022994 | 1.527 |
| w26 | 23 | -0.081982 | -6.751 |
| w27 | 45 | -0.045128 | 58.753 |
| w28 | 14 | 0.096182 | 10.807 |
| w29 | 33 | -0.005534 | -0.807 |
| w30 | 15 | -0.038845 | -9.672 |
| w31 | 24 | -0.01072 | -7.185 |
| w32 | 21 | 0.073217 | 19.172 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 42 | -0.027412 | 7.372 |
| w7 | 26 | -0.015152 | -0.842 |
| w8 | 18 | -0.058086 | -9.017 |
| w9 | 17 | -0.038789 | -10.898 |
| w10 | 32 | 0.030754 | 8.862 |
| w11 | 39 | 0.044025 | 3.445 |
| w12 | 9 | -0.149961 | -9.296 |
| w13 | 35 | 0.118388 | 62.432 |
| w14 | 54 | -0.086915 | 11.423 |
| w15 | 35 | -0.12068 | -19.005 |
| w16 | 45 | 0.038139 | 60.557 |
| w17 | 30 | 0.037636 | 4.391 |
| w18 | 31 | -0.039547 | -8.646 |
| w19 | 27 | -0.003122 | -3.347 |
| w20 | 16 | 0.040308 | 0.146 |
| w21 | 12 | -0.101453 | -8.288 |
| w22 | 41 | -0.144618 | -21.523 |
| w23 | 17 | -0.108018 | -7.826 |
| w24 | 54 | -0.128841 | -16.996 |
| w25 | 24 | 0.085328 | 9.961 |
| w26 | 36 | 0.066406 | 27.552 |
| w27 | 38 | -0.077065 | 3.08 |
| w28 | 20 | -0.096306 | -10.001 |
| w29 | 41 | -0.007344 | 0.895 |
| w30 | 45 | 0.126437 | 167.456 |
| w31 | 26 | -0.006418 | -3.349 |
| w32 | 41 | 0.078335 | 61.482 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 23 | 0.133256 | 101.806 |
| w7 | 31 | -0.040528 | -6.433 |
| w8 | 15 | -0.083521 | -5.412 |
| w9 | 17 | -0.047528 | -11.826 |
| w10 | 45 | -0.039061 | 8.957 |
| w11 | 52 | -0.009508 | 0.265 |
| w12 | 14 | -0.074844 | -8.539 |
| w13 | 38 | 0.032761 | 32.326 |
| w14 | 50 | -0.124275 | 11.324 |
| w15 | 59 | -0.110472 | -2.529 |
| w16 | 42 | 0.014586 | 47.833 |
| w17 | 34 | 0.005474 | -1.07 |
| w18 | 35 | -0.184281 | -22.772 |
| w19 | 56 | -0.115293 | -19.913 |
| w20 | 29 | -0.010788 | -4.553 |
| w21 | 37 | -0.151282 | -24.087 |
| w22 | 39 | -0.035761 | -5.474 |
| w23 | 20 | 0.107873 | 10.963 |
| w24 | 53 | -0.125425 | -12.696 |
| w25 | 26 | -0.165509 | -32.457 |
| w26 | 36 | -0.022694 | 10.592 |
| w27 | 47 | -0.054505 | -10.718 |
| w28 | 49 | -0.025924 | 15.998 |
| w29 | 16 | 0.166189 | 46.229 |
| w30 | 64 | -0.175277 | -8.319 |
| w31 | 28 | 0.063385 | 15.271 |
| w32 | 37 | 0.042426 | 45.276 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 37 | -0.145916 | -23.335 |
| w18 | 53 | -0.140401 | -12.756 |
| w19 | 16 | -0.064748 | -13.928 |
| w20 | 27 | -0.071042 | -8.568 |
| w21 | 15 | -0.199946 | -20.369 |
| w22 | 28 | 0.074558 | 30.334 |
| w23 | 13 | -0.014225 | -5.155 |
| w24 | 40 | -0.142682 | -12.401 |
| w25 | 19 | 0.133646 | 21.025 |
| w26 | 19 | -0.039924 | -3.844 |
| w27 | 32 | 0.210118 | 137.522 |
| w28 | 29 | -0.02633 | -3.828 |
| w29 | 36 | 0.092948 | 25.674 |
| w30 | 7 | -0.063602 | -3.767 |
| w31 | 24 | -0.036695 | -9.019 |
| w32 | 40 | 0.028135 | 17.587 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 30 | -0.127936 | -18.376 |
| w19 | 16 | 0.071535 | 9.505 |
| w20 | 28 | -0.039771 | -6.873 |
| w21 | 19 | -0.079633 | -12.751 |
| w22 | 35 | 0.016363 | 16.489 |
| w23 | 28 | -0.105465 | -14.581 |
| w24 | 55 | -0.085891 | 16.869 |
| w25 | 29 | -0.001675 | -3.541 |
| w26 | 39 | -0.04075 | 3.066 |
| w27 | 48 | -0.030164 | 25.15 |
| w28 | 15 | -0.061517 | -5.277 |
| w29 | 55 | -0.119543 | -1.945 |
| w30 | 13 | -0.198015 | -10.336 |
| w31 | 12 | -0.138603 | -12.948 |
| w32 | 36 | 0.055432 | 16.341 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 20 | 0.009345 | -4.718 |
| w21 | 28 | -0.068329 | -14.683 |
| w22 | 53 | 0.021504 | 115.287 |
| w23 | 30 | 0.006431 | 0.431 |
| w24 | 47 | 0.116166 | 199.161 |
| w25 | 35 | -0.051814 | -10.639 |
| w26 | 24 | -0.064116 | -12.361 |
| w27 | 42 | -0.000282 | 4.607 |
| w28 | 9 | -0.040576 | -4.456 |
| w29 | 40 | -0.061989 | -6.243 |
| w30 | 8 | -0.050176 | -7.044 |
| w31 | 23 | -0.040224 | -8.914 |
| w32 | 35 | 0.039674 | 31.318 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 43 | 0.054447 | 23.016 |
| w23 | 26 | -0.142516 | -17.944 |
| w24 | 42 | -0.119544 | -1.858 |
| w25 | 46 | -0.064279 | -16.638 |
| w26 | 23 | -0.058291 | -10.478 |
| w27 | 38 | -0.047049 | -0.8 |
| w28 | 20 | -0.160306 | -12.156 |
| w29 | 32 | 0.027713 | 17.103 |
| w30 | 8 | -0.119369 | -6.119 |
| w31 | 26 | -0.067074 | -13.951 |
| w32 | 27 | 0.063066 | 11.861 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 17 | -0.080485 | -6.323 |
| w29 | 28 | 0.010082 | 2.938 |
| w30 | 10 | 0.017773 | -3.531 |
| w31 | 14 | -0.126796 | -11.552 |
| w32 | 33 | -0.002615 | 30.151 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.029885 | -7.87 |
| w19 | 11 | 0.020604 | -1.977 |
| w20 | 12 | 0.092745 | 5.717 |
| w21 | 9 | -0.12183 | -14.349 |
| w22 | 38 | -0.062859 | 9.632 |
| w23 | 17 | -0.153241 | -14.074 |
| w24 | 40 | -0.022352 | 32.994 |
| w25 | 26 | 0.125273 | 23.389 |
| w26 | 16 | -0.103884 | -8.71 |
| w27 | 37 | 0.060592 | 21.78 |
| w28 | 10 | -0.078469 | -3.802 |
| w29 | 26 | -0.049437 | -13.505 |
| w30 | 16 | -0.021632 | -3.715 |
| w31 | 29 | -0.10709 | -15.932 |
| w32 | 17 | 0.058868 | 7.274 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 22 | -0.004242 | -7.03 |
| w19 | 17 | -0.039045 | -8.537 |
| w20 | 20 | 0.0315 | 0.245 |
| w21 | 10 | -0.189124 | -16.089 |
| w22 | 38 | 0.090372 | 94.927 |
| w23 | 21 | -0.096242 | -9.666 |
| w24 | 40 | 0.009334 | 46.336 |
| w25 | 28 | 0.148016 | 58.121 |
| w26 | 22 | -0.056836 | -7.985 |
| w27 | 38 | 0.04697 | 17.647 |
| w28 | 7 | 0.006708 | -0.866 |
| w29 | 31 | -0.013716 | -5.46 |
| w30 | 9 | -0.050083 | -8.364 |
| w31 | 15 | -0.152867 | -9.802 |
| w32 | 16 | 0.001109 | -7.163 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 34 | 0.020565 | -0.704 |
| w30 | 23 | -0.078158 | -16.717 |
| w31 | 25 | 0.121555 | 22.174 |
| w32 | 28 | 0.043417 | 8.69 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 31 | 0.078743 | 44.423 |
| w16 | 50 | -0.031006 | 265.575 |
| w17 | 22 | 0.054709 | 5.621 |
| w18 | 23 | -0.162663 | -18.379 |
| w19 | 21 | -0.112741 | -15.959 |
| w20 | 13 | 0.041018 | -1.085 |
| w21 | 22 | 0.167934 | 74.04 |
| w22 | 42 | -0.134974 | -14.073 |
| w23 | 26 | -0.036186 | -8.451 |
| w24 | 41 | 0.020559 | 25.185 |
| w25 | 35 | 0.167019 | 87.806 |
| w26 | 32 | -0.107095 | -9.661 |
| w27 | 37 | 0.201887 | 155.883 |
| w28 | 12 | -0.071581 | -6.183 |
| w29 | 32 | 0.052643 | 16.227 |
| w30 | 14 | 0.029959 | -3.397 |
| w31 | 20 | 0.00303 | 0.444 |
| w32 | 17 | 0.100933 | 13.808 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 30 | 0.304602 | 182.622 |
| w26 | 31 | 0.082097 | 15.095 |
| w27 | 50 | 0.06818 | 52.574 |
| w28 | 12 | 0.029277 | -0.386 |
| w29 | 27 | 0.005464 | 2.389 |
| w30 | 11 | -0.037204 | -6.204 |
| w31 | 30 | -0.016161 | -5.249 |
| w32 | 32 | 0.083235 | 13.153 |

