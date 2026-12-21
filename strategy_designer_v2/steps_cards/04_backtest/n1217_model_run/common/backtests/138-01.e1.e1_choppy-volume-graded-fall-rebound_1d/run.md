# Backtest of 138-01.e1.e1_choppy-volume-graded-fall-rebound_1d

- Plan: `../../../../../03_test_plan/n1217_model_run/plans/138-01.e1.e1_choppy-volume-graded-fall-rebound_1d.md`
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
| w7 | 27 | 0.242466 | 21.006 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.120416 | 3.409 |
| w11 | 0 | None | 0.0 |
| w12 | 34 | 0.036177 | -1.671 |
| w13 | 30 | 0.14177 | 3.352 |
| w14 | 6 | -0.081692 | -0.073 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 27 | 0.259551 | 5.303 |
| w18 | 36 | 0.134223 | 20.311 |
| w19 | 8 | -0.059019 | -3.32 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.027617 | 10.903 |
| w23 | 7 | -0.127462 | -11.989 |
| w24 | 17 | -0.002485 | 10.443 |
| w25 | 0 | None | 0.0 |
| w26 | 33 | 0.100157 | 0.444 |
| w27 | 31 | -0.054491 | -0.435 |
| w28 | 31 | 0.18458 | 7.97 |
| w29 | 3 | 0.046592 | 0.404 |
| w30 | 20 | -0.133298 | -19.06 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.060498 | 8.333 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.19735 | 23.565 |
| w2 | 24 | 0.003655 | 1.331 |
| w3 | 38 | -0.022364 | 1.411 |
| w4 | 45 | -0.108964 | -6.247 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 17 | 0.05333 | 1.766 |
| w8 | 15 | -0.013456 | -3.046 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.136308 | 8.648 |
| w11 | 10 | -0.059329 | -4.903 |
| w12 | 0 | None | 0.0 |
| w13 | 28 | 0.118339 | -3.148 |
| w14 | 12 | 0.146409 | 18.454 |
| w15 | 35 | 0.016294 | 9.237 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.113963 | 6.68 |
| w18 | 34 | 0.003816 | 2.683 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 19 | 0.06702 | 6.021 |
| w22 | 11 | 0.259857 | 38.692 |
| w23 | 50 | -0.060461 | 1.844 |
| w24 | 13 | 0.008872 | 0.636 |
| w25 | 22 | -0.019873 | -5.633 |
| w26 | 14 | 0.073744 | 4.885 |
| w27 | 13 | 0.05419 | 11.177 |
| w28 | 10 | 0.052762 | -0.907 |
| w29 | 25 | 0.065376 | 1.742 |
| w30 | 23 | 0.018534 | -0.355 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.084319 | -7.948 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | 0.031879 | -1.301 |
| w8 | 15 | -0.032179 | -3.474 |
| w9 | 36 | -0.055847 | -3.288 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | -0.039452 | -10.976 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | -0.053106 | -12.1 |
| w14 | 8 | 0.195478 | 7.331 |
| w15 | 6 | 0.089548 | 2.508 |
| w16 | 18 | -0.058883 | 3.913 |
| w17 | 26 | 0.137833 | 33.384 |
| w18 | 54 | 0.086945 | 10.359 |
| w19 | 6 | 0.018622 | 2.048 |
| w21 | 9 | -0.006014 | 1.675 |
| w22 | 53 | 0.130832 | 30.437 |
| w23 | 0 | None | 0.0 |
| w24 | 35 | 0.023126 | 0.178 |
| w25 | 46 | 0.037936 | 1.086 |
| w26 | 22 | -0.026522 | 11.768 |
| w27 | 52 | 0.003568 | 49.265 |
| w28 | 13 | 0.149026 | 7.587 |
| w29 | 17 | -0.104797 | 6.059 |
| w30 | 20 | -0.00148 | -0.533 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.008016 | -3.367 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 13 | 0.042793 | -3.342 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.019015 | 3.715 |
| w11 | 3 | -0.042357 | -2.534 |
| w12 | 25 | -0.043817 | -16.015 |
| w13 | 23 | 0.135136 | 8.388 |
| w14 | 12 | 0.136626 | 9.649 |
| w15 | 45 | 0.070225 | 24.242 |
| w16 | 0 | None | 0.0 |
| w17 | 30 | 0.075167 | 2.87 |
| w18 | 31 | -0.11007 | -15.122 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | 0.024465 | 3.055 |
| w23 | 25 | 0.37591 | 90.579 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.035324 | 4.964 |
| w26 | 40 | 0.044322 | -7.159 |
| w27 | 11 | 0.137927 | 5.809 |
| w28 | 15 | -0.113529 | -15.956 |
| w29 | 26 | 0.1727 | 9.759 |
| w30 | 35 | 0.170978 | 20.033 |
| w31 | 24 | 0.172822 | 9.134 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 6 | 0.227183 | 13.741 |
| w3 | 16 | 0.052442 | 0.217 |
| w4 | 20 | -0.088757 | 2.514 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 18 | 0.027663 | -2.979 |
| w8 | 23 | 0.054678 | -2.059 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | 0.083897 | 6.263 |
| w11 | 12 | -0.055511 | -2.253 |
| w12 | 22 | -0.008786 | -10.068 |
| w13 | 35 | 0.238777 | 31.998 |
| w14 | 6 | -0.093338 | -1.155 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 25 | 0.114411 | 18.683 |
| w18 | 0 | None | 0.0 |
| w19 | 25 | -0.163141 | -19.792 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.011066 | 7.763 |
| w23 | 11 | -0.001441 | -3.381 |
| w24 | 12 | 0.047465 | 15.713 |
| w25 | 0 | None | 0.0 |
| w26 | 33 | -0.05606 | -22.549 |
| w27 | 12 | 0.06738 | 0.348 |
| w28 | 14 | 0.098046 | -4.128 |
| w29 | 16 | -0.100572 | 3.769 |
| w30 | 17 | -0.020512 | -9.921 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.091903 | 3.933 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 30 | 0.025013 | -7.372 |
| w14 | 9 | -0.042622 | 1.415 |
| w15 | 25 | 0.084894 | 19.318 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.068914 | 18.068 |
| w18 | 14 | 0.005153 | -1.674 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 41 | -0.005278 | 8.243 |
| w23 | 17 | -0.058481 | -25.194 |
| w24 | 9 | -0.045776 | 4.908 |
| w25 | 11 | -0.001397 | -4.155 |
| w26 | 7 | -0.022196 | -2.109 |
| w27 | 7 | 0.108925 | 11.75 |
| w28 | 28 | 0.062007 | 10.111 |
| w29 | 40 | -0.010251 | 7.506 |
| w30 | 7 | 0.067522 | 2.637 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.009296 | -4.538 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 16 | 0.077607 | -0.213 |
| w14 | 7 | -0.001025 | 0.511 |
| w15 | 5 | 0.321748 | 21.034 |
| w16 | 3 | -0.072808 | -3.348 |
| w17 | 27 | 0.094447 | 12.195 |
| w18 | 15 | 0.043135 | 10.245 |
| w19 | 49 | 0.180051 | 6.671 |
| w20 | 0 | None | 0.0 |
| w21 | 32 | -0.068752 | -12.17 |
| w22 | 44 | 0.108637 | 3.42 |
| w23 | 12 | 0.09032 | 0.424 |
| w24 | 16 | 0.023211 | 18.433 |
| w25 | 12 | -0.081597 | -9.295 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.2048 | 16.318 |
| w28 | 15 | 0.016076 | -2.217 |
| w29 | 22 | 0.007249 | -3.237 |
| w30 | 22 | 0.027284 | -4.173 |
| w31 | 0 | None | 0.0 |
| w32 | 24 | -0.138149 | -23.946 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 51 | 0.057784 | 5.747 |
| w16 | 4 | -0.098702 | -3.02 |
| w17 | 27 | 0.151337 | 12.102 |
| w18 | 24 | 0.418966 | 107.393 |
| w19 | 18 | -0.052928 | -11.093 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.0643 | -19.379 |
| w22 | 17 | -0.05747 | -3.35 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.114801 | 22.122 |
| w25 | 13 | 0.137967 | 0.148 |
| w26 | 16 | 0.086876 | 2.86 |
| w27 | 10 | 0.079051 | 22.855 |
| w28 | 16 | 0.004836 | 1.763 |
| w29 | 15 | 0.033325 | 6.524 |
| w30 | 20 | 0.021339 | -7.706 |
| w31 | 0 | None | 0.0 |
| w32 | 32 | -0.128247 | -20.453 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.087133 | 6.321 |
| w18 | 29 | 0.009271 | -0.393 |
| w19 | 1 | -0.033018 | -3.184 |
| w20 | 58 | 0.204264 | -1.281 |
| w21 | 4 | -0.075861 | -0.722 |
| w22 | 34 | 0.237814 | 27.1 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.104705 | 3.771 |
| w26 | 34 | 0.087661 | 32.559 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.146242 | 6.139 |
| w31 | 28 | -0.105435 | -7.867 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | 0.115033 | 8.857 |
| w18 | 43 | 0.138172 | 21.094 |
| w19 | 13 | -0.09494 | -9.066 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 58 | 0.206886 | 31.903 |
| w23 | 12 | 0.082364 | 1.991 |
| w24 | 9 | 0.050719 | 5.529 |
| w25 | 11 | 0.049212 | -1.121 |
| w26 | 26 | -0.003074 | -5.627 |
| w27 | 10 | 0.045504 | 2.56 |
| w28 | 14 | 0.026671 | -4.31 |
| w29 | 14 | 0.091884 | 1.022 |
| w30 | 29 | -0.026269 | -12.061 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 33 | 0.132223 | 15.304 |
| w23 | 14 | 0.081059 | 3.657 |
| w24 | 8 | 0.214532 | 60.155 |
| w25 | 1 | None | -0.031 |
| w26 | 30 | 0.031006 | -2.114 |
| w27 | 11 | 0.006186 | 9.081 |
| w28 | 13 | 0.043099 | -5.098 |
| w29 | 21 | -0.048526 | 0.749 |
| w30 | 8 | 0.000795 | 3.088 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.044206 | -1.141 |
| w24 | 9 | 0.028271 | 15.324 |
| w25 | 0 | None | 0.0 |
| w26 | 37 | 0.01286 | -5.92 |
| w27 | 14 | 0.011829 | 4.268 |
| w28 | 24 | -0.030022 | -11.647 |
| w29 | 22 | -0.051915 | -8.697 |
| w30 | 27 | -0.043006 | -5.153 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | 0.052882 | 19.494 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.008808 | -3.87 |
| w27 | 9 | 0.162668 | 3.828 |
| w28 | 19 | 0.045126 | -2.749 |
| w29 | 36 | 0.095554 | 10.162 |
| w30 | 21 | 0.024036 | -12.001 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 28 | 0.080176 | 16.76 |
| w7 | 25 | 0.125218 | 7.019 |
| w8 | 13 | 0.065087 | -2.657 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 28 | 0.11352 | 5.537 |
| w12 | 0 | None | 0.0 |
| w13 | 27 | -0.021532 | 3.761 |
| w14 | 10 | 0.008939 | 4.287 |
| w15 | 49 | 0.138457 | 24.418 |
| w16 | 14 | 0.065341 | 19.645 |
| w17 | 30 | 0.171218 | 6.562 |
| w18 | 28 | -0.048512 | -3.739 |
| w19 | 42 | -0.06732 | -11.931 |
| w20 | 8 | 0.068329 | -1.037 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | 0.222187 | 10.133 |
| w25 | 43 | -0.020676 | -2.507 |
| w26 | 26 | -0.060105 | -7.493 |
| w27 | 20 | -0.080716 | -5.01 |
| w28 | 13 | 0.022392 | -5.24 |
| w29 | 54 | -0.068049 | 2.211 |
| w30 | 0 | -0.014205 | 0.0 |
| w31 | 36 | 0.071691 | 6.761 |
| w32 | 28 | 0.164013 | 17.573 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 23 | 0.103726 | 3.066 |
| w8 | 16 | -0.007232 | -4.778 |
| w9 | 0 | None | 0.0 |
| w10 | 19 | -0.078864 | -3.758 |
| w11 | 14 | -0.008302 | 9.03 |
| w12 | 21 | -0.008965 | -6.371 |
| w13 | 43 | 0.057129 | -4.05 |
| w14 | 18 | 0.024037 | 1.998 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 41 | 0.280993 | 18.123 |
| w18 | 46 | -0.031917 | -7.065 |
| w19 | 33 | 0.052828 | -1.928 |
| w20 | 30 | -0.069052 | -19.787 |
| w21 | 13 | 0.03093 | 0.463 |
| w22 | 44 | 0.095574 | 16.103 |
| w23 | 46 | -0.036992 | -18.102 |
| w24 | 15 | 0.009088 | 4.283 |
| w25 | 32 | 0.215186 | 4.214 |
| w26 | 5 | 0.291637 | 15.532 |
| w27 | 39 | 0.035612 | 14.897 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.02792 | -6.662 |
| w30 | 25 | 0.031902 | 3.629 |
| w31 | 24 | 0.058201 | 5.66 |
| w32 | 34 | 0.086792 | 25.461 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 26 | 0.074993 | 3.797 |
| w18 | 21 | 0.115269 | 33.246 |
| w19 | 20 | 0.129544 | 0.524 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 30 | 0.164149 | 26.34 |
| w23 | 26 | 0.033668 | -8.711 |
| w24 | 23 | 0.153661 | 15.498 |
| w25 | 37 | 0.092062 | 10.11 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.262044 | 41.255 |
| w28 | 40 | 0.193417 | 24.749 |
| w29 | 30 | -0.087144 | -7.553 |
| w30 | 17 | -0.052412 | -12.879 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.130221 | -10.712 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | -0.008056 | 6.108 |
| w19 | 17 | 0.03823 | -2.915 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.051718 | -11.978 |
| w22 | 39 | 0.130571 | 16.499 |
| w23 | 33 | -0.078606 | -9.167 |
| w24 | 13 | -0.002212 | -2.741 |
| w25 | 11 | 0.112842 | 0.618 |
| w26 | 38 | -0.112798 | -10.541 |
| w27 | 2 | 0.157501 | -0.223 |
| w28 | 15 | 0.087763 | 21.132 |
| w29 | 29 | 0.130419 | 25.118 |
| w30 | 12 | 0.011032 | 0.856 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.026417 | -1.701 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 26 | -0.040472 | -9.33 |
| w22 | 9 | -0.041861 | 9.761 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.083732 | 1.512 |
| w25 | 11 | -0.018986 | -3.552 |
| w26 | 3 | 0.015504 | 1.016 |
| w27 | 16 | 0.060073 | 2.436 |
| w28 | 22 | -0.053932 | -7.524 |
| w29 | 16 | -0.058727 | 0.682 |
| w30 | 17 | 0.002633 | -12.357 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | 0.10712 | 14.49 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | 0.13005 | 6.557 |
| w23 | 51 | 0.162833 | 6.009 |
| w24 | 15 | 0.155338 | 31.929 |
| w25 | 20 | 0.028438 | 12.225 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.100433 | 5.879 |
| w28 | 12 | 0.021344 | -1.617 |
| w29 | 16 | -0.081209 | -3.153 |
| w30 | 12 | 0.054164 | 0.695 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.038606 | 1.237 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 15 | 0.003457 | 0.396 |
| w29 | 20 | -0.021871 | -4.129 |
| w30 | 31 | 0.023326 | -13.394 |
| w31 | 0 | None | 0.0 |
| w32 | 45 | -0.018615 | 0.047 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.099264 | -11.397 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 38 | 0.334559 | 48.636 |
| w23 | 15 | 0.048926 | 0.774 |
| w24 | 8 | 0.019612 | 10.466 |
| w25 | 13 | 0.097715 | 2.133 |
| w26 | 6 | 0.018152 | -0.217 |
| w27 | 12 | 0.068889 | 5.16 |
| w28 | 14 | -0.131195 | -6.337 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.125554 | -6.133 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.101312 | -8.013 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 20 | 0.046302 | 2.929 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.240627 | 25.426 |
| w23 | 29 | -0.021072 | -10.693 |
| w24 | 11 | 0.035106 | 4.291 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.125021 | 1.521 |
| w27 | 9 | 0.011874 | 8.838 |
| w28 | 9 | -0.120266 | -12.806 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | 0.106222 | -0.47 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 64 | 0.000588 | -3.685 |
| w30 | 46 | 0.032822 | 7.505 |
| w31 | 15 | -0.084416 | -7.011 |
| w32 | 40 | -0.066326 | -6.107 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 28 | 0.001843 | 31.981 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.098998 | 13.226 |
| w18 | 28 | -0.005349 | -0.944 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | 0.070942 | 12.174 |
| w22 | 37 | 0.070594 | 10.546 |
| w23 | 23 | -0.038639 | -10.271 |
| w24 | 12 | 0.056879 | 8.175 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | -0.041997 | -12.672 |
| w27 | 9 | -0.01212 | 9.13 |
| w28 | 15 | 0.035351 | 13.116 |
| w29 | 16 | -0.088099 | -10.724 |
| w30 | 7 | 0.061159 | 0.591 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.004235 | -3.047 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 32 | 0.066595 | 25.316 |
| w26 | 21 | 0.132841 | 3.484 |
| w27 | 42 | -0.095995 | -8.962 |
| w28 | 13 | -0.094291 | -7.979 |
| w29 | 47 | -0.076325 | -5.965 |
| w30 | 24 | -0.043452 | -9.919 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.009856 | -3.797 |

