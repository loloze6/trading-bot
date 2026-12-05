# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.062057 | -0.273 |
| w2 | 4 | 0.114871 | 5.988 |
| w3 | 1 | 0.03638 | 3.268 |
| w4 | 4 | 7.4e-05 | 1.162 |
| w5 | 12 | 0.155175 | 22.404 |
| w6 | 6 | 0.150116 | 31.121 |
| w7 | 8 | -0.138346 | -6.055 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.017145 | 0.0 |
| w10 | 2 | 0.13069 | 1.275 |
| w11 | 8 | 0.141615 | 28.692 |
| w12 | 0 | 0.071408 | 0.0 |
| w13 | 6 | 0.181771 | 15.335 |
| w14 | 4 | -0.002447 | 9.601 |
| w15 | 4 | -0.112481 | 0.068 |
| w16 | 7 | -0.132825 | 10.623 |
| w17 | 4 | 0.227769 | 12.009 |
| w18 | 0 | 0.133741 | 0.0 |
| w19 | 6 | -0.050076 | 1.855 |
| w20 | 1 | -0.024073 | -1.168 |
| w21 | 4 | 0.005072 | -1.954 |
| w22 | 0 | -0.062722 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.106764 | 10.766 |
| w25 | 1 | 0.047146 | 3.625 |
| w26 | 5 | 0.079782 | 1.332 |
| w27 | 1 | 0.099973 | 1.378 |
| w28 | 6 | -0.047784 | 8.061 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.118502 | -6.528 |
| w31 | 9 | 0.24695 | 16.525 |
| w32 | 2 | 0.055189 | -4.652 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.027932 | 0.0 |
| w4 | 5 | 0.052246 | 8.358 |
| w5 | 6 | -0.077819 | 9.822 |
| w6 | 2 | 0.040664 | -2.29 |
| w7 | 5 | -0.153811 | -6.314 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.139561 | 0.0 |
| w10 | 8 | 0.062606 | 2.843 |
| w11 | 6 | 0.120344 | 22.032 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.104945 | 4.786 |
| w14 | 3 | 0.084696 | 2.431 |
| w15 | 6 | -0.053705 | -12.315 |
| w16 | 10 | -0.209591 | -1.058 |
| w17 | 4 | 0.396043 | 23.883 |
| w18 | 3 | -0.062362 | -0.056 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.020716 | -2.673 |
| w21 | 8 | -0.030179 | 6.096 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.027854 | -0.835 |
| w24 | 0 | -0.017347 | 0.0 |
| w25 | 5 | 0.188566 | 4.727 |
| w26 | 4 | 0.171584 | 15.363 |
| w27 | 7 | -0.002944 | -3.57 |
| w28 | 13 | -0.081089 | 6.159 |
| w29 | 1 | 0.093756 | 0.87 |
| w30 | 2 | -0.103479 | -2.436 |
| w31 | 3 | -0.111991 | 3.724 |
| w32 | 1 | 0.051099 | 1.891 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | 0.186895 | 0.0 |
| w13 | 10 | 0.087447 | 5.059 |
| w14 | 2 | 0.064266 | -1.357 |
| w15 | 8 | 0.264538 | 9.394 |
| w16 | 7 | -0.083428 | -2.117 |
| w17 | 3 | 0.275515 | 9.826 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.199597 | -7.018 |
| w21 | 0 | 0.157815 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.015978 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.051949 | -0.351 |
| w26 | 5 | -0.085082 | 14.689 |
| w27 | 6 | 0.003973 | 5.3 |
| w28 | 13 | 0.031283 | 13.228 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.022221 | -2.698 |
| w32 | 1 | 0.047387 | 1.722 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.104413 | 2.059 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.117072 | 6.75 |
| w16 | 9 | 0.040165 | 9.476 |
| w17 | 4 | 0.373475 | 23.118 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.059744 | -9.017 |
| w21 | 7 | 0.069745 | -1.631 |
| w22 | 0 | -0.12333 | 0.0 |
| w23 | 4 | 0.213047 | 10.636 |
| w24 | 5 | 0.051355 | 0.908 |
| w25 | 10 | 0.034628 | -5.394 |
| w26 | 5 | 0.254861 | 12.547 |
| w27 | 2 | 0.095109 | 1.385 |
| w28 | 5 | -0.077888 | 1.692 |
| w29 | 2 | 0.005741 | -1.49 |
| w30 | 2 | 0.040537 | 0.41 |
| w31 | 2 | 0.030534 | 5.097 |
| w32 | 4 | 0.044871 | -1.555 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | -0.177339 | -4.258 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.106329 | 0.0 |
| w10 | 6 | 0.166428 | 4.135 |
| w11 | 3 | -0.040208 | -5.904 |
| w12 | 4 | 0.211661 | 12.639 |
| w13 | 11 | 0.086221 | 8.346 |
| w14 | 0 | -0.051476 | 0.0 |
| w15 | 3 | -0.054348 | -7.37 |
| w16 | 5 | 0.040428 | 12.433 |
| w17 | 2 | 0.35458 | 20.931 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.049013 | 4.53 |
| w20 | 5 | -0.057404 | -11.833 |
| w21 | 7 | 0.038496 | -1.004 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.001336 | 6.566 |
| w25 | 5 | 0.066257 | 7.824 |
| w26 | 6 | 0.01312 | -8.025 |
| w27 | 6 | -0.004533 | 3.303 |
| w28 | 11 | -0.063166 | -3.244 |
| w29 | 2 | -0.035475 | 0.992 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.096907 | -7.67 |
| w32 | 4 | 0.066533 | -2.001 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.034036 | 13.204 |
| w17 | 2 | 0.208242 | 16.826 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | 0.03769 | 0.0 |
| w20 | 2 | -0.118339 | 1.068 |
| w21 | 4 | -0.045082 | 1.765 |
| w22 | 2 | 0.025985 | 1.044 |
| w23 | 1 | -0.013221 | 2.202 |
| w24 | 5 | 0.115264 | 6.025 |
| w25 | 10 | 0.198421 | 15.865 |
| w26 | 6 | 0.182431 | 15.106 |
| w27 | 7 | -0.035968 | 9.318 |
| w28 | 12 | -0.020675 | -4.893 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | 0.042252 | 0.0 |
| w31 | 3 | 0.014787 | -0.279 |
| w32 | 6 | 0.048333 | -4.439 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.02211 | 1.646 |
| w19 | 2 | 0.061804 | -0.568 |
| w20 | 3 | -0.044106 | -4.678 |
| w21 | 6 | 0.044653 | -2.61 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.045135 | -3.445 |
| w25 | 11 | 0.111248 | 6.923 |
| w26 | 5 | 0.033044 | -9.724 |
| w27 | 10 | 0.121601 | 8.991 |
| w28 | 10 | -0.035675 | 0.313 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.04512 | -0.294 |
| w31 | 5 | -0.049465 | -4.592 |
| w32 | 3 | 0.068154 | -4.824 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.345077 | -4.159 |
| w21 | 3 | -0.046667 | 1.027 |
| w22 | 6 | -0.033732 | 23.514 |
| w23 | 2 | 0.018558 | -0.461 |
| w24 | 6 | -0.030949 | 0.685 |
| w25 | 9 | 0.224822 | 20.345 |
| w26 | 3 | 0.168101 | 14.048 |
| w27 | 6 | 0.114933 | 13.192 |
| w28 | 16 | 0.068332 | 2.728 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.071866 | 7.781 |
| w32 | 1 | 0.030606 | 1.026 |

- TRXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | 0.064152 | 0.0 |
| w21 | 3 | 0.046062 | 2.925 |
| w22 | 2 | 0.016536 | 0.558 |
| w23 | 2 | -0.02439 | 5.294 |
| w24 | 1 | -0.291273 | -2.016 |
| w25 | 4 | -0.107032 | -5.308 |
| w26 | 4 | -0.033465 | -4.568 |
| w27 | 3 | -0.063867 | -8.436 |
| w28 | 6 | 0.130699 | 1.306 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.039581 | -0.427 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.019485 | 1.909 |
| w25 | 7 | 0.215812 | 20.19 |
| w26 | 6 | 0.182329 | 6.261 |
| w27 | 3 | 0.140265 | 4.232 |
| w28 | 9 | -0.006397 | -7.149 |
| w29 | 3 | -0.074452 | -3.964 |
| w30 | 1 | -0.038138 | -5.166 |
| w31 | 9 | -0.014905 | 0.008 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 12 | 0.103331 | 3.661 |
| w27 | 2 | 0.008795 | -0.363 |
| w28 | 13 | 0.045212 | 14.947 |
| w29 | 2 | -0.013606 | 0.251 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.070733 | -0.395 |
| w32 | 2 | 0.065069 | 2.059 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.097569 | -0.491 |
| w28 | 11 | 0.0132 | -10.289 |
| w29 | 3 | 0.021344 | -2.034 |
| w30 | 1 | -0.007996 | 2.285 |
| w31 | 4 | 0.010024 | 0.181 |
| w32 | 3 | 0.0373 | -1.875 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 1 | -0.085782 | -2.023 |
| w31 | 4 | 0.022414 | -5.239 |
| w32 | 3 | 0.060279 | -1.947 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.021654 | 5.841 |
| w12 | 4 | 0.124589 | 4.448 |
| w13 | 7 | 0.128897 | 7.844 |
| w14 | 7 | -0.011998 | 10.368 |
| w15 | 4 | 0.166019 | 3.718 |
| w16 | 7 | 0.022099 | 9.331 |
| w17 | 5 | 0.260933 | 26.735 |
| w18 | 0 | -0.016351 | 0.0 |
| w19 | 2 | 0.070901 | 0.411 |
| w20 | 1 | -0.025565 | -5.466 |
| w21 | 2 | -0.027327 | 8.831 |
| w22 | 2 | -0.009935 | 3.255 |
| w23 | 6 | 0.071868 | -2.685 |
| w24 | 1 | None | -0.15 |
| w25 | 15 | 0.125137 | 4.322 |
| w26 | 7 | -0.030873 | 16.308 |
| w27 | 3 | -0.033908 | 3.039 |
| w28 | 10 | -0.053148 | -6.25 |
| w29 | 4 | -0.121865 | -0.389 |
| w30 | 4 | -0.126719 | -11.857 |
| w31 | 4 | 0.003419 | -4.496 |
| w32 | 2 | 0.012404 | -1.455 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 7 | 0.078895 | 10.807 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.160131 | 12.99 |
| w14 | 2 | 0.069668 | -2.752 |
| w15 | 1 | -0.09344 | -0.627 |
| w16 | 7 | 0.082403 | 36.695 |
| w17 | 2 | 0.026619 | 2.401 |
| w18 | 0 | 0.007861 | 0.0 |
| w19 | 3 | 0.086586 | 2.675 |
| w20 | 0 | -0.062088 | 0.0 |
| w21 | 2 | -0.090759 | 3.275 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.053644 | 3.764 |
| w26 | 4 | 0.105061 | 7.083 |
| w27 | 4 | -0.047961 | -0.764 |
| w28 | 6 | 0.066193 | 8.504 |
| w29 | 0 | 0.054348 | 0.0 |
| w30 | 4 | 0.049407 | 3.006 |
| w31 | 11 | 0.06222 | 1.195 |
| w32 | 0 | -0.125215 | 0.0 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.085192 | -2.688 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.0958 | -3.493 |
| w25 | 6 | 0.107653 | 7.719 |
| w26 | 10 | 0.19763 | 12.72 |
| w27 | 5 | 0.09636 | 10.841 |
| w28 | 14 | 0.109894 | 13.409 |
| w29 | 1 | -0.025386 | 0.149 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.034089 | -0.446 |
| w32 | 6 | 0.147055 | 0.272 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | -0.074192 | -2.361 |
| w24 | 5 | -0.066975 | -1.96 |
| w25 | 7 | 0.166052 | 26.982 |
| w26 | 6 | 0.050199 | 18.986 |
| w27 | 7 | 0.093378 | 3.5 |
| w28 | 10 | 0.095709 | -3.169 |
| w29 | 2 | -0.091599 | 0.399 |
| w30 | 2 | -0.032403 | 0.147 |
| w31 | 3 | -0.000927 | 3.654 |
| w32 | 5 | 0.017406 | 1.891 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 8 | 0.238662 | 1.368 |
| w26 | 8 | 0.175793 | 14.004 |
| w27 | 5 | 0.071671 | -2.466 |
| w28 | 9 | 0.043555 | -2.313 |
| w29 | 0 | -0.082788 | 0.0 |
| w30 | 2 | -0.052334 | 0.0 |
| w31 | 3 | -0.089278 | -7.729 |
| w32 | 5 | 0.075445 | -5.421 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 4 | 0.131864 | -1.652 |
| w28 | 7 | 0.034653 | -2.376 |
| w29 | 6 | -0.155164 | -9.837 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.02823 | 5.767 |
| w32 | 2 | 0.045634 | 0.526 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 770 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.055947 | 5.437 |
| w23 | 0 | 0.003116 | 0.0 |
| w24 | 6 | -0.033386 | -3.203 |
| w25 | 9 | 0.085549 | -1.273 |
| w26 | 9 | 0.20586 | 8.644 |
| w27 | 5 | 0.065304 | -0.115 |
| w28 | 9 | -0.01055 | -6.341 |
| w29 | 0 | -0.022564 | 0.0 |
| w30 | 3 | -0.067281 | -7.23 |
| w31 | 7 | 0.010962 | 3.6 |
| w32 | 5 | -0.001028 | -5.034 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | -0.024498 | 0.0 |
| w24 | 0 | -0.055941 | 0.0 |
| w25 | 9 | 0.070627 | 5.812 |
| w26 | 10 | 0.199784 | 16.205 |
| w27 | 3 | 0.20832 | 10.32 |
| w28 | 9 | 0.034405 | -4.151 |
| w29 | 2 | 0.005999 | 2.48 |
| w30 | 0 | -0.01274 | 0.0 |
| w31 | 4 | -0.009905 | -0.66 |
| w32 | 2 | 0.036468 | 0.52 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 770 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.064259 | -0.632 |
| w21 | 7 | 0.010395 | -12.875 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.013084 | -0.572 |
| w25 | 10 | 0.019962 | -10.099 |
| w26 | 13 | 0.198824 | 6.39 |
| w27 | 2 | 0.061462 | 26.214 |
| w28 | 11 | -0.00661 | -2.447 |
| w29 | 2 | -0.019339 | 0.218 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.047002 | -1.036 |
| w32 | 1 | 0.035037 | 1.042 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.005301 | -2.829 |
| w32 | 2 | 0.089462 | 3.007 |

