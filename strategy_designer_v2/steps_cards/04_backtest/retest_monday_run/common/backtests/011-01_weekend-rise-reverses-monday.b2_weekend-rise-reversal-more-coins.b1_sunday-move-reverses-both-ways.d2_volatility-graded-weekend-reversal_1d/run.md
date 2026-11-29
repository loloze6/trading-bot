# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | 0.087785 | -1.881 |
| w2 | 18 | 0.067903 | 3.726 |
| w3 | 21 | 0.050777 | 29.591 |
| w4 | 20 | -0.078838 | -25.64 |
| w5 | 23 | 0.090492 | 25.12 |
| w6 | 23 | 0.033838 | 1.892 |
| w7 | 19 | -0.067201 | -3.567 |
| w8 | 14 | 0.060819 | -5.631 |
| w9 | 11 | 0.262779 | 46.481 |
| w10 | 18 | 0.030812 | 1.675 |
| w11 | 21 | 0.110327 | 11.486 |
| w12 | 17 | 0.211765 | 22.744 |
| w13 | 16 | 0.1713 | 1.507 |
| w14 | 24 | 0.029226 | -7.253 |
| w15 | 25 | -0.093207 | 8.264 |
| w16 | 20 | 0.010543 | 1.06 |
| w17 | 21 | 0.053902 | -5.726 |
| w18 | 18 | -0.092351 | 0.007 |
| w19 | 24 | 0.076057 | 13.964 |
| w20 | 21 | -0.188826 | -27.617 |
| w21 | 17 | 0.002218 | -1.897 |
| w22 | 22 | -0.024982 | -7.348 |
| w23 | 17 | 0.07959 | 3.854 |
| w24 | 17 | -0.012969 | -4.0 |
| w25 | 16 | -0.109383 | 7.987 |
| w26 | 20 | -0.126908 | -3.387 |
| w27 | 22 | -0.224395 | -18.015 |
| w28 | 17 | 0.146755 | 15.042 |
| w29 | 22 | 0.039583 | 8.572 |
| w30 | 24 | -0.168911 | 4.279 |
| w31 | 23 | 0.181176 | 6.372 |
| w32 | 20 | 0.034691 | 5.102 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | -0.015162 | -21.049 |
| w2 | 18 | 0.119839 | 10.485 |
| w3 | 15 | 0.064601 | 4.727 |
| w4 | 15 | -0.017172 | -20.377 |
| w5 | 20 | 0.005236 | -9.355 |
| w6 | 26 | 0.139148 | 34.103 |
| w7 | 18 | 0.06668 | 9.219 |
| w8 | 22 | 0.072389 | -4.497 |
| w9 | 17 | -0.014831 | -6.733 |
| w10 | 20 | 0.118405 | 6.538 |
| w11 | 27 | 0.08298 | 1.783 |
| w12 | 21 | 0.219615 | 19.775 |
| w13 | 16 | 0.112129 | -4.644 |
| w14 | 22 | 0.151644 | 8.96 |
| w15 | 21 | 0.031396 | 18.56 |
| w16 | 20 | -0.085846 | -8.216 |
| w17 | 24 | 0.278178 | 34.723 |
| w18 | 16 | 0.012514 | 13.514 |
| w19 | 22 | -0.018248 | 6.511 |
| w20 | 19 | -0.032695 | -5.989 |
| w21 | 21 | -0.019733 | 2.219 |
| w22 | 14 | -0.016514 | -5.593 |
| w23 | 17 | -0.001698 | -4.558 |
| w24 | 20 | 0.020961 | 9.963 |
| w25 | 20 | 0.196726 | 2.406 |
| w26 | 16 | -0.031416 | -3.943 |
| w27 | 25 | -0.082478 | -11.528 |
| w28 | 21 | -0.024937 | -4.965 |
| w29 | 19 | -0.033626 | -7.894 |
| w30 | 19 | -0.075407 | 4.915 |
| w31 | 26 | 0.031558 | -8.838 |
| w32 | 19 | 0.064641 | 1.667 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 162 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 20 | 0.085444 | 15.186 |
| w8 | 21 | 0.118683 | -2.038 |
| w9 | 13 | 0.018791 | 2.438 |
| w10 | 17 | 0.194019 | 10.12 |
| w11 | 25 | 0.071607 | 36.386 |
| w12 | 22 | 0.001046 | -14.786 |
| w13 | 20 | 0.118514 | 5.49 |
| w14 | 23 | 0.10608 | 2.983 |
| w15 | 18 | 0.20339 | 33.265 |
| w16 | 19 | -0.129177 | -32.155 |
| w17 | 17 | 0.149706 | 5.896 |
| w18 | 19 | -0.090696 | -5.471 |
| w19 | 23 | -0.11647 | -10.713 |
| w21 | 21 | 0.233126 | 38.665 |
| w22 | 18 | 0.070729 | -20.278 |
| w23 | 17 | 0.029553 | -8.131 |
| w24 | 17 | -0.146815 | -19.004 |
| w25 | 22 | 0.203916 | 9.065 |
| w26 | 29 | 0.025744 | 11.648 |
| w27 | 24 | -0.10175 | -25.129 |
| w28 | 22 | 0.157806 | 8.153 |
| w29 | 24 | 0.011181 | 9.209 |
| w30 | 18 | -0.318459 | -5.568 |
| w31 | 26 | -0.006489 | -5.041 |
| w32 | 21 | -0.015608 | 2.912 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 17 | 0.151682 | 4.439 |
| w9 | 15 | -0.096791 | -23.726 |
| w10 | 19 | 0.000167 | -3.712 |
| w11 | 21 | 0.080468 | -7.025 |
| w12 | 24 | 0.096384 | -4.62 |
| w13 | 25 | 0.103821 | -16.399 |
| w14 | 25 | 0.233282 | 13.555 |
| w15 | 24 | 0.088998 | 35.807 |
| w16 | 23 | 0.092432 | 3.372 |
| w17 | 18 | 0.29918 | 20.537 |
| w18 | 21 | -0.040713 | -3.289 |
| w19 | 20 | 0.056875 | 2.754 |
| w20 | 20 | -0.028753 | -16.386 |
| w21 | 18 | 0.08644 | -12.037 |
| w22 | 20 | 0.014993 | -5.089 |
| w23 | 17 | 0.180669 | 7.76 |
| w24 | 22 | -0.041259 | 1.304 |
| w25 | 24 | 0.082479 | 5.952 |
| w26 | 23 | 0.004198 | 6.357 |
| w27 | 24 | 0.075431 | 9.985 |
| w28 | 23 | 0.035322 | -7.552 |
| w29 | 23 | 0.04002 | 2.276 |
| w30 | 20 | -0.024345 | -7.504 |
| w31 | 24 | 0.186627 | 13.828 |
| w32 | 25 | 0.082195 | -0.073 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 20 | -0.016299 | -28.115 |
| w3 | 23 | -0.066444 | -5.729 |
| w4 | 16 | -0.156947 | -30.901 |
| w5 | 23 | -0.085867 | -20.623 |
| w6 | 24 | 0.113245 | 41.414 |
| w7 | 20 | -0.046523 | -0.544 |
| w8 | 14 | 0.033879 | -3.222 |
| w9 | 14 | 0.042996 | 15.179 |
| w10 | 21 | 0.013547 | 1.493 |
| w11 | 20 | 0.042569 | -0.155 |
| w12 | 18 | 0.231617 | 15.262 |
| w13 | 20 | 0.109464 | 3.003 |
| w14 | 23 | 0.094417 | 1.745 |
| w15 | 23 | -0.125196 | -4.641 |
| w16 | 21 | -0.061902 | -14.872 |
| w17 | 19 | 0.212619 | 17.269 |
| w18 | 20 | -0.040561 | -8.785 |
| w19 | 21 | 0.145976 | 19.178 |
| w20 | 22 | -0.083211 | -15.506 |
| w21 | 18 | 0.044152 | -12.689 |
| w22 | 18 | 0.024795 | 3.68 |
| w23 | 14 | 0.077467 | 2.181 |
| w24 | 24 | -0.061296 | -4.341 |
| w25 | 21 | -0.010644 | 22.541 |
| w26 | 20 | -0.031106 | -1.367 |
| w27 | 24 | 0.054002 | 3.436 |
| w28 | 21 | 0.12953 | 3.178 |
| w29 | 19 | 0.058694 | 7.492 |
| w30 | 17 | -0.076144 | 12.578 |
| w31 | 21 | 0.173189 | 10.552 |
| w32 | 19 | 0.025684 | -5.619 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 26 | 0.081683 | 10.187 |
| w12 | 22 | 0.108273 | -13.011 |
| w13 | 21 | 0.123639 | 3.264 |
| w14 | 25 | 0.175359 | 12.628 |
| w15 | 27 | -0.024154 | -4.726 |
| w16 | 19 | -0.076094 | -10.833 |
| w17 | 17 | 0.128681 | 16.066 |
| w18 | 16 | -0.078496 | -9.148 |
| w19 | 22 | -0.162532 | 2.038 |
| w20 | 19 | -0.045954 | -3.555 |
| w21 | 18 | 0.035006 | -9.372 |
| w22 | 22 | -0.016888 | -8.562 |
| w23 | 18 | 0.101256 | 10.278 |
| w24 | 22 | -0.015317 | -7.098 |
| w25 | 27 | 0.188026 | 16.186 |
| w26 | 23 | 0.085212 | 11.309 |
| w27 | 29 | -0.069859 | -2.602 |
| w28 | 19 | 0.109844 | 3.054 |
| w29 | 21 | 0.053241 | 14.993 |
| w30 | 20 | -0.129787 | -1.695 |
| w31 | 27 | 0.092225 | -4.561 |
| w32 | 18 | -0.004341 | 0.48 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | 0.065591 | -6.227 |
| w14 | 23 | -0.023135 | -6.368 |
| w15 | 25 | -0.006233 | -1.557 |
| w16 | 24 | -0.004952 | -9.496 |
| w17 | 20 | -0.001079 | -1.846 |
| w18 | 15 | 0.125977 | 43.113 |
| w19 | 28 | 0.192851 | 13.818 |
| w20 | 23 | -0.084064 | -11.733 |
| w21 | 21 | 0.072721 | -4.338 |
| w22 | 21 | 0.100491 | -0.132 |
| w23 | 16 | 0.076811 | 6.154 |
| w24 | 22 | 0.116684 | 12.812 |
| w25 | 18 | 0.107132 | 11.432 |
| w26 | 22 | 0.104766 | 2.607 |
| w27 | 23 | 0.03618 | 0.804 |
| w28 | 20 | 0.069576 | 1.65 |
| w29 | 20 | 0.102641 | 14.744 |
| w30 | 20 | -0.083957 | 0.454 |
| w31 | 28 | 0.083858 | -12.544 |
| w32 | 24 | -0.008688 | -18.037 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 17 | 0.075344 | 10.48 |
| w16 | 19 | -0.179247 | -19.12 |
| w17 | 18 | 0.21052 | 30.415 |
| w18 | 18 | -0.048884 | 3.371 |
| w19 | 26 | 0.204463 | 18.974 |
| w20 | 21 | -0.07921 | -18.92 |
| w21 | 11 | 0.085374 | 3.742 |
| w22 | 22 | 0.015291 | 14.477 |
| w23 | 18 | 0.154373 | 18.617 |
| w24 | 23 | 0.038368 | 26.105 |
| w25 | 27 | 0.203492 | 28.326 |
| w26 | 22 | 0.065265 | 8.977 |
| w27 | 28 | 0.005725 | 9.455 |
| w28 | 23 | 0.167113 | -1.263 |
| w29 | 18 | 0.06733 | 15.558 |
| w30 | 17 | -0.146858 | -3.931 |
| w31 | 26 | 0.098183 | 1.017 |
| w32 | 20 | 0.012887 | 3.057 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 17 | 0.046024 | 19.701 |
| w16 | 21 | -0.145903 | -3.084 |
| w17 | 16 | 0.252485 | 8.486 |
| w18 | 16 | 0.000188 | 10.918 |
| w19 | 20 | -0.038522 | -0.938 |
| w20 | 10 | 0.253628 | 14.055 |
| w21 | 21 | 0.018683 | -12.177 |
| w22 | 22 | -0.020165 | -3.621 |
| w23 | 24 | -0.15915 | -17.011 |
| w24 | 17 | 0.042501 | 3.341 |
| w25 | 22 | -0.008284 | 1.308 |
| w26 | 23 | 0.131792 | 21.09 |
| w27 | 19 | -0.072302 | -78.332 |
| w28 | 18 | 0.156951 | 20.2 |
| w29 | 24 | 0.101936 | 6.437 |
| w30 | 18 | 0.018888 | -0.266 |
| w31 | 21 | 0.083278 | 6.346 |
| w32 | 23 | 0.037882 | -0.409 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 20 | 0.181771 | 14.86 |
| w18 | 14 | 0.038048 | 18.632 |
| w19 | 23 | 0.053452 | 6.294 |
| w20 | 21 | -0.017011 | -1.261 |
| w21 | 24 | 0.079203 | -10.632 |
| w22 | 24 | 0.056034 | 6.355 |
| w23 | 14 | 0.122023 | 7.129 |
| w24 | 23 | -0.032647 | -3.729 |
| w25 | 27 | 0.086287 | 22.224 |
| w26 | 23 | -0.016363 | 6.708 |
| w27 | 27 | 0.036983 | 13.0 |
| w28 | 19 | 0.092362 | -3.16 |
| w29 | 22 | 0.091978 | 17.82 |
| w30 | 21 | -0.092999 | -5.021 |
| w31 | 22 | -0.018481 | -12.312 |
| w32 | 22 | 0.093645 | 0.358 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 20 | 0.060641 | -9.668 |
| w22 | 21 | -0.009878 | -0.334 |
| w23 | 22 | 0.103226 | 3.663 |
| w24 | 25 | 0.073541 | 8.629 |
| w25 | 29 | 0.065908 | 22.985 |
| w26 | 17 | 0.026111 | 18.997 |
| w27 | 25 | 0.023267 | 3.057 |
| w28 | 26 | 0.083136 | 4.457 |
| w29 | 23 | 0.045593 | 12.087 |
| w30 | 17 | -0.104968 | 0.646 |
| w31 | 27 | 0.078716 | -2.745 |
| w32 | 24 | 0.063738 | 13.478 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 19 | 0.034619 | 6.22 |
| w23 | 17 | 0.111257 | 8.309 |
| w24 | 25 | 0.122049 | 42.482 |
| w25 | 21 | 0.225537 | 31.152 |
| w26 | 21 | -0.026185 | -10.011 |
| w27 | 25 | 0.132511 | 11.436 |
| w28 | 23 | 0.076313 | -6.603 |
| w29 | 22 | 0.050029 | 7.167 |
| w30 | 17 | -0.027834 | 10.971 |
| w31 | 18 | 0.047952 | -8.217 |
| w32 | 22 | -0.003212 | 2.294 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 22 | 0.113603 | 3.994 |
| w26 | 20 | 0.109783 | 18.504 |
| w27 | 21 | 0.03958 | 4.264 |
| w28 | 22 | 0.154561 | 16.358 |
| w29 | 18 | 0.157798 | 12.277 |
| w30 | 21 | -0.153004 | -1.979 |
| w31 | 26 | 0.084601 | -4.179 |
| w32 | 23 | 0.167204 | 21.777 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 21 | -0.333628 | -59.627 |
| w6 | 20 | 0.004653 | 12.772 |
| w7 | 17 | 0.035082 | 10.243 |
| w8 | 19 | -0.069936 | -12.229 |
| w9 | 20 | 0.036324 | 0.374 |
| w10 | 18 | -0.022002 | -7.763 |
| w11 | 23 | 0.056284 | -2.586 |
| w12 | 26 | 0.152282 | -3.518 |
| w13 | 18 | 0.123199 | 6.54 |
| w14 | 22 | -0.001902 | -0.487 |
| w15 | 21 | 0.109395 | 32.409 |
| w16 | 26 | -0.019442 | -11.249 |
| w17 | 20 | 0.165342 | 21.041 |
| w18 | 14 | 0.022777 | -3.435 |
| w19 | 20 | 0.090408 | 37.81 |
| w20 | 19 | 0.093695 | 0.669 |
| w21 | 22 | 0.050621 | -17.642 |
| w22 | 22 | -0.036371 | 1.147 |
| w23 | 22 | 0.003695 | -2.516 |
| w24 | 24 | 0.018428 | 12.453 |
| w25 | 26 | 0.087583 | -13.45 |
| w26 | 17 | 0.095976 | 29.191 |
| w27 | 23 | 0.067532 | -7.568 |
| w28 | 20 | 0.020839 | 7.905 |
| w29 | 17 | 0.023507 | 15.112 |
| w30 | 19 | -0.089648 | -15.568 |
| w31 | 23 | -0.005646 | 6.482 |
| w32 | 20 | 0.005665 | -6.169 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 27 | 0.120319 | 26.634 |
| w7 | 25 | -0.052956 | -1.85 |
| w8 | 21 | -0.022404 | -2.55 |
| w9 | 20 | 0.153394 | 21.624 |
| w10 | 21 | 0.044191 | -21.652 |
| w11 | 20 | 0.1001 | 5.618 |
| w12 | 24 | 0.12448 | 15.422 |
| w13 | 19 | 0.151255 | 2.026 |
| w14 | 26 | 0.142092 | -7.547 |
| w15 | 25 | 0.074444 | 12.629 |
| w16 | 23 | 0.198561 | 37.891 |
| w17 | 22 | 0.022122 | -4.33 |
| w18 | 25 | -0.077858 | 1.13 |
| w19 | 22 | 0.062089 | 9.759 |
| w20 | 18 | 0.112778 | 8.083 |
| w21 | 27 | -0.02512 | 7.863 |
| w22 | 19 | 0.012986 | 10.046 |
| w23 | 20 | -0.048543 | -8.077 |
| w24 | 22 | 0.200926 | 18.825 |
| w25 | 18 | -0.008215 | 5.329 |
| w26 | 22 | 0.077762 | -1.682 |
| w27 | 25 | 0.263873 | 9.149 |
| w28 | 22 | 0.006117 | -5.623 |
| w29 | 24 | 0.012056 | 18.69 |
| w30 | 19 | 0.182431 | 23.771 |
| w31 | 21 | -0.014188 | -11.235 |
| w32 | 14 | -0.090804 | -10.158 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.187371 | 21.796 |
| w18 | 23 | 0.168118 | 31.406 |
| w19 | 23 | 0.015958 | -0.457 |
| w20 | 27 | 0.107726 | 1.895 |
| w21 | 19 | 0.075468 | -1.496 |
| w22 | 25 | 0.117717 | 11.56 |
| w23 | 21 | -0.12035 | -4.628 |
| w24 | 21 | 0.164167 | 29.052 |
| w25 | 26 | 0.1523 | 5.468 |
| w26 | 20 | 0.197779 | 21.171 |
| w27 | 28 | 0.097119 | 27.997 |
| w28 | 22 | 0.202136 | 19.761 |
| w29 | 20 | -0.024455 | -7.169 |
| w30 | 20 | -0.1471 | -6.229 |
| w31 | 23 | 0.106562 | -2.569 |
| w32 | 27 | 0.030424 | -13.444 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.084335 | -5.926 |
| w19 | 24 | 0.012231 | -4.266 |
| w20 | 24 | -0.141899 | -15.343 |
| w21 | 23 | 0.119063 | -6.665 |
| w22 | 23 | 0.072183 | -3.652 |
| w23 | 18 | 0.027138 | 1.07 |
| w24 | 25 | -0.018408 | 9.901 |
| w25 | 26 | 0.138139 | 20.058 |
| w26 | 19 | 0.138411 | 33.21 |
| w27 | 19 | -0.013152 | -9.084 |
| w28 | 18 | 0.233856 | 4.515 |
| w29 | 23 | 0.0746 | 16.724 |
| w30 | 21 | -0.146323 | 5.588 |
| w31 | 27 | 0.121801 | 10.398 |
| w32 | 18 | 0.077686 | 1.877 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 21 | -0.094216 | -8.414 |
| w21 | 20 | 0.122851 | 18.119 |
| w22 | 23 | -0.060939 | 2.597 |
| w23 | 17 | -0.054625 | 2.009 |
| w24 | 25 | -0.140741 | -43.702 |
| w25 | 20 | 0.260496 | 21.703 |
| w26 | 26 | 0.153951 | 14.886 |
| w27 | 24 | 0.0098 | 4.481 |
| w28 | 23 | 0.170807 | 12.423 |
| w29 | 21 | 0.121652 | 19.64 |
| w30 | 23 | -0.106467 | 0.008 |
| w31 | 24 | 0.05439 | -10.677 |
| w32 | 24 | 0.054195 | 1.556 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 25 | 0.05542 | 2.614 |
| w23 | 21 | -0.094091 | -6.745 |
| w24 | 24 | -0.055736 | -7.911 |
| w25 | 25 | -0.02969 | 25.901 |
| w26 | 22 | 0.072983 | 2.899 |
| w27 | 23 | 0.064226 | 1.203 |
| w28 | 20 | 0.207695 | 6.788 |
| w29 | 23 | -0.056873 | 0.577 |
| w30 | 20 | -0.176415 | -2.519 |
| w31 | 26 | 0.177397 | 18.885 |
| w32 | 28 | 0.182948 | 14.585 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 24 | 0.202 | 10.283 |
| w29 | 22 | 0.067551 | 12.817 |
| w30 | 21 | -0.138634 | -3.523 |
| w31 | 27 | 0.085038 | 0.152 |
| w32 | 18 | -0.04045 | 0.893 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.083998 | -1.107 |
| w18 | 16 | 0.077156 | 9.121 |
| w19 | 20 | -0.145356 | -11.559 |
| w20 | 19 | 0.064817 | -4.997 |
| w21 | 21 | 0.007318 | -21.704 |
| w22 | 20 | -0.030182 | 0.951 |
| w23 | 16 | -0.052266 | -7.463 |
| w24 | 22 | -0.065398 | -6.267 |
| w25 | 23 | 0.094794 | 16.032 |
| w26 | 17 | 0.23161 | 21.002 |
| w27 | 27 | 0.116211 | 13.9 |
| w28 | 20 | 0.10141 | 1.767 |
| w29 | 21 | 0.09133 | 20.559 |
| w30 | 18 | -0.0734 | -4.283 |
| w31 | 25 | 0.065728 | -8.663 |
| w32 | 27 | 0.098697 | 3.56 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | -0.021405 | -6.67 |
| w19 | 21 | -0.085003 | -5.021 |
| w20 | 23 | 0.039897 | -6.538 |
| w21 | 14 | -0.009063 | -18.422 |
| w22 | 18 | 0.049811 | -43.446 |
| w23 | 18 | -0.180443 | -14.64 |
| w24 | 27 | -0.208617 | -11.746 |
| w25 | 21 | 0.054818 | 4.145 |
| w26 | 24 | 0.075359 | 7.932 |
| w27 | 18 | 0.143674 | 28.843 |
| w28 | 22 | 0.131809 | 6.936 |
| w29 | 21 | 0.117842 | 17.542 |
| w30 | 23 | -0.13057 | -4.886 |
| w31 | 28 | 0.036449 | -11.893 |
| w32 | 21 | 0.100396 | 2.898 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 22 | 0.085677 | 2.727 |
| w29 | 18 | 0.11159 | 7.246 |
| w30 | 24 | -0.179602 | -16.183 |
| w31 | 26 | 0.094981 | -12.989 |
| w32 | 19 | 0.037015 | 9.971 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 17 | 0.090456 | 41.431 |
| w16 | 15 | -0.004492 | -15.839 |
| w17 | 14 | 0.094055 | 11.117 |
| w18 | 18 | 0.030417 | 8.555 |
| w19 | 24 | 0.081273 | -15.895 |
| w20 | 17 | -0.045312 | -14.938 |
| w21 | 19 | 0.041348 | -2.087 |
| w22 | 23 | 0.118152 | -0.75 |
| w23 | 13 | -0.036385 | -12.819 |
| w24 | 24 | -0.191738 | -22.129 |
| w25 | 21 | 0.003683 | 7.337 |
| w26 | 20 | 0.034325 | 3.923 |
| w27 | 23 | -0.243265 | -32.18 |
| w28 | 26 | 0.095898 | -1.294 |
| w29 | 17 | 0.027915 | 12.093 |
| w30 | 19 | -0.185451 | -2.858 |
| w31 | 23 | -0.034526 | -6.113 |
| w32 | 16 | 0.100103 | 17.26 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 25 | -0.145842 | -38.06 |
| w26 | 27 | 0.051141 | 5.807 |
| w27 | 25 | 0.069209 | 4.355 |
| w28 | 23 | 0.118505 | -0.484 |
| w29 | 20 | 0.047818 | 7.672 |
| w30 | 15 | -0.147078 | -4.323 |
| w31 | 29 | 0.064554 | 3.922 |
| w32 | 32 | 0.082838 | 3.383 |

