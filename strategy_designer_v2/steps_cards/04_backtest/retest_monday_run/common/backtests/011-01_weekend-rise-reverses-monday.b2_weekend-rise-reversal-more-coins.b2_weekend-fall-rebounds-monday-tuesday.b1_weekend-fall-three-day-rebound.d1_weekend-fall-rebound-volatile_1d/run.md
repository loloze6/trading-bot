# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | 0.081262 | 5.87 |
| w2 | 9 | 0.074474 | -0.611 |
| w3 | 6 | 0.017614 | 9.076 |
| w4 | 6 | 0.010344 | 2.665 |
| w5 | 18 | 0.106339 | 20.195 |
| w6 | 9 | 0.105019 | 23.122 |
| w7 | 14 | -0.083478 | -7.557 |
| w8 | 3 | 0.062497 | -4.508 |
| w9 | 3 | -0.09914 | -6.336 |
| w10 | 9 | 0.089112 | 3.83 |
| w11 | 9 | 0.081152 | 14.605 |
| w12 | 9 | 0.171967 | 10.222 |
| w13 | 12 | 0.172799 | 16.631 |
| w14 | 10 | 0.044824 | 12.89 |
| w15 | 11 | -0.07599 | 8.799 |
| w16 | 16 | -0.037699 | 14.084 |
| w17 | 8 | 0.206925 | 9.81 |
| w18 | 2 | -0.189482 | -3.397 |
| w19 | 16 | 0.153005 | 25.759 |
| w20 | 11 | -0.360267 | -31.495 |
| w21 | 9 | 0.00858 | -6.241 |
| w22 | 7 | -0.017406 | 0.295 |
| w23 | 7 | -0.03663 | 2.843 |
| w24 | 7 | 0.075861 | 11.148 |
| w25 | 4 | 0.044684 | 4.53 |
| w26 | 11 | -0.032509 | -1.413 |
| w27 | 13 | -0.011075 | 12.481 |
| w28 | 13 | 0.049801 | 23.185 |
| w29 | 9 | -0.046481 | 1.63 |
| w30 | 8 | -0.16436 | -6.672 |
| w31 | 17 | 0.204754 | 5.255 |
| w32 | 7 | 0.080209 | -2.346 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.002398 | 0.0 |
| w2 | 15 | 0.098823 | -6.247 |
| w3 | 7 | 0.023028 | 11.596 |
| w4 | 11 | 0.032818 | 6.797 |
| w5 | 7 | -0.11595 | 3.283 |
| w6 | 13 | 0.194103 | 24.841 |
| w7 | 8 | -0.111535 | -4.272 |
| w8 | 12 | 0.112766 | -2.425 |
| w9 | 6 | -0.018216 | -8.009 |
| w10 | 16 | 0.046026 | 5.57 |
| w11 | 15 | 0.067443 | 6.094 |
| w12 | 5 | 0.17716 | 16.189 |
| w13 | 13 | 0.081956 | 3.72 |
| w14 | 13 | 0.10404 | 6.263 |
| w15 | 12 | 0.033442 | -2.529 |
| w16 | 15 | -0.182064 | 2.787 |
| w17 | 9 | 0.402475 | 22.807 |
| w18 | 9 | -0.033677 | -1.706 |
| w19 | 15 | 0.057635 | 9.359 |
| w20 | 6 | -0.173477 | -0.506 |
| w21 | 15 | -0.03432 | 11.142 |
| w22 | 6 | -0.060409 | 4.139 |
| w23 | 7 | -0.020585 | -7.178 |
| w24 | 10 | -0.004416 | 3.691 |
| w25 | 11 | 0.215467 | 16.993 |
| w26 | 12 | 0.031531 | 2.287 |
| w27 | 20 | -0.041312 | 13.12 |
| w28 | 16 | -0.076272 | 6.313 |
| w29 | 4 | -0.123334 | -3.269 |
| w30 | 13 | -0.188467 | -6.246 |
| w31 | 20 | 0.059845 | 4.329 |
| w32 | 11 | 0.000955 | -4.201 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 472 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 10 | 0.249351 | 0.386 |
| w11 | 12 | 0.102272 | 41.625 |
| w12 | 7 | -0.018109 | -4.769 |
| w13 | 15 | 0.0948 | 6.593 |
| w14 | 10 | 0.023261 | 1.251 |
| w15 | 10 | 0.222962 | 7.534 |
| w16 | 11 | -0.069209 | 1.0 |
| w17 | 5 | 0.2571 | 8.592 |
| w18 | 10 | -0.001723 | 2.918 |
| w19 | 16 | 0.011924 | 0.911 |
| w21 | 0 | 0.204406 | 0.0 |
| w22 | 13 | -0.011028 | 3.288 |
| w23 | 5 | -0.030541 | -2.12 |
| w24 | 0 | 0.001541 | 0.0 |
| w25 | 15 | 0.342299 | 14.361 |
| w26 | 19 | 0.026053 | 37.291 |
| w27 | 16 | 0.014646 | 10.905 |
| w28 | 15 | 0.038884 | 10.574 |
| w29 | 8 | 0.089391 | 3.468 |
| w30 | 6 | -0.175367 | -2.071 |
| w31 | 20 | 0.062188 | 0.808 |
| w32 | 8 | 0.030445 | 1.869 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 11 | 0.048343 | 2.373 |
| w11 | 7 | 0.065504 | -1.562 |
| w12 | 10 | 0.113602 | 8.795 |
| w13 | 15 | 0.104533 | 6.416 |
| w14 | 11 | 0.172773 | 5.167 |
| w15 | 8 | 0.057345 | -0.737 |
| w16 | 13 | 0.072346 | 8.071 |
| w17 | 6 | 0.38051 | 25.226 |
| w18 | 11 | 0.070555 | 3.679 |
| w19 | 15 | 0.046125 | 11.474 |
| w20 | 12 | -0.170589 | -25.388 |
| w21 | 14 | 0.070623 | -13.076 |
| w22 | 9 | 0.039493 | 3.299 |
| w23 | 11 | 0.152778 | 9.004 |
| w24 | 7 | 0.027754 | 1.067 |
| w25 | 17 | 0.075558 | -1.822 |
| w26 | 10 | 0.101626 | 2.409 |
| w27 | 11 | 0.111722 | 21.406 |
| w28 | 18 | -0.022225 | -2.76 |
| w29 | 11 | -0.041008 | -0.205 |
| w30 | 6 | -0.073142 | -9.781 |
| w31 | 18 | 0.14206 | 8.531 |
| w32 | 13 | 0.061097 | -6.817 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 7 | -0.158236 | -3.715 |
| w5 | 12 | 0.028289 | 10.831 |
| w6 | 6 | 0.252001 | 42.98 |
| w7 | 11 | -0.102713 | -7.011 |
| w8 | 8 | 0.0182 | -7.447 |
| w9 | 4 | -0.063735 | -3.764 |
| w10 | 16 | 0.154521 | 3.827 |
| w11 | 10 | 0.009204 | 2.879 |
| w12 | 8 | 0.227953 | 18.98 |
| w13 | 11 | 0.114515 | 8.088 |
| w14 | 13 | 0.058664 | 5.964 |
| w15 | 7 | -0.128131 | -9.779 |
| w16 | 12 | -0.013691 | 15.827 |
| w17 | 5 | 0.337512 | 16.652 |
| w18 | 10 | -0.096102 | -1.973 |
| w19 | 15 | 0.130973 | 25.696 |
| w20 | 10 | -0.18715 | -28.597 |
| w21 | 13 | 0.037021 | -11.153 |
| w22 | 11 | -0.041913 | 6.532 |
| w23 | 8 | -0.02119 | 0.368 |
| w24 | 14 | -0.070495 | 3.782 |
| w25 | 8 | 0.063481 | 7.518 |
| w26 | 12 | -0.002468 | -8.379 |
| w27 | 15 | 0.12076 | 11.573 |
| w28 | 21 | -0.027178 | 2.302 |
| w29 | 6 | 0.072367 | 4.434 |
| w30 | 4 | -0.111426 | -4.264 |
| w31 | 17 | 0.221989 | 13.147 |
| w32 | 5 | 0.071101 | -2.503 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 16 | 0.137189 | 15.347 |
| w15 | 10 | 0.037771 | -0.468 |
| w16 | 9 | -0.036083 | 15.458 |
| w17 | 4 | 0.207871 | 19.922 |
| w18 | 7 | -0.098976 | -5.923 |
| w19 | 15 | -0.038629 | 9.186 |
| w20 | 9 | -0.135201 | -4.026 |
| w21 | 15 | 0.006655 | -16.806 |
| w22 | 11 | -0.035039 | 6.456 |
| w23 | 10 | 0.023092 | 8.838 |
| w24 | 14 | 0.089133 | 8.228 |
| w25 | 18 | 0.20386 | 15.085 |
| w26 | 14 | 0.058871 | 7.588 |
| w27 | 18 | -0.113613 | 18.737 |
| w28 | 18 | -0.012997 | 0.196 |
| w29 | 2 | 0.052582 | -0.126 |
| w30 | 6 | -0.090674 | -10.214 |
| w31 | 21 | 0.129983 | 8.876 |
| w32 | 14 | 0.024301 | -8.595 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 10 | -0.069757 | -9.751 |
| w16 | 12 | 0.036489 | 7.01 |
| w17 | 7 | 0.146752 | 5.618 |
| w18 | 8 | -0.033162 | 8.669 |
| w19 | 21 | 0.231008 | 12.903 |
| w20 | 12 | -0.137551 | -12.694 |
| w21 | 14 | 0.072567 | -11.771 |
| w22 | 8 | -0.028636 | 2.097 |
| w23 | 7 | 0.041311 | 3.449 |
| w24 | 11 | 0.018968 | 1.504 |
| w25 | 13 | 0.140729 | 9.35 |
| w26 | 11 | 0.070368 | -12.43 |
| w27 | 15 | 0.119611 | 18.245 |
| w28 | 19 | -0.027545 | -0.371 |
| w29 | 8 | -0.10248 | -0.507 |
| w30 | 11 | -0.073606 | -5.106 |
| w31 | 24 | 0.102973 | -0.412 |
| w32 | 14 | 0.055525 | -7.867 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.175036 | -4.197 |
| w19 | 17 | 0.105147 | 2.056 |
| w20 | 8 | -0.21165 | -18.731 |
| w21 | 12 | 0.011724 | -10.94 |
| w22 | 7 | -0.035367 | 14.794 |
| w23 | 11 | 0.107268 | 1.026 |
| w24 | 11 | -0.041669 | 1.364 |
| w25 | 14 | 0.222793 | 21.523 |
| w26 | 14 | 0.140048 | 6.76 |
| w27 | 16 | -0.016037 | 27.25 |
| w28 | 22 | 0.085808 | 2.887 |
| w29 | 8 | 0.04424 | 1.555 |
| w30 | 8 | -0.155043 | -3.168 |
| w31 | 21 | 0.108816 | 10.972 |
| w32 | 12 | 0.041648 | -2.838 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.032946 | 4.02 |
| w19 | 12 | -0.032564 | 0.282 |
| w20 | 7 | 0.020392 | 0.96 |
| w21 | 12 | 0.031299 | 3.621 |
| w22 | 3 | 0.022675 | 0.801 |
| w23 | 15 | -0.126618 | -5.043 |
| w24 | 8 | -0.192224 | 0.767 |
| w25 | 12 | -0.067763 | -5.41 |
| w26 | 13 | 0.023195 | 8.646 |
| w27 | 12 | -0.075298 | -11.602 |
| w28 | 4 | 0.103671 | 0.108 |
| w29 | 4 | 0.058177 | 0.265 |
| w30 | 9 | -0.029404 | -4.658 |
| w31 | 12 | -0.014424 | 1.467 |
| w32 | 4 | -0.082003 | -2.394 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 15 | 0.032278 | 7.156 |
| w20 | 9 | -0.158172 | -15.759 |
| w21 | 10 | 0.002993 | -7.16 |
| w22 | 11 | -0.050764 | 2.136 |
| w23 | 8 | 0.003757 | -2.384 |
| w24 | 11 | -0.038773 | -3.637 |
| w25 | 12 | 0.193606 | 14.527 |
| w26 | 11 | -0.075445 | -7.243 |
| w27 | 15 | 0.036746 | 12.356 |
| w28 | 17 | -0.016829 | -7.921 |
| w29 | 10 | -0.064734 | 0.233 |
| w30 | 16 | -0.064906 | -6.095 |
| w31 | 19 | 0.016934 | 1.436 |
| w32 | 14 | 0.103064 | -2.472 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 10 | 0.028402 | 2.565 |
| w24 | 16 | -0.127694 | -7.437 |
| w25 | 16 | 0.162416 | 8.641 |
| w26 | 15 | -0.00583 | -3.309 |
| w27 | 14 | 0.035056 | 7.452 |
| w28 | 22 | 0.005527 | 9.511 |
| w29 | 10 | -0.080011 | 0.771 |
| w30 | 5 | -0.117679 | -2.009 |
| w31 | 20 | 0.109072 | 5.637 |
| w32 | 17 | 0.091535 | 7.094 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 12 | 0.143459 | 25.509 |
| w26 | 13 | 0.027315 | -0.197 |
| w27 | 16 | 0.149731 | 6.314 |
| w28 | 18 | -0.023491 | -9.389 |
| w29 | 11 | 0.016463 | 1.277 |
| w30 | 7 | -0.060253 | 2.677 |
| w31 | 13 | 0.100937 | 2.01 |
| w32 | 7 | 0.14281 | 0.332 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 8 | 0.01279 | 5.242 |
| w28 | 20 | 0.049581 | 16.345 |
| w29 | 8 | 0.15644 | 2.57 |
| w30 | 9 | -0.137904 | -8.397 |
| w31 | 21 | 0.085704 | -4.56 |
| w32 | 8 | 0.090027 | -2.672 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 11 | 0.04328 | -3.785 |
| w9 | 8 | -0.08885 | -5.702 |
| w10 | 15 | 0.091643 | 0.574 |
| w11 | 12 | -0.002139 | 16.59 |
| w12 | 13 | 0.089692 | -2.616 |
| w13 | 9 | 0.140982 | 9.243 |
| w14 | 12 | -0.047194 | 6.292 |
| w15 | 10 | 0.177016 | 5.565 |
| w16 | 12 | -0.030233 | 4.214 |
| w17 | 9 | 0.227133 | 15.311 |
| w18 | 7 | -0.056168 | -4.152 |
| w19 | 13 | 0.092786 | 31.337 |
| w20 | 6 | 0.040543 | -3.851 |
| w21 | 12 | 0.04912 | -7.835 |
| w22 | 11 | -0.07654 | -0.38 |
| w23 | 12 | 0.047863 | -6.326 |
| w24 | 13 | -0.04086 | -1.006 |
| w25 | 19 | 0.122797 | 3.038 |
| w26 | 10 | -0.058171 | 6.775 |
| w27 | 12 | -0.056859 | -6.038 |
| w28 | 18 | 0.023749 | -0.824 |
| w29 | 7 | -0.037923 | 1.496 |
| w30 | 6 | -0.11467 | -6.941 |
| w31 | 11 | 0.076738 | 0.852 |
| w32 | 5 | 0.042564 | -0.467 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | 0.045556 | -3.753 |
| w9 | 6 | -0.04166 | -3.376 |
| w10 | 10 | 0.127069 | 6.792 |
| w11 | 11 | 0.081578 | 6.064 |
| w12 | 11 | 0.179853 | 21.468 |
| w13 | 13 | 0.163349 | 10.307 |
| w14 | 13 | 0.127314 | 5.861 |
| w15 | 8 | 0.137664 | 7.778 |
| w16 | 13 | 0.028929 | 25.379 |
| w17 | 7 | 0.080791 | 5.056 |
| w18 | 5 | -0.131478 | 0.113 |
| w19 | 13 | 0.046104 | 3.375 |
| w20 | 5 | -0.223573 | -4.898 |
| w21 | 12 | -0.025424 | 6.581 |
| w22 | 4 | -0.076635 | 1.088 |
| w23 | 3 | -0.024036 | -1.216 |
| w24 | 9 | 0.004861 | 1.006 |
| w25 | 5 | 0.049856 | 4.889 |
| w26 | 5 | 0.054308 | -1.149 |
| w27 | 9 | 0.002303 | -12.398 |
| w28 | 13 | 0.040246 | 10.941 |
| w29 | 4 | 0.094772 | -3.038 |
| w30 | 9 | -0.017613 | 2.161 |
| w31 | 13 | 0.076095 | -0.684 |
| w32 | 4 | 0.029606 | 2.095 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.073544 | 2.686 |
| w21 | 16 | 0.024368 | -0.739 |
| w22 | 9 | 0.141486 | 9.533 |
| w23 | 9 | -0.183217 | -8.265 |
| w24 | 7 | -0.147246 | -5.217 |
| w25 | 15 | 0.222424 | 22.293 |
| w26 | 17 | 0.15914 | 9.212 |
| w27 | 17 | 0.097777 | 19.509 |
| w28 | 20 | 0.097495 | 15.606 |
| w29 | 11 | -0.002042 | -1.037 |
| w30 | 11 | -0.148244 | -5.755 |
| w31 | 20 | 0.136118 | 4.998 |
| w32 | 15 | 0.173982 | 3.014 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 13 | -0.158553 | -11.744 |
| w21 | 12 | 0.10168 | -23.299 |
| w22 | 13 | 0.078652 | 9.017 |
| w23 | 10 | -0.166696 | -7.096 |
| w24 | 12 | -0.089258 | -2.624 |
| w25 | 18 | 0.175902 | 27.319 |
| w26 | 14 | 0.13035 | 25.524 |
| w27 | 14 | 0.099264 | 22.674 |
| w28 | 16 | 0.126987 | 3.178 |
| w29 | 8 | 0.025877 | 0.396 |
| w30 | 9 | -0.152597 | -7.988 |
| w31 | 20 | 0.141344 | 14.812 |
| w32 | 12 | 0.001402 | 0.52 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | -0.078425 | 8.755 |
| w23 | 8 | -0.007838 | 4.345 |
| w24 | 7 | -0.051042 | -3.64 |
| w25 | 10 | 0.304077 | 8.833 |
| w26 | 14 | 0.139666 | 11.169 |
| w27 | 11 | 0.060952 | 14.041 |
| w28 | 18 | 0.059481 | 5.181 |
| w29 | 10 | 0.058193 | 3.565 |
| w30 | 14 | -0.111536 | -3.149 |
| w31 | 17 | 0.025144 | -6.608 |
| w32 | 21 | 0.186708 | 5.125 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | -0.035966 | -1.455 |
| w25 | 12 | 0.109124 | 23.295 |
| w26 | 17 | 0.06841 | -0.576 |
| w27 | 13 | 0.16483 | 10.204 |
| w28 | 17 | 0.071345 | 8.343 |
| w29 | 10 | -0.134314 | -7.709 |
| w30 | 8 | -0.080605 | -2.54 |
| w31 | 22 | 0.152764 | 21.991 |
| w32 | 13 | 0.146308 | 3.15 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | -0.118609 | -12.444 |
| w31 | 21 | 0.097968 | 6.145 |
| w32 | 6 | -0.039295 | 2.18 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | -0.054257 | -9.205 |
| w21 | 13 | -0.008993 | -12.577 |
| w22 | 8 | -0.059767 | 4.219 |
| w23 | 7 | -0.110537 | -2.844 |
| w24 | 10 | -0.070245 | -5.655 |
| w25 | 13 | 0.079462 | -2.227 |
| w26 | 13 | 0.173954 | 5.2 |
| w27 | 18 | 0.115536 | 19.977 |
| w28 | 15 | -0.011156 | -1.484 |
| w29 | 8 | -0.02441 | -0.189 |
| w30 | 8 | -0.053091 | -9.431 |
| w31 | 16 | 0.087089 | 1.661 |
| w32 | 19 | 0.134472 | 6.997 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | -0.020773 | -6.23 |
| w21 | 8 | -0.041268 | -14.955 |
| w22 | 9 | -0.042842 | 6.676 |
| w23 | 7 | -0.031746 | -0.014 |
| w24 | 12 | -0.09549 | 5.155 |
| w25 | 14 | 0.06492 | 6.623 |
| w26 | 17 | 0.090454 | 1.803 |
| w27 | 10 | 0.151461 | 21.698 |
| w28 | 16 | 0.040406 | 2.571 |
| w29 | 10 | 0.064299 | 4.147 |
| w30 | 13 | -0.071759 | -7.162 |
| w31 | 21 | 0.04891 | -2.724 |
| w32 | 14 | 0.136208 | 1.26 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 17 | 0.126894 | 2.133 |
| w32 | 8 | 0.02638 | 0.121 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.059182 | 0.579 |
| w18 | 9 | -0.003643 | 1.512 |
| w19 | 15 | 0.079346 | 3.479 |
| w20 | 9 | -0.321282 | -15.762 |
| w21 | 16 | 0.001767 | -13.73 |
| w22 | 9 | 0.287156 | 4.432 |
| w23 | 15 | -0.002594 | -13.071 |
| w24 | 19 | -0.019954 | 0.692 |
| w25 | 14 | 0.043042 | -4.83 |
| w26 | 14 | 0.128917 | 1.724 |
| w27 | 14 | 0.021642 | 25.958 |
| w28 | 23 | 0.001675 | 4.002 |
| w29 | 11 | -0.063223 | 1.301 |
| w30 | 6 | -0.194549 | -4.419 |
| w31 | 18 | -0.015234 | 2.722 |
| w32 | 10 | 0.037871 | -3.583 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 472 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 12 | -0.019174 | 12.957 |
| w28 | 21 | 0.04838 | 3.19 |
| w29 | 8 | -0.046663 | -0.867 |
| w30 | 8 | -0.053267 | -6.025 |
| w31 | 19 | 0.053293 | 2.371 |
| w32 | 12 | 0.094713 | 3.334 |

