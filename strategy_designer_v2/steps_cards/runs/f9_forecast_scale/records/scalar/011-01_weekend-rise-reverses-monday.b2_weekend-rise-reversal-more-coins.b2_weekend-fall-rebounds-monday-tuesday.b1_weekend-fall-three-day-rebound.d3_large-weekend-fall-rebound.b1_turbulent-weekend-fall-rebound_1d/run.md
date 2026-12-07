# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.062057 | -0.295 |
| w2 | 4 | 0.114957 | 5.988 |
| w3 | 1 | 0.036386 | 3.268 |
| w4 | 4 | 7.4e-05 | 1.254 |
| w5 | 12 | 0.149426 | 22.475 |
| w6 | 6 | 0.147149 | 32.135 |
| w7 | 8 | -0.129711 | -6.175 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.017145 | 0.0 |
| w10 | 2 | 0.13069 | 1.375 |
| w11 | 8 | 0.141018 | 28.566 |
| w12 | 0 | 0.071408 | 0.0 |
| w13 | 6 | 0.181993 | 15.335 |
| w14 | 4 | -0.002447 | 9.601 |
| w15 | 4 | -0.112481 | 0.073 |
| w16 | 7 | -0.133247 | 10.733 |
| w17 | 4 | 0.225758 | 12.064 |
| w18 | 0 | 0.133741 | 0.0 |
| w19 | 6 | -0.04645 | 2.321 |
| w20 | 1 | -0.024073 | -1.26 |
| w21 | 5 | 0.001525 | -1.814 |
| w22 | 0 | -0.062722 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.106138 | 10.794 |
| w25 | 1 | 0.04716 | 3.625 |
| w26 | 7 | 0.082747 | 2.085 |
| w27 | 1 | 0.099989 | 1.378 |
| w28 | 6 | -0.044507 | 8.303 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.120239 | -6.723 |
| w31 | 9 | 0.249881 | 18.022 |
| w32 | 2 | 0.055189 | -5.016 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.027932 | 0.0 |
| w4 | 5 | 0.05219 | 8.358 |
| w5 | 6 | -0.076219 | 9.853 |
| w6 | 2 | 0.040664 | -2.471 |
| w7 | 5 | -0.153811 | -6.804 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.139561 | 0.0 |
| w10 | 8 | 0.062045 | 2.826 |
| w11 | 6 | 0.125184 | 22.608 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.10442 | 4.798 |
| w14 | 3 | 0.085295 | 2.287 |
| w15 | 6 | -0.056394 | -12.554 |
| w16 | 10 | -0.212747 | -1.027 |
| w17 | 4 | 0.396655 | 24.373 |
| w18 | 3 | -0.062362 | -0.06 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.020716 | -2.884 |
| w21 | 8 | -0.030875 | 6.832 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.027854 | -0.901 |
| w24 | 0 | -0.017347 | 0.0 |
| w25 | 5 | 0.188635 | 4.727 |
| w26 | 4 | 0.170819 | 15.721 |
| w27 | 7 | -0.005689 | -3.462 |
| w28 | 13 | -0.081217 | 6.292 |
| w29 | 1 | 0.093756 | 0.87 |
| w30 | 2 | -0.103479 | -2.436 |
| w31 | 3 | -0.111991 | 4.016 |
| w32 | 1 | 0.051099 | 1.891 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | 0.186895 | 0.0 |
| w13 | 10 | 0.087655 | 5.059 |
| w14 | 2 | 0.064266 | -1.468 |
| w15 | 8 | 0.252462 | 7.892 |
| w16 | 7 | -0.082026 | -2.016 |
| w17 | 3 | 0.272501 | 9.863 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.199597 | -7.573 |
| w21 | 0 | 0.157815 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.015978 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.051949 | -0.379 |
| w26 | 5 | -0.085128 | 14.351 |
| w27 | 6 | 0.00303 | 5.462 |
| w28 | 13 | 0.031879 | 13.915 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.023342 | -2.688 |
| w32 | 1 | 0.047387 | 1.722 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.106924 | 2.47 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.109879 | 6.535 |
| w16 | 9 | 0.045324 | 10.36 |
| w17 | 4 | 0.371815 | 23.952 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.06017 | -9.351 |
| w21 | 7 | 0.071488 | -1.601 |
| w22 | 0 | -0.12333 | 0.0 |
| w23 | 4 | 0.211649 | 10.741 |
| w24 | 5 | 0.051355 | 1.002 |
| w25 | 10 | 0.036482 | -5.27 |
| w26 | 5 | 0.254974 | 12.591 |
| w27 | 2 | 0.095259 | 1.385 |
| w28 | 5 | -0.072408 | 1.916 |
| w29 | 2 | 0.005741 | -1.49 |
| w30 | 2 | 0.040537 | 0.443 |
| w31 | 2 | 0.030973 | 5.097 |
| w32 | 4 | 0.044871 | -1.679 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | -0.173408 | -4.287 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.106329 | 0.0 |
| w10 | 6 | 0.162709 | 4.114 |
| w11 | 3 | -0.040389 | -5.904 |
| w12 | 4 | 0.211661 | 13.678 |
| w13 | 11 | 0.083872 | 8.387 |
| w14 | 0 | -0.051476 | 0.0 |
| w15 | 3 | -0.060809 | -7.921 |
| w16 | 5 | 0.040428 | 13.441 |
| w17 | 2 | 0.353969 | 20.931 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.049013 | 4.89 |
| w20 | 5 | -0.055973 | -12.239 |
| w21 | 7 | 0.040866 | -0.868 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.001276 | 6.515 |
| w25 | 5 | 0.068434 | 8.218 |
| w26 | 6 | 0.030929 | -7.159 |
| w27 | 6 | -0.002181 | 3.366 |
| w28 | 11 | -0.060304 | -3.2 |
| w29 | 2 | -0.035475 | 1.069 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.097178 | -7.67 |
| w32 | 4 | 0.066533 | -2.162 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.029757 | 13.961 |
| w17 | 2 | 0.208242 | 16.826 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | 0.03769 | 0.0 |
| w20 | 2 | -0.121511 | 0.755 |
| w21 | 4 | -0.044626 | 1.769 |
| w22 | 2 | 0.025985 | 1.126 |
| w23 | 1 | -0.013169 | 2.202 |
| w24 | 5 | 0.112997 | 5.931 |
| w25 | 10 | 0.194677 | 15.573 |
| w26 | 6 | 0.180935 | 14.903 |
| w27 | 7 | -0.041289 | 9.26 |
| w28 | 12 | -0.019962 | -4.705 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | 0.042252 | 0.0 |
| w31 | 3 | 0.012959 | -0.087 |
| w32 | 6 | 0.046711 | -4.402 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.02211 | 1.777 |
| w19 | 2 | 0.061804 | -0.614 |
| w20 | 3 | -0.043893 | -4.692 |
| w21 | 6 | 0.044614 | -2.61 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.044181 | -3.424 |
| w25 | 11 | 0.107935 | 6.832 |
| w26 | 5 | 0.033077 | -9.724 |
| w27 | 10 | 0.1213 | 9.089 |
| w28 | 10 | -0.035452 | 0.136 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.04512 | -0.317 |
| w31 | 5 | -0.049465 | -4.966 |
| w32 | 3 | 0.069685 | -5.283 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.345077 | -4.488 |
| w21 | 3 | -0.046668 | 1.027 |
| w22 | 6 | -0.033813 | 25.42 |
| w23 | 2 | 0.018558 | -0.497 |
| w24 | 6 | -0.033634 | 0.533 |
| w25 | 9 | 0.223551 | 21.295 |
| w26 | 3 | 0.168101 | 14.048 |
| w27 | 6 | 0.111389 | 13.234 |
| w28 | 16 | 0.068055 | 2.974 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.069225 | 7.854 |
| w32 | 1 | 0.030606 | 1.026 |

- TRXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | 0.064152 | 0.0 |
| w21 | 3 | 0.046062 | 2.925 |
| w22 | 2 | 0.016536 | 0.602 |
| w23 | 2 | -0.024868 | 5.294 |
| w24 | 1 | -0.291273 | -2.176 |
| w25 | 4 | -0.10631 | -5.317 |
| w26 | 4 | -0.033465 | -4.429 |
| w27 | 4 | -0.063867 | -9.113 |
| w28 | 6 | 0.129957 | 1.28 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.039581 | -0.461 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.019499 | 1.904 |
| w25 | 9 | 0.217429 | 20.332 |
| w26 | 6 | 0.188649 | 6.721 |
| w27 | 3 | 0.136701 | 4.178 |
| w28 | 9 | -0.006764 | -7.199 |
| w29 | 3 | -0.074452 | -4.273 |
| w30 | 1 | -0.038138 | -5.574 |
| w31 | 9 | -0.015037 | 0.639 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 12 | 0.104567 | 3.542 |
| w27 | 2 | 0.008795 | -0.392 |
| w28 | 13 | 0.046341 | 14.732 |
| w29 | 2 | -0.013606 | 0.27 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.070733 | -0.429 |
| w32 | 2 | 0.065069 | 2.222 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.097569 | -0.531 |
| w28 | 11 | 0.014658 | -10.052 |
| w29 | 3 | 0.020707 | -2.036 |
| w30 | 1 | -0.007931 | 2.285 |
| w31 | 4 | 0.010024 | 0.184 |
| w32 | 3 | 0.0373 | -2.029 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 1 | -0.085782 | -2.182 |
| w31 | 4 | 0.020592 | -5.375 |
| w32 | 5 | 0.060288 | -1.994 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.023017 | 5.702 |
| w12 | 4 | 0.125588 | 4.633 |
| w13 | 7 | 0.129188 | 7.844 |
| w14 | 7 | -0.014321 | 9.949 |
| w15 | 4 | 0.172276 | 4.307 |
| w16 | 7 | 0.021952 | 9.218 |
| w17 | 5 | 0.252588 | 27.653 |
| w18 | 0 | -0.016351 | 0.0 |
| w19 | 2 | 0.070901 | 0.443 |
| w20 | 1 | -0.025565 | -5.466 |
| w21 | 2 | -0.027327 | 9.544 |
| w22 | 2 | -0.009935 | 3.255 |
| w23 | 6 | 0.074176 | -2.677 |
| w24 | 1 | None | -0.15 |
| w25 | 15 | 0.12708 | 4.232 |
| w26 | 7 | -0.030499 | 16.365 |
| w27 | 3 | -0.035082 | 2.958 |
| w28 | 10 | -0.060573 | -7.085 |
| w29 | 4 | -0.121865 | -0.421 |
| w30 | 4 | -0.131308 | -12.258 |
| w31 | 4 | 0.004502 | -4.367 |
| w32 | 2 | 0.012404 | -1.571 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 7 | 0.078762 | 10.761 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.158217 | 12.978 |
| w14 | 2 | 0.069668 | -2.972 |
| w15 | 1 | -0.09344 | -0.677 |
| w16 | 7 | 0.078428 | 36.563 |
| w17 | 4 | 0.027376 | 3.066 |
| w18 | 0 | 0.007861 | 0.0 |
| w19 | 3 | 0.086586 | 2.887 |
| w20 | 0 | -0.062088 | 0.0 |
| w21 | 4 | -0.090759 | 3.948 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.054179 | 3.875 |
| w26 | 4 | 0.103497 | 7.116 |
| w27 | 4 | -0.047365 | -0.763 |
| w28 | 6 | 0.066437 | 8.487 |
| w29 | 0 | 0.054348 | 0.0 |
| w30 | 4 | 0.047799 | 2.488 |
| w31 | 11 | 0.066116 | 1.14 |
| w32 | 0 | -0.125215 | 0.0 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.085192 | -2.908 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.0958 | -3.769 |
| w25 | 6 | 0.108167 | 7.687 |
| w26 | 10 | 0.207059 | 14.366 |
| w27 | 5 | 0.102685 | 11.917 |
| w28 | 14 | 0.11041 | 13.558 |
| w29 | 1 | -0.025403 | 0.149 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.032263 | -0.314 |
| w32 | 6 | 0.147055 | 0.264 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | -0.074192 | -2.551 |
| w24 | 5 | -0.068508 | -2.079 |
| w25 | 7 | 0.165992 | 26.926 |
| w26 | 6 | 0.050624 | 19.158 |
| w27 | 7 | 0.094618 | 3.303 |
| w28 | 10 | 0.094046 | -3.332 |
| w29 | 2 | -0.091599 | 0.43 |
| w30 | 2 | -0.032403 | 0.159 |
| w31 | 3 | -0.002026 | 3.669 |
| w32 | 5 | 0.017406 | 2.031 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 8 | 0.237981 | 1.336 |
| w26 | 8 | 0.179001 | 14.865 |
| w27 | 5 | 0.071671 | -2.668 |
| w28 | 9 | 0.045054 | -2.195 |
| w29 | 0 | -0.082788 | 0.0 |
| w30 | 2 | -0.052334 | 0.0 |
| w31 | 4 | -0.087294 | -8.471 |
| w32 | 5 | 0.079009 | -5.205 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 4 | 0.131864 | -1.796 |
| w28 | 7 | 0.027174 | -3.154 |
| w29 | 6 | -0.152025 | -9.949 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.028302 | 5.652 |
| w32 | 2 | 0.045634 | 0.568 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 770 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.055947 | 5.873 |
| w23 | 0 | 0.003116 | 0.0 |
| w24 | 6 | -0.032499 | -3.144 |
| w25 | 9 | 0.084541 | -1.599 |
| w26 | 9 | 0.206291 | 8.542 |
| w27 | 6 | 0.063755 | 0.082 |
| w28 | 9 | -0.008171 | -6.252 |
| w29 | 0 | -0.022564 | 0.0 |
| w30 | 3 | -0.066204 | -7.256 |
| w31 | 7 | 0.00928 | 4.141 |
| w32 | 5 | -0.001028 | -5.439 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | -0.024498 | 0.0 |
| w24 | 0 | -0.055941 | 0.0 |
| w25 | 9 | 0.070613 | 5.63 |
| w26 | 10 | 0.204868 | 16.76 |
| w27 | 3 | 0.205574 | 10.25 |
| w28 | 9 | 0.036032 | -4.081 |
| w29 | 2 | 0.005999 | 2.48 |
| w30 | 0 | -0.01274 | 0.0 |
| w31 | 4 | -0.008616 | -0.887 |
| w32 | 2 | 0.036468 | 0.562 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 770 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.064259 | -0.689 |
| w21 | 7 | 0.010546 | -12.863 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.016296 | -0.474 |
| w25 | 10 | 0.021096 | -10.185 |
| w26 | 13 | 0.201254 | 6.577 |
| w27 | 2 | 0.061462 | 28.36 |
| w28 | 11 | -0.005797 | -2.583 |
| w29 | 2 | -0.019999 | 0.218 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.047751 | -0.845 |
| w32 | 1 | 0.035037 | 1.042 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.005505 | -3.14 |
| w32 | 2 | 0.089462 | 3.007 |

