# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 45 | -0.037408 | 0.603 |
| w2 | 25 | 0.165241 | 85.49 |
| w3 | 53 | -0.006371 | 90.039 |
| w4 | 33 | -0.010955 | 6.467 |
| w5 | 41 | 0.040574 | 97.737 |
| w6 | 45 | 0.094025 | 104.998 |
| w7 | 26 | -0.026921 | -5.001 |
| w8 | 19 | 0.073695 | 4.804 |
| w9 | 13 | -0.083267 | -11.522 |
| w10 | 34 | 0.06813 | 40.12 |
| w11 | 46 | 0.101702 | 50.597 |
| w12 | 16 | -0.017334 | -3.429 |
| w13 | 38 | 0.008798 | 14.297 |
| w14 | 34 | -0.013306 | 19.353 |
| w15 | 33 | 0.097393 | 141.304 |
| w16 | 45 | -0.008843 | 23.738 |
| w17 | 28 | 0.087739 | 13.16 |
| w18 | 33 | 0.056888 | 7.479 |
| w19 | 24 | -0.021702 | -6.497 |
| w20 | 17 | 0.010235 | -4.215 |
| w21 | 20 | -0.127551 | -17.434 |
| w22 | 37 | 0.023293 | 64.567 |
| w23 | 21 | 0.060953 | 5.896 |
| w24 | 35 | 0.020262 | 50.148 |
| w25 | 31 | 0.121812 | 56.501 |
| w26 | 28 | -0.071912 | -8.988 |
| w27 | 42 | 0.011392 | 55.223 |
| w28 | 19 | -0.008434 | -2.132 |
| w29 | 45 | 0.031593 | 11.949 |
| w30 | 17 | 3.1e-05 | -7.755 |
| w31 | 36 | -0.013069 | -8.519 |
| w32 | 26 | 0.157557 | 28.618 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | -0.10298 | -14.563 |
| w2 | 24 | 0.099996 | 26.972 |
| w3 | 31 | -0.160679 | -29.042 |
| w4 | 36 | 0.101471 | 69.582 |
| w5 | 62 | -0.000492 | 39.988 |
| w6 | 27 | 0.130989 | 111.985 |
| w7 | 27 | -0.088925 | -10.198 |
| w8 | 11 | 0.013277 | -2.654 |
| w9 | 18 | -0.164797 | -12.468 |
| w10 | 40 | -0.060205 | 19.895 |
| w11 | 33 | 0.041606 | 4.062 |
| w12 | 17 | -0.018575 | -4.317 |
| w13 | 37 | 0.018538 | 17.788 |
| w14 | 43 | -0.089556 | -1.288 |
| w15 | 44 | -0.012109 | 23.759 |
| w16 | 53 | -0.04235 | 11.551 |
| w17 | 27 | 0.056869 | 6.177 |
| w18 | 35 | 0.009272 | -2.07 |
| w19 | 21 | -0.013282 | -7.312 |
| w20 | 22 | -0.032199 | -8.53 |
| w21 | 38 | -0.073325 | -10.644 |
| w22 | 49 | -0.064892 | -4.064 |
| w23 | 31 | -0.129838 | -21.68 |
| w24 | 34 | -0.110622 | -12.537 |
| w25 | 34 | 0.002577 | 8.481 |
| w26 | 18 | -0.168144 | -10.765 |
| w27 | 49 | -0.019269 | 19.523 |
| w28 | 34 | -0.143401 | -17.4 |
| w29 | 45 | 0.011146 | 15.098 |
| w30 | 19 | -0.185892 | -27.07 |
| w31 | 22 | -0.048936 | -9.692 |
| w32 | 23 | 0.045162 | 1.216 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 201 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | 0.072908 | 6.078 |
| w8 | 8 | -0.019321 | -2.385 |
| w9 | 26 | 0.029008 | 3.097 |
| w10 | 18 | -0.137373 | -17.95 |
| w11 | 31 | 0.001963 | 1.881 |
| w12 | 27 | -0.084906 | -11.512 |
| w13 | 34 | 0.006355 | 7.861 |
| w14 | 37 | 0.058019 | 33.041 |
| w15 | 31 | 0.207651 | 141.228 |
| w16 | 39 | 0.028067 | 65.04 |
| w17 | 30 | 0.038349 | 14.929 |
| w18 | 31 | -0.111773 | -15.895 |
| w19 | 26 | -0.075406 | -12.556 |
| w21 | 5 | -0.02538 | -4.292 |
| w22 | 33 | -0.088831 | -5.396 |
| w23 | 18 | -0.070513 | -6.415 |
| w24 | 30 | 0.012091 | 17.002 |
| w25 | 27 | -0.054415 | -8.308 |
| w26 | 25 | 0.026656 | 10.093 |
| w27 | 26 | 0.347232 | 298.222 |
| w28 | 27 | -0.120262 | -11.719 |
| w29 | 32 | 0.100422 | 36.884 |
| w30 | 15 | -0.060919 | -6.74 |
| w31 | 25 | -0.020504 | -7.096 |
| w32 | 15 | 0.112672 | 15.681 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 15 | 0.020602 | -3.617 |
| w9 | 18 | 0.027416 | -2.873 |
| w10 | 22 | 0.092203 | 40.784 |
| w11 | 24 | -0.044321 | -7.384 |
| w12 | 24 | 0.019194 | -2.835 |
| w13 | 28 | 0.03948 | 31.381 |
| w14 | 42 | -0.123052 | -11.515 |
| w15 | 42 | -0.105549 | -17.558 |
| w16 | 46 | 0.055296 | 47.604 |
| w17 | 32 | 0.018564 | 4.951 |
| w18 | 28 | -0.071676 | -14.57 |
| w19 | 18 | 0.01734 | -5.299 |
| w20 | 17 | -0.029442 | -5.578 |
| w21 | 32 | -0.187736 | -20.181 |
| w22 | 36 | 0.011792 | 13.121 |
| w23 | 17 | 0.22347 | 67.764 |
| w24 | 35 | -0.154542 | -19.989 |
| w25 | 40 | 0.106906 | 69.067 |
| w26 | 18 | -0.091155 | -10.724 |
| w27 | 45 | -0.022922 | 2.379 |
| w28 | 17 | -0.072534 | -10.353 |
| w29 | 74 | -0.212389 | -13.095 |
| w30 | 51 | -0.218999 | -25.195 |
| w31 | 16 | -0.0514 | -8.86 |
| w32 | 14 | 0.030235 | 2.699 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 29 | -0.007647 | 3.514 |
| w3 | 28 | 0.046604 | -2.706 |
| w4 | 48 | 0.008049 | 183.843 |
| w5 | 36 | 0.147582 | 118.139 |
| w6 | 36 | -0.010436 | 34.993 |
| w7 | 28 | 0.102472 | 22.369 |
| w8 | 14 | 0.029336 | -2.422 |
| w9 | 13 | -0.054588 | -4.638 |
| w10 | 31 | -0.01979 | 1.284 |
| w11 | 31 | 0.117633 | 31.337 |
| w12 | 21 | -0.038499 | -6.673 |
| w13 | 41 | 0.03341 | 42.729 |
| w14 | 51 | -0.023831 | 53.466 |
| w15 | 46 | -0.032605 | 15.909 |
| w16 | 52 | -0.052345 | 56.345 |
| w17 | 28 | 0.112961 | 53.911 |
| w18 | 42 | -0.056025 | -10.684 |
| w19 | 17 | 0.037884 | -0.598 |
| w20 | 17 | 0.030595 | -0.521 |
| w21 | 15 | -0.028367 | -6.788 |
| w22 | 45 | -0.044783 | 20.342 |
| w23 | 28 | -0.19496 | -22.369 |
| w24 | 35 | -0.016532 | 25.224 |
| w25 | 23 | 0.144064 | 62.909 |
| w26 | 15 | -0.002821 | -3.919 |
| w27 | 40 | -0.018841 | 12.098 |
| w28 | 5 | -0.055899 | -3.362 |
| w29 | 41 | -0.014373 | 57.164 |
| w30 | 16 | -0.082335 | -7.568 |
| w31 | 33 | -0.064169 | -15.298 |
| w32 | 30 | 0.095221 | 20.93 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 30 | -0.110013 | -13.632 |
| w12 | 24 | -0.063179 | -7.611 |
| w13 | 36 | 0.065021 | 38.685 |
| w14 | 48 | -0.014542 | 39.146 |
| w15 | 44 | -0.025957 | 5.39 |
| w16 | 48 | 0.095501 | 96.009 |
| w17 | 24 | 0.065551 | 57.841 |
| w18 | 9 | -0.126376 | -11.809 |
| w19 | 13 | 0.050395 | 3.726 |
| w20 | 25 | -0.056105 | -12.165 |
| w21 | 12 | -0.158411 | -12.224 |
| w22 | 43 | -0.042638 | 11.429 |
| w23 | 13 | -0.240385 | -12.694 |
| w24 | 31 | 0.137109 | 142.654 |
| w25 | 23 | 0.107366 | 13.347 |
| w26 | 18 | -0.070396 | -8.2 |
| w27 | 30 | 0.234372 | 148.784 |
| w28 | 17 | -0.164441 | -13.762 |
| w29 | 32 | 0.012661 | 9.776 |
| w30 | 12 | -0.0397 | -7.273 |
| w31 | 11 | -0.169491 | -8.117 |
| w32 | 25 | 0.029966 | -0.049 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 32 | -0.046788 | -14.015 |
| w14 | 45 | -0.024808 | 44.003 |
| w15 | 35 | -0.091218 | -11.366 |
| w16 | 53 | -0.023358 | 31.543 |
| w17 | 32 | 0.032985 | 16.71 |
| w18 | 45 | -0.162101 | -18.86 |
| w19 | 31 | -0.067902 | -13.896 |
| w20 | 36 | -0.053192 | -11.14 |
| w21 | 21 | -0.048081 | -11.409 |
| w22 | 40 | -0.005101 | 1.8 |
| w23 | 9 | -0.121365 | -6.598 |
| w24 | 38 | -0.04902 | 16.263 |
| w25 | 20 | 0.1074 | 15.352 |
| w26 | 7 | -0.183632 | -3.51 |
| w27 | 28 | 0.125958 | 47.707 |
| w28 | 16 | -0.09757 | -6.957 |
| w29 | 34 | -0.081716 | -18.095 |
| w30 | 7 | -0.015515 | -4.157 |
| w31 | 38 | -0.00902 | -5.754 |
| w32 | 34 | -0.083816 | -19.056 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | -0.113769 | -18.26 |
| w16 | 54 | 0.017472 | 54.893 |
| w17 | 32 | -0.087825 | -15.977 |
| w18 | 40 | -0.029527 | 4.893 |
| w19 | 12 | 0.004026 | -6.461 |
| w20 | 19 | -0.072391 | -10.601 |
| w21 | 13 | 0.025231 | -7.777 |
| w22 | 36 | -0.081883 | -9.413 |
| w23 | 4 | -0.098597 | -3.477 |
| w24 | 41 | 0.052923 | 70.817 |
| w25 | 31 | 0.109805 | 17.799 |
| w26 | 15 | -0.034937 | -6.179 |
| w27 | 29 | 0.233492 | 141.601 |
| w28 | 16 | -0.035546 | -5.12 |
| w29 | 31 | 0.056895 | 16.115 |
| w30 | 6 | -0.169232 | -5.648 |
| w31 | 31 | 0.010875 | -1.874 |
| w32 | 26 | -0.038749 | -9.959 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 54 | -0.016999 | 60.048 |
| w17 | 23 | 0.062776 | 14.109 |
| w18 | 34 | -0.111454 | -20.37 |
| w19 | 16 | -0.008867 | -5.23 |
| w20 | 45 | -0.119187 | -14.663 |
| w21 | 28 | -0.166493 | -18.383 |
| w22 | 50 | -0.080213 | -1.463 |
| w23 | 36 | -0.05613 | -1.806 |
| w24 | 46 | -0.082089 | 25.947 |
| w25 | 27 | 0.113357 | 33.23 |
| w26 | 44 | 0.062532 | 40.228 |
| w27 | 51 | 0.092281 | 186.757 |
| w28 | 42 | -0.242288 | -27.016 |
| w29 | 65 | -0.02998 | 39.312 |
| w30 | 15 | -0.133428 | -7.462 |
| w31 | 50 | -0.004215 | 17.195 |
| w32 | 37 | 0.078902 | 9.497 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 30 | 0.016356 | 7.168 |
| w18 | 32 | -0.049605 | -10.6 |
| w19 | 20 | 0.021145 | -4.08 |
| w20 | 19 | 0.019537 | -2.528 |
| w21 | 11 | -0.119263 | -14.964 |
| w22 | 39 | -0.049023 | 5.093 |
| w23 | 19 | -0.121182 | -11.88 |
| w24 | 44 | 0.02934 | 32.102 |
| w25 | 20 | 0.132911 | 23.321 |
| w26 | 18 | -0.139166 | -11.389 |
| w27 | 30 | 0.15321 | 59.229 |
| w28 | 13 | -0.079261 | -5.99 |
| w29 | 26 | -0.017611 | -7.043 |
| w30 | 20 | -0.015929 | -10.138 |
| w31 | 18 | -0.126086 | -9.324 |
| w32 | 19 | -0.033896 | -7.198 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | -0.044966 | -6.854 |
| w22 | 40 | 0.026342 | 24.986 |
| w23 | 13 | -0.058569 | -5.511 |
| w24 | 36 | 0.214656 | 146.683 |
| w25 | 33 | 0.047857 | 5.002 |
| w26 | 20 | -0.075892 | -9.054 |
| w27 | 43 | 0.048741 | 34.567 |
| w28 | 15 | -0.042604 | -5.872 |
| w29 | 40 | -0.028509 | -3.072 |
| w30 | 13 | 0.07858 | 5.797 |
| w31 | 24 | -0.106507 | -12.004 |
| w32 | 13 | 0.057138 | 4.795 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | -0.109668 | -6.914 |
| w24 | 34 | 0.081992 | 101.394 |
| w25 | 38 | 0.099826 | 43.623 |
| w26 | 37 | -0.05743 | -9.52 |
| w27 | 34 | 0.041107 | 16.69 |
| w28 | 13 | -0.076959 | -5.762 |
| w29 | 32 | 0.004075 | -1.34 |
| w30 | 24 | -0.033822 | -8.253 |
| w31 | 42 | -0.079437 | -10.518 |
| w32 | 34 | 0.05825 | 38.731 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 45 | -0.022128 | 1.926 |
| w26 | 23 | -0.081982 | -6.634 |
| w27 | 47 | -0.044771 | 57.69 |
| w28 | 14 | 0.096436 | 10.803 |
| w29 | 33 | -0.006023 | -0.856 |
| w30 | 15 | -0.038845 | -9.508 |
| w31 | 24 | -0.01072 | -7.054 |
| w32 | 20 | 0.072657 | 18.799 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 42 | -0.027927 | 7.079 |
| w7 | 26 | -0.015152 | -0.815 |
| w8 | 18 | -0.058086 | -8.863 |
| w9 | 18 | -0.038811 | -10.421 |
| w10 | 32 | 0.031217 | 8.985 |
| w11 | 39 | 0.044419 | 3.497 |
| w12 | 9 | -0.149961 | -9.14 |
| w13 | 34 | 0.119095 | 61.205 |
| w14 | 53 | -0.085177 | 11.268 |
| w15 | 33 | -0.12059 | -18.882 |
| w16 | 45 | 0.0391 | 59.647 |
| w17 | 30 | 0.03709 | 4.216 |
| w18 | 29 | -0.040201 | -8.259 |
| w19 | 27 | -0.003905 | -3.28 |
| w20 | 16 | 0.040327 | 0.143 |
| w21 | 12 | -0.101453 | -8.15 |
| w22 | 39 | -0.144625 | -21.151 |
| w23 | 17 | -0.108018 | -8.22 |
| w24 | 54 | -0.131979 | -17.31 |
| w25 | 22 | 0.08397 | 9.618 |
| w26 | 39 | 0.065301 | 25.766 |
| w27 | 38 | -0.07754 | 2.959 |
| w28 | 20 | -0.096306 | -9.832 |
| w29 | 41 | -0.007119 | 0.941 |
| w30 | 46 | 0.127542 | 162.63 |
| w31 | 25 | -0.005629 | -3.523 |
| w32 | 41 | 0.07999 | 61.575 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 23 | 0.131943 | 100.358 |
| w7 | 31 | -0.041692 | -6.431 |
| w8 | 15 | -0.083521 | -5.32 |
| w9 | 18 | -0.048249 | -12.06 |
| w10 | 45 | -0.039589 | 9.311 |
| w11 | 50 | -0.01012 | 0.717 |
| w12 | 14 | -0.074844 | -8.395 |
| w13 | 38 | 0.03217 | 31.686 |
| w14 | 50 | -0.120945 | 11.5 |
| w15 | 59 | -0.110692 | -2.63 |
| w16 | 42 | 0.014985 | 47.558 |
| w17 | 33 | 0.005555 | -1.55 |
| w18 | 34 | -0.184281 | -22.4 |
| w19 | 57 | -0.11613 | -19.954 |
| w20 | 29 | -0.010788 | -4.471 |
| w21 | 36 | -0.152135 | -24.458 |
| w22 | 39 | -0.035178 | -5.271 |
| w23 | 19 | 0.108565 | 11.489 |
| w24 | 53 | -0.124086 | -12.454 |
| w25 | 26 | -0.165509 | -31.947 |
| w26 | 36 | -0.022235 | 10.66 |
| w27 | 46 | -0.054237 | -9.995 |
| w28 | 49 | -0.024333 | 16.153 |
| w29 | 16 | 0.167453 | 46.65 |
| w30 | 64 | -0.178471 | -8.609 |
| w31 | 29 | 0.062897 | 14.324 |
| w32 | 37 | 0.042324 | 44.39 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 37 | -0.145922 | -23.066 |
| w18 | 53 | -0.138396 | -12.43 |
| w19 | 16 | -0.065231 | -13.716 |
| w20 | 27 | -0.071042 | -8.419 |
| w21 | 15 | -0.199946 | -20.04 |
| w22 | 28 | 0.075681 | 30.402 |
| w23 | 13 | -0.014225 | -5.89 |
| w24 | 39 | -0.143176 | -12.547 |
| w25 | 19 | 0.133111 | 20.772 |
| w26 | 19 | -0.039924 | -3.777 |
| w27 | 35 | 0.210106 | 127.569 |
| w28 | 29 | -0.02633 | -3.754 |
| w29 | 36 | 0.09364 | 25.641 |
| w30 | 7 | -0.063602 | -3.703 |
| w31 | 24 | -0.036695 | -8.868 |
| w32 | 41 | 0.026639 | 16.232 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 30 | -0.127936 | -18.083 |
| w19 | 16 | 0.070312 | 9.349 |
| w20 | 28 | -0.039771 | -6.753 |
| w21 | 19 | -0.080651 | -12.752 |
| w22 | 33 | 0.017771 | 16.73 |
| w23 | 28 | -0.105833 | -14.383 |
| w24 | 55 | -0.087679 | 16.188 |
| w25 | 29 | -0.001557 | -3.374 |
| w26 | 38 | -0.040718 | 2.551 |
| w27 | 48 | -0.028285 | 25.326 |
| w28 | 15 | -0.061517 | -5.187 |
| w29 | 53 | -0.118931 | -2.233 |
| w30 | 13 | -0.198015 | -10.166 |
| w31 | 12 | -0.138603 | -12.73 |
| w32 | 37 | 0.054651 | 16.326 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 20 | 0.009517 | -4.6 |
| w21 | 30 | -0.068603 | -14.918 |
| w22 | 52 | 0.022268 | 115.701 |
| w23 | 30 | 0.007061 | -0.065 |
| w24 | 47 | 0.116786 | 198.245 |
| w25 | 35 | -0.052103 | -10.612 |
| w26 | 24 | -0.063292 | -12.133 |
| w27 | 42 | -0.001084 | 3.816 |
| w28 | 9 | -0.040576 | -4.38 |
| w29 | 40 | -0.061924 | -6.094 |
| w30 | 8 | -0.050176 | -6.925 |
| w31 | 25 | -0.040289 | -8.799 |
| w32 | 36 | 0.03919 | 28.502 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 40 | 0.055614 | 21.805 |
| w23 | 26 | -0.142586 | -17.764 |
| w24 | 42 | -0.120455 | -2.224 |
| w25 | 45 | -0.065596 | -16.21 |
| w26 | 23 | -0.058442 | -10.335 |
| w27 | 38 | -0.04594 | -0.606 |
| w28 | 20 | -0.160306 | -11.956 |
| w29 | 32 | 0.028302 | 16.889 |
| w30 | 8 | -0.119369 | -6.016 |
| w31 | 26 | -0.068921 | -13.978 |
| w32 | 27 | 0.062949 | 11.676 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 16 | -0.080485 | -5.939 |
| w29 | 28 | 0.011509 | 3.123 |
| w30 | 10 | 0.017468 | -3.517 |
| w31 | 14 | -0.126796 | -11.362 |
| w32 | 33 | -0.001843 | 30.263 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.027752 | -7.881 |
| w19 | 11 | 0.021085 | -1.896 |
| w20 | 12 | 0.093533 | 5.731 |
| w21 | 9 | -0.12151 | -14.195 |
| w22 | 37 | -0.063316 | 8.628 |
| w23 | 17 | -0.153241 | -13.846 |
| w24 | 43 | -0.02263 | 33.397 |
| w25 | 26 | 0.125599 | 23.344 |
| w26 | 16 | -0.103884 | -8.564 |
| w27 | 36 | 0.062108 | 21.172 |
| w28 | 10 | -0.078469 | -3.736 |
| w29 | 27 | -0.050063 | -13.547 |
| w30 | 17 | -0.02246 | -3.664 |
| w31 | 29 | -0.10709 | -15.65 |
| w32 | 17 | 0.058211 | 4.399 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 22 | -0.004109 | -6.858 |
| w19 | 17 | -0.039289 | -8.443 |
| w20 | 20 | 0.0315 | 0.248 |
| w21 | 10 | -0.189124 | -15.819 |
| w22 | 38 | 0.09089 | 94.396 |
| w23 | 21 | -0.097067 | -9.592 |
| w24 | 42 | 0.00977 | 44.25 |
| w25 | 28 | 0.148152 | 58.083 |
| w26 | 22 | -0.057422 | -7.851 |
| w27 | 38 | 0.046795 | 17.2 |
| w28 | 7 | 0.006708 | -0.85 |
| w29 | 31 | -0.01454 | -5.508 |
| w30 | 9 | -0.050083 | -8.224 |
| w31 | 15 | -0.152867 | -9.64 |
| w32 | 16 | 0.001018 | -7.029 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 36 | 0.020009 | -0.891 |
| w30 | 23 | -0.076872 | -16.394 |
| w31 | 25 | 0.121558 | 21.988 |
| w32 | 31 | 0.041467 | 7.234 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 31 | 0.078836 | 44.56 |
| w16 | 51 | -0.029277 | 263.922 |
| w17 | 22 | 0.05492 | 5.642 |
| w18 | 23 | -0.162681 | -18.177 |
| w19 | 21 | -0.114681 | -15.947 |
| w20 | 13 | 0.040801 | -1.066 |
| w21 | 22 | 0.16933 | 73.991 |
| w22 | 42 | -0.136417 | -14.084 |
| w23 | 26 | -0.037052 | -8.393 |
| w24 | 41 | 0.019123 | 24.378 |
| w25 | 35 | 0.167986 | 87.816 |
| w26 | 32 | -0.107095 | -9.499 |
| w27 | 36 | 0.201958 | 152.939 |
| w28 | 10 | -0.071581 | -5.961 |
| w29 | 32 | 0.054206 | 16.352 |
| w30 | 14 | 0.029484 | -3.421 |
| w31 | 20 | 0.003371 | 0.501 |
| w32 | 17 | 0.099549 | 13.506 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 32 | 0.307504 | 202.381 |
| w26 | 31 | 0.082366 | 15.065 |
| w27 | 50 | 0.070501 | 51.817 |
| w28 | 12 | 0.028816 | -0.387 |
| w29 | 27 | 0.004381 | 2.325 |
| w30 | 11 | -0.037204 | -6.097 |
| w31 | 26 | -0.014894 | -4.539 |
| w32 | 28 | 0.083822 | 13.254 |

