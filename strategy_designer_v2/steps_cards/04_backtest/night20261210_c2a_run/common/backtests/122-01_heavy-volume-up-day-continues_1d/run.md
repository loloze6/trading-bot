# Backtest of 122-01_heavy-volume-up-day-continues_1d

- Plan: `../../../../../03_test_plan/night20261210_c2a_run/plans/122-01_heavy-volume-up-day-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 45 | -0.030019 | -0.844 |
| w2 | 36 | 0.151915 | 59.59 |
| w3 | 50 | 0.129254 | 89.174 |
| w4 | 48 | -0.048807 | -30.771 |
| w5 | 44 | -0.049543 | 88.27 |
| w6 | 47 | 0.162526 | 86.261 |
| w7 | 13 | -0.077929 | -20.526 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.00636 | -2.392 |
| w11 | 43 | 0.049323 | 32.942 |
| w12 | 11 | 0.047612 | -21.185 |
| w13 | 3 | -0.096222 | -7.232 |
| w14 | 26 | -0.163571 | 32.273 |
| w15 | 55 | 0.069335 | 124.369 |
| w16 | 34 | -0.090183 | 24.744 |
| w17 | 6 | -0.147844 | -20.533 |
| w18 | 17 | -0.121971 | -22.162 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | 0.073702 | 31.719 |
| w23 | 39 | -0.024278 | -10.025 |
| w24 | 19 | -0.078093 | 12.565 |
| w25 | 44 | -0.066346 | 33.795 |
| w26 | 24 | -0.101443 | -19.489 |
| w27 | 18 | 0.057453 | 52.619 |
| w28 | 19 | -0.070871 | -19.045 |
| w29 | 45 | -0.089657 | -2.255 |
| w30 | 21 | 0.0263 | -11.01 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.100372 | 0.0 |
| w2 | 32 | 0.073278 | -7.747 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | 0.035726 | 3.472 |
| w5 | 42 | 0.05156 | 62.916 |
| w6 | 34 | 0.060866 | 110.675 |
| w7 | 25 | -0.077667 | -12.524 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | -0.009661 | 9.237 |
| w11 | 32 | 0.069029 | -5.159 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.078752 | -7.288 |
| w14 | 7 | -0.000742 | -4.446 |
| w15 | 17 | -0.002886 | 38.988 |
| w16 | 45 | 0.082854 | 48.698 |
| w17 | 9 | -0.101401 | -0.425 |
| w18 | 7 | 0.004509 | -14.688 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.044345 | -5.62 |
| w22 | 29 | -0.036538 | 4.89 |
| w23 | 8 | -0.17889 | -15.179 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.186908 | -6.512 |
| w26 | 11 | -0.02992 | -4.493 |
| w27 | 11 | -0.032057 | -3.461 |
| w28 | 28 | 0.05964 | -21.243 |
| w29 | 5 | -0.171039 | -5.21 |
| w30 | 10 | -0.112909 | -20.724 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | -0.022022 | -7.224 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | -0.052361 | -7.465 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.079578 | -3.876 |
| w14 | 8 | -0.063015 | -4.419 |
| w15 | 37 | 0.132365 | 237.577 |
| w16 | 17 | -0.123806 | 107.033 |
| w17 | 13 | -0.285708 | -10.817 |
| w18 | 14 | -0.275967 | -14.659 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.003765 | 0.0 |
| w22 | 5 | -0.094441 | -2.714 |
| w23 | 40 | -0.103707 | 13.933 |
| w24 | 16 | -0.311169 | -17.435 |
| w25 | 6 | -0.094154 | -6.544 |
| w26 | 1 | -0.02978 | -0.126 |
| w27 | 12 | 0.120123 | 12.98 |
| w28 | 31 | -0.062007 | -13.233 |
| w29 | 19 | -0.078871 | -9.032 |
| w30 | 11 | -0.00375 | -10.589 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.055486 | -0.962 |
| w11 | 27 | -0.09222 | -4.811 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.052011 | -6.289 |
| w14 | 7 | -0.134354 | -11.07 |
| w15 | 10 | -0.046232 | -2.713 |
| w16 | 35 | -0.06339 | 53.419 |
| w17 | 6 | -0.235839 | -7.009 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.049789 | -16.465 |
| w23 | 15 | -0.106637 | -7.289 |
| w24 | 41 | -0.11947 | 12.353 |
| w25 | 30 | 0.104517 | 56.715 |
| w26 | 21 | 0.032591 | -7.499 |
| w27 | 12 | 0.091725 | -2.149 |
| w28 | 11 | -0.074767 | -20.822 |
| w29 | 17 | -0.140386 | 7.368 |
| w30 | 27 | -0.004601 | -25.675 |
| w31 | 8 | 0.012702 | -6.719 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 32 | -0.004231 | 12.504 |
| w3 | 21 | 0.112991 | -2.477 |
| w4 | 23 | 0.284416 | 211.096 |
| w5 | 42 | 0.037154 | 81.075 |
| w6 | 31 | 0.065181 | 86.572 |
| w7 | 21 | 0.049003 | -2.047 |
| w8 | 2 | -0.097736 | -0.234 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.001033 | -0.835 |
| w11 | 29 | 0.08826 | 32.575 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.096932 | -30.802 |
| w14 | 35 | 0.05659 | 70.034 |
| w15 | 47 | 0.076569 | 44.081 |
| w16 | 36 | 0.031177 | 97.458 |
| w17 | 21 | -0.199272 | 3.815 |
| w18 | 37 | -0.016619 | -12.186 |
| w19 | 3 | -0.131823 | -7.926 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 31 | 0.028999 | 13.045 |
| w23 | 36 | -0.100283 | -22.089 |
| w24 | 15 | -0.10611 | 4.685 |
| w25 | 39 | -0.039532 | 31.456 |
| w26 | 20 | -0.024104 | 7.254 |
| w27 | 9 | -0.1561 | -3.316 |
| w28 | 13 | -0.024069 | -17.203 |
| w29 | 19 | -0.08032 | 11.374 |
| w30 | 21 | 0.047018 | -21.717 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.132581 | -15.743 |
| w14 | 26 | -0.120366 | 67.352 |
| w15 | 25 | -0.156179 | -12.356 |
| w16 | 40 | 0.107038 | 113.178 |
| w17 | 27 | 0.004255 | 83.228 |
| w18 | 24 | -0.037203 | -15.435 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.029463 | -5.309 |
| w23 | 12 | -0.175746 | -44.013 |
| w24 | 14 | 0.23245 | 48.476 |
| w25 | 35 | 0.045518 | 0.759 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.016776 | 2.994 |
| w28 | 21 | -0.03192 | 13.693 |
| w29 | 1 | -0.09946 | -1.274 |
| w30 | 13 | -0.017121 | -15.549 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | 0.049528 | -17.515 |
| w14 | 11 | -0.085388 | 25.877 |
| w15 | 38 | -0.014427 | -4.154 |
| w16 | 28 | -0.049696 | 45.502 |
| w17 | 9 | -0.10299 | -9.402 |
| w18 | 27 | -0.171528 | -18.844 |
| w19 | 8 | -0.033261 | -6.8 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.171473 | -9.214 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.121187 | -7.34 |
| w25 | 32 | -0.024302 | 18.882 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.08037 | -5.126 |
| w28 | 10 | -0.089306 | -10.904 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 8 | -0.244385 | -3.148 |
| w16 | 29 | 0.035494 | 51.311 |
| w17 | 5 | -0.183066 | -14.902 |
| w18 | 25 | -0.091013 | -23.148 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.140959 | 42.84 |
| w25 | 22 | 0.080435 | 13.119 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.013736 | 0.946 |
| w28 | 16 | -0.056058 | -14.612 |
| w29 | 2 | -0.164925 | -8.55 |
| w30 | 8 | -0.017689 | -7.678 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 41 | 0.015859 | 83.236 |
| w17 | 17 | -0.16241 | -14.504 |
| w18 | 22 | -0.133694 | -3.361 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.16125 | -15.847 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.082837 | -5.205 |
| w23 | 42 | -0.044639 | 1.016 |
| w24 | 48 | 0.123101 | 67.175 |
| w25 | 42 | 0.069347 | 5.492 |
| w26 | 20 | -0.038987 | -7.562 |
| w27 | 44 | 0.142407 | 129.621 |
| w28 | 38 | -0.04296 | 2.877 |
| w29 | 48 | -0.041186 | 39.568 |
| w30 | 25 | -0.04375 | -14.625 |
| w31 | 10 | -0.015799 | 4.851 |
| w32 | 57 | 0.16724 | -4.648 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | -0.170984 | -14.913 |
| w18 | 17 | -0.061978 | -11.131 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.219524 | -12.066 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.110108 | 41.954 |
| w25 | 32 | -0.015715 | -1.796 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.091161 | -3.87 |
| w28 | 9 | 0.019431 | -5.751 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.023418 | -12.378 |
| w23 | 3 | -0.109179 | -4.598 |
| w24 | 13 | 0.131973 | 21.854 |
| w25 | 33 | -0.051632 | 25.987 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.108406 | -4.567 |
| w28 | 14 | 0.033227 | -9.96 |
| w29 | 1 | -0.044713 | -0.683 |
| w30 | 10 | 0.087329 | 9.896 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.150593 | 45.267 |
| w25 | 35 | -0.103784 | 50.164 |
| w26 | 10 | -0.181591 | -9.132 |
| w27 | 8 | -0.058777 | -7.71 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.003017 | -3.963 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.054537 | 5.638 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 33 | 0.012608 | 10.773 |
| w26 | 1 | -0.030014 | -2.355 |
| w27 | 30 | -0.059154 | 44.217 |
| w28 | 15 | -0.058092 | -22.007 |
| w29 | 16 | -0.102769 | -5.508 |
| w30 | 8 | -0.021897 | -7.109 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 22 | -0.00682 | 10.693 |
| w7 | 17 | -0.063543 | -8.591 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | -0.035017 | 11.206 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | -0.045861 | -14.695 |
| w14 | 32 | -0.057321 | 20.566 |
| w15 | 7 | -0.121595 | -13.161 |
| w16 | 37 | 0.042726 | 23.09 |
| w17 | 7 | -0.079413 | -18.03 |
| w18 | 12 | 0.145188 | 14.363 |
| w19 | 3 | -0.092442 | -4.968 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.054324 | -5.671 |
| w25 | 3 | -0.122073 | -2.436 |
| w26 | 8 | 0.105246 | 14.346 |
| w27 | 18 | 0.159532 | 56.069 |
| w28 | 8 | 0.08795 | 1.044 |
| w29 | 1 | -0.075551 | -3.528 |
| w30 | 37 | 0.216552 | 239.29 |
| w31 | 9 | -0.013417 | -17.779 |
| w32 | 13 | -0.015113 | 30.249 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 36 | -0.132873 | 89.978 |
| w7 | 21 | -0.194248 | -9.875 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 27 | -0.029015 | -5.597 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.091403 | -19.381 |
| w14 | 33 | -0.259129 | 18.652 |
| w15 | 41 | -0.191673 | 22.535 |
| w16 | 37 | -0.0417 | 99.189 |
| w17 | 13 | -0.100021 | -27.229 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.03454 | -20.742 |
| w23 | 13 | -0.129418 | -7.845 |
| w24 | 21 | -0.11334 | -5.545 |
| w25 | 2 | -0.017154 | -10.858 |
| w26 | 26 | -0.195069 | -1.124 |
| w27 | 19 | -0.136756 | -6.464 |
| w28 | 46 | -0.018457 | 23.032 |
| w29 | 38 | -0.046839 | -12.25 |
| w30 | 25 | -0.133733 | -6.291 |
| w31 | 12 | -0.05195 | -9.683 |
| w32 | 3 | 0.11603 | 24.052 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | -0.184452 | -24.002 |
| w18 | 27 | -0.01936 | 22.296 |
| w19 | 6 | -0.050022 | -13.579 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.27545 | -15.056 |
| w23 | 4 | -0.04787 | -10.093 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.025008 | -14.67 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.03845 | -4.221 |
| w28 | 12 | -0.055171 | -13.935 |
| w29 | 14 | -0.026654 | -4.067 |
| w30 | 8 | 0.020752 | -13.706 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | None | -0.055 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.049489 | -3.049 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.058924 | -7.875 |
| w25 | 33 | 0.014241 | 26.72 |
| w26 | 0 | None | 0.0 |
| w27 | 39 | 0.007667 | 63.402 |
| w28 | 23 | 0.022281 | -14.933 |
| w29 | 26 | 0.014162 | -14.353 |
| w30 | 10 | -0.03762 | -13.507 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | 0.055593 | 27.356 |
| w23 | 34 | 0.043355 | -11.039 |
| w24 | 34 | 0.089823 | 195.224 |
| w25 | 29 | -0.00464 | -8.334 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.059092 | -9.326 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.099515 | -6.186 |
| w30 | 6 | -0.029149 | -0.662 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.061428 | -22.566 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 26 | -0.208456 | -18.382 |
| w23 | 5 | -0.191895 | -16.422 |
| w24 | 9 | -0.123194 | 2.171 |
| w25 | 26 | 0.024361 | -35.863 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.087428 | -3.094 |
| w28 | 17 | 0.038653 | -2.242 |
| w29 | 0 | -0.060163 | 0.0 |
| w30 | 9 | -0.064178 | -10.453 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 14 | -0.091482 | -8.552 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.002044 | -1.835 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.070601 | -4.409 |
| w23 | 2 | -0.100379 | -4.154 |
| w24 | 16 | -0.132301 | 23.011 |
| w25 | 24 | 0.113173 | 37.399 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.121204 | -1.185 |
| w28 | 11 | -0.02252 | -8.88 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.074372 | -9.233 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.079694 | -11.945 |
| w23 | 13 | -0.102083 | -18.939 |
| w24 | 12 | -0.05561 | 4.984 |
| w25 | 27 | 0.047479 | 48.047 |
| w26 | 15 | 0.031613 | 1.547 |
| w27 | 6 | -0.102671 | -3.724 |
| w28 | 6 | -0.034859 | -13.284 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 1 | -0.056726 | -1.277 |
| w30 | 5 | -0.036476 | -9.673 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 11 | 0.09412 | 14.77 |
| w16 | 26 | 0.02036 | 315.972 |
| w17 | 30 | 0.106559 | 11.316 |
| w18 | 5 | 0.035529 | -3.056 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.067824 | -3.743 |
| w22 | 11 | -0.114383 | -16.566 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.007648 | 7.448 |
| w25 | 39 | 0.173794 | 84.867 |
| w26 | 17 | 0.0146 | -5.815 |
| w27 | 16 | 0.227662 | 87.133 |
| w28 | 16 | -0.01273 | -17.069 |
| w29 | 3 | -0.020395 | -0.563 |
| w30 | 14 | 0.035291 | -11.895 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 20 | -0.068584 | 15.101 |
| w26 | 31 | 0.056233 | 16.404 |
| w27 | 10 | -0.089433 | 0.451 |
| w28 | 6 | -0.127593 | -14.045 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

