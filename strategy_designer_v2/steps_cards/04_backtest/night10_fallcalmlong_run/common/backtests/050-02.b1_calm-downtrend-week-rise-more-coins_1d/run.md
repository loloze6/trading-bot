# Backtest of 050-02.b1_calm-downtrend-week-rise-more-coins_1d

- Plan: `../../../../../03_test_plan/night10_fallcalmlong_run/plans/050-02.b1_calm-downtrend-week-rise-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.118317 | 5.034 |
| w2 | 0 | None | 0.0 |
| w3 | 1 | 0.052798 | 3.045 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 12 | 0.012765 | 4.508 |
| w8 | 12 | 0.066393 | -3.213 |
| w9 | 9 | -0.040627 | -2.784 |
| w10 | 0 | -0.103907 | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | -0.028458 | -8.907 |
| w13 | 6 | 0.218239 | 15.361 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.092068 | -7.175 |
| w19 | 15 | -0.018502 | -2.481 |
| w20 | 13 | -0.017445 | -3.898 |
| w21 | 10 | -0.020123 | -0.301 |
| w22 | 2 | -0.023184 | 0.751 |
| w23 | 4 | -0.208645 | -2.561 |
| w24 | 5 | 0.035223 | 0.576 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.057612 | -3.015 |
| w31 | 7 | 0.075254 | 3.511 |
| w32 | 16 | -0.028218 | -2.462 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.027594 | 0.0 |
| w2 | 0 | -0.041401 | 0.0 |
| w3 | 0 | 0.063245 | 0.0 |
| w4 | 9 | -0.0409 | -4.125 |
| w5 | 0 | None | 0.0 |
| w6 | 7 | 0.028897 | -1.119 |
| w7 | 18 | 0.010384 | 0.172 |
| w8 | 27 | 0.049883 | -14.088 |
| w9 | 9 | -0.016924 | -2.855 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | -0.055403 | 0.0 |
| w12 | 35 | -0.013492 | -10.932 |
| w13 | 13 | 0.078364 | 23.885 |
| w14 | 4 | -0.05847 | -1.424 |
| w15 | 11 | 0.014925 | 9.859 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.081261 | 15.868 |
| w18 | 6 | -0.053521 | -0.962 |
| w19 | 24 | 0.027891 | 1.614 |
| w20 | 8 | -0.013904 | -2.526 |
| w21 | 4 | -0.058012 | -4.34 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.105343 | -7.135 |
| w25 | 4 | 0.055945 | 1.909 |
| w26 | 4 | -0.122375 | -7.339 |
| w27 | 3 | 0.005466 | 0.639 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.143332 | 18.022 |
| w30 | 7 | 0.004773 | -2.085 |
| w31 | 11 | -0.018031 | -8.783 |
| w32 | 19 | 0.016342 | -0.494 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 13 | 0.099781 | -5.555 |
| w13 | 8 | 0.113972 | 8.882 |
| w14 | 3 | 0.155676 | 13.941 |
| w15 | 12 | -0.002038 | -5.046 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.076387 | 22.424 |
| w18 | 14 | 0.098056 | 13.885 |
| w19 | 9 | 0.349854 | 22.124 |
| w21 | 0 | -0.065388 | 0.0 |
| w22 | 0 | -0.002782 | 0.0 |
| w23 | 0 | 0.027775 | 0.0 |
| w24 | 12 | -0.064423 | -1.357 |
| w25 | 9 | 0.069576 | 6.898 |
| w26 | 8 | -0.045293 | -4.629 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.010489 | 0.0 |
| w30 | 15 | -0.115964 | -9.638 |
| w31 | 14 | 0.151736 | 8.744 |
| w32 | 20 | -0.05931 | -5.211 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | 0.05483 | 24.515 |
| w14 | 3 | -0.060709 | -1.386 |
| w15 | 4 | 0.012465 | 3.73 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.05305 | 16.577 |
| w18 | 11 | -0.042395 | -5.382 |
| w19 | 20 | -0.008106 | -5.438 |
| w20 | 5 | 0.021112 | 0.039 |
| w21 | 4 | -0.121352 | -4.347 |
| w22 | 3 | -0.015407 | 2.396 |
| w23 | 10 | -0.018387 | 3.581 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.062739 | -10.593 |
| w27 | 11 | -0.089557 | -5.973 |
| w28 | 7 | 0.240297 | 13.71 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.129967 | -2.955 |
| w31 | 17 | -0.066127 | -3.521 |
| w32 | 4 | 0.038339 | 0.997 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 15 | 0.113854 | 19.499 |
| w8 | 18 | -0.003291 | -10.715 |
| w9 | 5 | -0.022295 | -0.812 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.044283 | -1.02 |
| w12 | 15 | 0.113809 | 12.728 |
| w13 | 11 | -0.014012 | 9.369 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.060635 | -3.814 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.042109 | 3.584 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | 0.072791 | 1.344 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.015864 | 7.121 |
| w22 | 2 | -0.017792 | 1.55 |
| w23 | 3 | -0.094857 | -9.684 |
| w24 | 7 | 0.025206 | 0.106 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.003637 | 1.275 |
| w28 | 5 | -0.161266 | -10.644 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | 0.010298 | -4.966 |
| w31 | 15 | 0.044161 | 5.645 |
| w32 | 15 | -0.007074 | 1.006 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.026697 | 28.967 |
| w18 | 15 | -0.027578 | -11.679 |
| w19 | 14 | 0.225418 | 18.03 |
| w20 | 6 | -0.030345 | -2.197 |
| w21 | 9 | -0.004477 | -10.061 |
| w22 | 3 | 0.125277 | 15.991 |
| w23 | 2 | 0.638607 | 2.661 |
| w24 | 7 | -0.034626 | -0.69 |
| w25 | 2 | 0.016623 | 6.476 |
| w26 | 11 | -0.108607 | -13.238 |
| w27 | 8 | -0.05275 | 0.133 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.153873 | 18.455 |
| w30 | 4 | 0.067772 | -6.114 |
| w31 | 22 | 0.039135 | -5.224 |
| w32 | 9 | -0.11788 | -10.468 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.107668 | -20.263 |
| w19 | 5 | 0.069172 | -4.739 |
| w20 | 11 | 0.222152 | 7.126 |
| w21 | 7 | 0.023694 | 1.096 |
| w22 | 13 | -0.023277 | -10.765 |
| w23 | 15 | -0.073444 | -8.579 |
| w24 | 12 | -0.095943 | -14.87 |
| w25 | 5 | 0.054638 | 4.184 |
| w26 | 6 | -0.141349 | -2.641 |
| w27 | 2 | 0.078665 | -1.681 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.067664 | 5.117 |
| w30 | 6 | 0.011188 | -5.263 |
| w31 | 18 | 0.209501 | 26.99 |
| w32 | 12 | 0.02733 | 0.781 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 14 | -0.005341 | -3.098 |
| w21 | 1 | -0.045033 | -0.024 |
| w22 | 12 | 0.083645 | 2.65 |
| w23 | 17 | 0.042925 | -8.699 |
| w24 | 6 | -0.041635 | 0.087 |
| w25 | 10 | 0.009233 | -1.659 |
| w26 | 24 | 0.041053 | -5.991 |
| w27 | 8 | -0.050386 | -3.308 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.282886 | 32.812 |
| w30 | 19 | -0.158257 | -22.454 |
| w31 | 12 | 0.017794 | 11.127 |
| w32 | 15 | 0.009362 | -4.238 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 18 | 0.044089 | 1.04 |
| w22 | 1 | -0.063489 | -0.896 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | 0.020548 | -5.973 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.058021 | 0.287 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.090292 | 19.444 |
| w23 | 13 | 0.034142 | -3.254 |
| w24 | 15 | 0.041621 | 10.702 |
| w25 | 2 | 0.031594 | 1.416 |
| w26 | 3 | -0.153211 | -0.512 |
| w27 | 12 | -0.046311 | -5.564 |
| w28 | 13 | 0.093493 | 4.487 |
| w29 | 10 | 0.056013 | 13.109 |
| w30 | 3 | 0.112344 | -0.627 |
| w31 | 6 | -0.000312 | -5.854 |
| w32 | 23 | -0.033927 | -4.072 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 8 | -0.053263 | 0.436 |
| w27 | 8 | 0.077169 | -0.65 |
| w28 | 0 | -0.067671 | 0.0 |
| w29 | 7 | 0.053919 | 6.116 |
| w30 | 14 | -0.090326 | -8.799 |
| w31 | 12 | 0.057474 | 2.491 |
| w32 | 15 | -0.20707 | -13.106 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 12 | 0.036893 | 6.29 |
| w28 | 5 | -0.043548 | -3.027 |
| w29 | 7 | 0.104091 | 8.222 |
| w30 | 3 | -0.033336 | -1.017 |
| w31 | 13 | -0.014905 | -5.355 |
| w32 | 11 | 0.096355 | 8.823 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 7 | -0.081671 | -15.62 |
| w31 | 17 | 0.169297 | 17.339 |
| w32 | 15 | -0.031461 | -6.668 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 10 | 0.089122 | 2.178 |
| w11 | 1 | -0.017728 | 0.128 |
| w12 | 20 | -0.031812 | -9.456 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | -0.024209 | -3.008 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.092826 | 19.235 |
| w18 | 2 | -0.022621 | 1.106 |
| w19 | 13 | 0.058599 | 8.658 |
| w20 | 14 | 0.015659 | 1.017 |
| w21 | 14 | -0.087037 | -7.133 |
| w22 | 14 | 0.009214 | 0.05 |
| w23 | 10 | -0.080428 | -10.577 |
| w24 | 16 | 0.023144 | 0.991 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.035278 | 10.23 |
| w27 | 5 | 0.192348 | 18.244 |
| w28 | 2 | 0.180561 | 2.449 |
| w29 | 6 | -0.112189 | -11.686 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.047225 | 2.999 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 2 | 0.004931 | -0.018 |
| w12 | 28 | -0.003684 | -5.708 |
| w13 | 4 | 0.108273 | 19.37 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.04284 | 9.372 |
| w18 | 10 | 0.003551 | 4.292 |
| w19 | 8 | -0.122566 | -6.283 |
| w20 | 16 | -0.011813 | 2.527 |
| w21 | 6 | -0.056981 | -0.735 |
| w22 | 10 | 0.121202 | 4.6 |
| w23 | 2 | -0.169013 | -1.226 |
| w24 | 6 | 0.054594 | 0.523 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.09198 | -0.269 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.070228 | 11.269 |
| w29 | 0 | -0.007473 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.03178 | -2.968 |
| w32 | 6 | 0.031854 | 5.088 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.045066 | -2.211 |
| w23 | 22 | -0.004964 | -8.108 |
| w24 | 9 | 0.07603 | 4.469 |
| w25 | 16 | 0.065816 | 9.965 |
| w26 | 10 | 0.033858 | 6.673 |
| w27 | 7 | -0.123201 | -13.886 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.156569 | 16.854 |
| w30 | 26 | -0.079454 | -16.115 |
| w31 | 13 | -0.034945 | -6.858 |
| w32 | 4 | -0.096062 | -3.846 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 13 | 0.180462 | 14.662 |
| w24 | 8 | 0.075051 | 8.04 |
| w25 | 6 | 0.056719 | 4.903 |
| w26 | 9 | 0.117717 | 15.484 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.377523 | 7.426 |
| w30 | 9 | 0.064187 | 0.606 |
| w31 | 16 | 0.064815 | -4.411 |
| w32 | 12 | 0.010443 | 2.557 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.015469 | 0.619 |
| w27 | 11 | 0.024512 | 2.543 |
| w28 | 7 | 0.050184 | 1.407 |
| w29 | 5 | -0.018728 | 0.568 |
| w30 | 7 | 0.039317 | -9.101 |
| w31 | 27 | 0.015933 | 3.252 |
| w32 | 2 | -0.123885 | -1.929 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 13 | -0.018294 | 1.066 |
| w28 | 9 | 0.045254 | 1.86 |
| w29 | 8 | 0.062278 | 8.432 |
| w30 | 14 | -0.086798 | -10.773 |
| w31 | 18 | 0.023911 | -1.022 |
| w32 | 14 | 0.154389 | 24.907 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.009015 | 5.007 |
| w23 | 23 | 0.008397 | -12.386 |
| w24 | 12 | -0.127653 | -14.225 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.088049 | -10.091 |
| w27 | 16 | -0.02289 | 0.151 |
| w28 | 11 | 0.056847 | 4.227 |
| w29 | 10 | 0.037295 | 3.488 |
| w30 | 9 | -0.032141 | -12.109 |
| w31 | 7 | 0.002686 | -3.427 |
| w32 | 11 | -0.069827 | -10.312 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 21 | 0.014116 | -11.067 |
| w24 | 8 | -0.076277 | -11.086 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.006923 | -3.192 |
| w27 | 9 | 0.034713 | 5.797 |
| w28 | 12 | 0.145069 | 10.654 |
| w29 | 10 | 0.105243 | 5.818 |
| w30 | 4 | -0.084783 | -4.388 |
| w31 | 21 | -0.022448 | -11.407 |
| w32 | 14 | 0.267914 | 14.196 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | -0.040343 | -4.386 |
| w21 | 15 | -0.029308 | 4.186 |
| w22 | 26 | 0.20658 | 38.279 |
| w23 | 14 | -0.051836 | -11.786 |
| w24 | 7 | -0.080398 | -5.568 |
| w25 | 7 | 0.001274 | 1.65 |
| w26 | 2 | -0.082249 | -0.54 |
| w27 | 9 | -0.054574 | -0.153 |
| w28 | 2 | -0.052464 | -3.263 |
| w29 | 3 | 0.067594 | 8.599 |
| w30 | 9 | -0.089194 | -8.447 |
| w31 | 18 | 0.033975 | -1.13 |
| w32 | 16 | 0.039794 | 32.716 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 23 | -0.029434 | -9.855 |
| w31 | 19 | 0.091625 | 21.742 |
| w32 | 21 | -0.030848 | -5.43 |

