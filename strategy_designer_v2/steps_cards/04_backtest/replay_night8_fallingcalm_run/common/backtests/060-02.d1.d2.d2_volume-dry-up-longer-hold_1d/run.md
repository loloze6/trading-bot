# Backtest of 060-02.d1.d2.d2_volume-dry-up-longer-hold_1d

- Plan: `../../../../../03_test_plan/replay_night8_fallingcalm_run/plans/060-02.d1.d2.d2_volume-dry-up-longer-hold_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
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
| w7 | 4 | 0.093658 | 6.17 |
| w8 | 11 | 0.113893 | 40.138 |
| w9 | 9 | 0.032843 | 17.749 |
| w10 | 4 | 0.058359 | -0.294 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.060982 | 19.721 |
| w13 | 2 | 0.026149 | 6.678 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.027318 | -19.322 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | 0.154402 | -1.202 |
| w20 | 13 | 0.071684 | 15.905 |
| w21 | 12 | 0.045373 | 4.921 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.203582 | 4.396 |
| w31 | 6 | -0.047963 | -22.088 |
| w32 | 8 | 0.012074 | -3.538 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.055436 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 3 | -0.131906 | -26.676 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.035926 | -4.017 |
| w8 | 14 | 0.130032 | 39.676 |
| w9 | 12 | 0.126833 | 26.855 |
| w10 | 2 | 0.053401 | -4.772 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | -0.124149 | 25.202 |
| w13 | 7 | -0.065796 | -38.907 |
| w14 | 4 | -0.068524 | 0.972 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.038487 | -15.143 |
| w18 | 4 | 0.083987 | 15.237 |
| w19 | 10 | -0.017687 | -4.811 |
| w20 | 13 | -0.012513 | -18.061 |
| w21 | 5 | 0.121672 | -1.177 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.008194 | 4.272 |
| w24 | 3 | 0.008849 | -2.582 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.095078 | -0.573 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.062775 | -14.775 |
| w29 | 2 | -0.138082 | -1.178 |
| w30 | 3 | 0.02212 | -1.396 |
| w31 | 10 | -0.120619 | -21.481 |
| w32 | 8 | -0.180065 | -25.39 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 9 | -0.033864 | 59.975 |
| w10 | 7 | 0.022731 | 5.328 |
| w11 | 9 | -0.023438 | -7.698 |
| w12 | 9 | 0.015764 | 11.583 |
| w13 | 7 | 0.041568 | -9.537 |
| w14 | 4 | 0.005998 | -4.905 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.034716 | -19.081 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.089736 | -3.388 |
| w21 | 0 | 0.003223 | 0.0 |
| w22 | 3 | 0.014728 | -11.415 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.026312 | -1.679 |
| w26 | 10 | 0.048942 | 28.867 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.02011 | 9.542 |
| w31 | 11 | -0.135005 | -30.485 |
| w32 | 11 | 0.026064 | -54.347 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | -0.032287 | -4.077 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.118682 | -18.096 |
| w13 | 2 | 0.01241 | 2.657 |
| w14 | 6 | -0.160617 | -1.618 |
| w15 | 2 | 0.108572 | -5.048 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.001186 | -10.022 |
| w18 | 9 | 0.02523 | -2.236 |
| w19 | 15 | 0.135266 | 14.111 |
| w20 | 14 | 0.080034 | -10.82 |
| w21 | 17 | -0.044326 | 13.735 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.021979 | 31.116 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.013271 | -4.041 |
| w27 | 4 | -0.071721 | -16.305 |
| w28 | 1 | -0.202818 | 0.11 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.121252 | -3.94 |
| w32 | 16 | -0.185107 | -48.894 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.182225 | 36.16 |
| w8 | 11 | 0.165008 | 44.965 |
| w9 | 11 | 0.055025 | 41.64 |
| w10 | 8 | -0.010822 | -8.051 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | 0.036486 | 9.539 |
| w13 | 4 | 0.000688 | 0.608 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 12 | 0.124343 | 12.893 |
| w20 | 14 | 0.040029 | -14.607 |
| w21 | 9 | 0.032405 | 14.478 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.104648 | -2.038 |
| w27 | 2 | 0.041393 | 4.434 |
| w28 | 9 | 0.02946 | -13.185 |
| w29 | 3 | -0.134262 | -24.311 |
| w30 | 5 | 0.08694 | 0.271 |
| w31 | 5 | -0.050543 | 6.278 |
| w32 | 7 | 0.065202 | 19.93 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.000337 | -23.682 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.173124 | -0.217 |
| w19 | 17 | 0.024208 | -11.437 |
| w20 | 11 | 0.051829 | 14.889 |
| w21 | 12 | -0.029999 | -25.624 |
| w22 | 6 | -0.008234 | -14.057 |
| w23 | 5 | 0.005479 | 27.389 |
| w24 | 2 | 0.030357 | 2.254 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.035363 | -4.092 |
| w27 | 4 | -0.00904 | 1.474 |
| w28 | 2 | -0.020503 | -2.384 |
| w29 | 6 | -0.010074 | -29.415 |
| w30 | 6 | 0.029253 | -9.575 |
| w31 | 9 | 0.137114 | 11.968 |
| w32 | 10 | -0.191113 | -49.194 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.12139 | -14.263 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | 0.151114 | 12.761 |
| w20 | 14 | 0.097995 | 13.26 |
| w21 | 10 | -0.097043 | 0.243 |
| w22 | 2 | 0.013818 | 4.352 |
| w23 | 12 | 0.06402 | 24.593 |
| w24 | 9 | 0.109962 | 25.273 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.103588 | 18.412 |
| w27 | 8 | -0.029149 | -17.366 |
| w28 | 9 | 0.036529 | -9.014 |
| w29 | 10 | -0.080804 | -28.97 |
| w30 | 14 | -0.023648 | 0.028 |
| w31 | 10 | -0.0561 | -21.615 |
| w32 | 8 | -0.005507 | 8.217 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.044088 | 1.702 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | -0.077343 | -0.838 |
| w20 | 13 | -0.058125 | -6.268 |
| w21 | 13 | -0.002939 | -33.601 |
| w22 | 14 | -0.084134 | -18.172 |
| w23 | 14 | 0.10547 | 63.525 |
| w24 | 8 | 0.004549 | -35.419 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.152407 | 5.702 |
| w27 | 3 | 0.000137 | -2.557 |
| w28 | 4 | -0.092178 | -13.079 |
| w29 | 7 | 0.049901 | 62.957 |
| w30 | 9 | 0.043618 | -14.405 |
| w31 | 15 | 0.113409 | 22.683 |
| w32 | 2 | -0.072572 | -4.329 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 12 | 0.156784 | -0.246 |
| w20 | 2 | -0.047345 | -0.695 |
| w21 | 4 | 0.065766 | 4.868 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.001509 | 3.253 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 14 | -0.215634 | -14.594 |
| w20 | 14 | 0.044861 | -15.115 |
| w21 | 8 | -0.060876 | 4.333 |
| w22 | 2 | -0.056628 | -12.614 |
| w23 | 9 | 0.010463 | 9.655 |
| w24 | 4 | 0.01685 | 25.477 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.029778 | -7.455 |
| w27 | 9 | -0.055157 | -26.662 |
| w28 | 7 | -0.010898 | -26.258 |
| w29 | 10 | 0.201367 | 7.116 |
| w30 | 7 | 0.005981 | -13.375 |
| w31 | 8 | -0.043337 | -2.777 |
| w32 | 9 | -0.027084 | 2.875 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.129577 | 42.501 |
| w24 | 4 | 0.068373 | 0.097 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.072251 | -3.796 |
| w27 | 2 | -0.030121 | -0.104 |
| w28 | 9 | 0.009039 | 12.23 |
| w29 | 10 | 0.014876 | -33.674 |
| w30 | 8 | 0.060168 | 18.861 |
| w31 | 7 | -0.166213 | -21.739 |
| w32 | 6 | -0.143892 | -42.765 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | -0.022836 | -50.745 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.06593 | -0.829 |
| w27 | 10 | -0.045203 | -41.755 |
| w28 | 10 | 0.166631 | -9.114 |
| w29 | 8 | 0.057768 | -12.668 |
| w30 | 5 | -0.021579 | -9.793 |
| w31 | 9 | -0.033436 | 5.513 |
| w32 | 3 | 0.026542 | -26.54 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.01674 | 25.974 |
| w28 | 8 | -0.065273 | -23.316 |
| w29 | 4 | -0.054204 | -22.365 |
| w30 | 4 | 0.054451 | -24.571 |
| w31 | 11 | -0.220956 | -23.189 |
| w32 | 10 | -0.114718 | -31.652 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | -0.064448 | -33.527 |
| w9 | 14 | -0.024552 | -9.749 |
| w10 | 7 | -0.052803 | -4.736 |
| w11 | 6 | -0.044315 | 22.716 |
| w12 | 12 | -0.182138 | -10.14 |
| w13 | 7 | 0.041172 | 108.415 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.013149 | -6.123 |
| w18 | 4 | 0.0343 | 19.354 |
| w19 | 7 | -0.252604 | -26.258 |
| w20 | 10 | -0.014999 | -30.936 |
| w21 | 17 | -0.02914 | 18.047 |
| w22 | 7 | -0.087775 | -19.663 |
| w23 | 14 | 0.128694 | 72.568 |
| w24 | 2 | -0.021926 | -2.98 |
| w25 | 4 | -0.020087 | -1.594 |
| w26 | 7 | 0.059358 | -15.044 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.063684 | 17.984 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.054538 | -10.864 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.219525 | 37.374 |
| w9 | 14 | 0.039572 | 13.701 |
| w10 | 5 | 0.064678 | -1.636 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | -0.127104 | -1.436 |
| w13 | 6 | 0.037889 | 37.203 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.019148 | -12.959 |
| w18 | 5 | 0.060245 | 6.649 |
| w19 | 8 | -0.240815 | -26.614 |
| w20 | 4 | -0.088898 | -7.122 |
| w21 | 9 | 0.077287 | 7.35 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.042477 | 0.0 |
| w24 | 2 | 0.162793 | 2.014 |
| w25 | 6 | 0.037459 | 5.491 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.108112 | -6.278 |
| w32 | 4 | -0.030901 | 5.29 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | -0.02032 | 2.705 |
| w20 | 12 | -0.009088 | -25.218 |
| w21 | 14 | 0.003063 | -2.765 |
| w22 | 4 | -0.003075 | -30.583 |
| w23 | 10 | 0.030044 | 13.743 |
| w24 | 10 | 0.038107 | 0.537 |
| w25 | 6 | -0.05805 | -17.833 |
| w26 | 12 | 0.049152 | -12.91 |
| w27 | 10 | 0.019122 | -10.889 |
| w28 | 2 | -0.009035 | -4.384 |
| w29 | 7 | -0.012296 | -32.523 |
| w30 | 5 | 0.009709 | -4.127 |
| w31 | 13 | 0.037474 | 1.827 |
| w32 | 5 | 0.16457 | 8.999 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 15 | 0.008591 | 7.475 |
| w21 | 10 | -0.046169 | 8.656 |
| w22 | 4 | -0.101917 | -28.163 |
| w23 | 13 | 0.053741 | -11.894 |
| w24 | 3 | 0.017942 | -11.78 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.074795 | -17.594 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.113856 | -18.371 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.051946 | -14.287 |
| w31 | 20 | 0.003022 | 1.62 |
| w32 | 12 | 0.029657 | -33.51 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.000101 | -15.659 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.007842 | -7.532 |
| w27 | 11 | -0.146217 | -36.498 |
| w28 | 11 | 0.051782 | 10.758 |
| w29 | 4 | 0.050024 | 7.149 |
| w30 | 13 | 0.044238 | -21.116 |
| w31 | 12 | -0.13587 | -36.399 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 10 | 0.02808 | 0.168 |
| w25 | 1 | None | -0.032 |
| w26 | 18 | 0.032418 | -21.209 |
| w27 | 7 | -0.199137 | -27.362 |
| w28 | 6 | -0.027507 | 3.995 |
| w29 | 5 | 0.050979 | 23.967 |
| w30 | 7 | 0.030998 | 8.371 |
| w31 | 3 | -0.015746 | 6.963 |
| w32 | 8 | 0.03198 | -21.865 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 12 | 0.078637 | 55.171 |
| w31 | 12 | -0.054604 | -10.374 |
| w32 | 0 | None | 0.0 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 19 | -0.014436 | -20.919 |
| w20 | 14 | -0.020526 | -27.452 |
| w21 | 13 | 0.073767 | 15.468 |
| w22 | 3 | -0.031906 | -12.314 |
| w23 | 7 | 0.094652 | 26.944 |
| w24 | 2 | 0.059615 | -0.573 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.09626 | -17.077 |
| w27 | 4 | 0.103311 | 0.308 |
| w28 | 6 | -0.070681 | 15.664 |
| w29 | 12 | 0.131546 | 8.381 |
| w30 | 10 | -0.01626 | 26.533 |
| w31 | 5 | -0.103709 | -10.194 |
| w32 | 5 | -0.203358 | -0.925 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 17 | 0.091574 | 5.569 |
| w21 | 9 | 0.019804 | 18.842 |
| w22 | 3 | -0.034368 | -16.555 |
| w23 | 6 | 0.039683 | 18.959 |
| w24 | 6 | -0.007468 | 16.713 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.052374 | 4.107 |
| w27 | 7 | 0.040799 | -18.702 |
| w28 | 11 | -0.045109 | -19.988 |
| w29 | 9 | 0.046318 | -27.967 |
| w30 | 9 | -0.031847 | -24.796 |
| w31 | 19 | 0.197825 | 32.106 |
| w32 | 12 | -0.106996 | -20.558 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 11 | -0.054458 | 16.879 |
| w32 | 3 | -0.091041 | 4.9 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.013221 | -4.515 |
| w19 | 16 | 0.109833 | -25.897 |
| w20 | 16 | -0.029677 | -12.366 |
| w21 | 4 | -0.004514 | -2.896 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.053092 | 3.322 |
| w24 | 2 | 0.013676 | 2.454 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.041655 | -13.438 |
| w27 | 2 | -0.048938 | -1.591 |
| w28 | 10 | -0.035173 | -3.05 |
| w29 | 6 | -0.066571 | -15.48 |
| w30 | 4 | -0.01295 | 28.873 |
| w31 | 9 | -0.023623 | -20.406 |
| w32 | 9 | 0.125996 | -16.006 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.085 | -9.998 |
| w28 | 15 | -0.011944 | -0.323 |
| w29 | 6 | -0.050434 | -16.812 |
| w30 | 15 | 0.13003 | -4.194 |
| w31 | 8 | -0.134324 | -20.824 |
| w32 | 15 | 0.083469 | -18.894 |

