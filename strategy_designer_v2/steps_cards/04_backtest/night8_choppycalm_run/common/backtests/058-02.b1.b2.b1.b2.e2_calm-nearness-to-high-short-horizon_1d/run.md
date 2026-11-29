# Backtest of 058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon_1d

- Plan: `../../../../../03_test_plan/night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 41 | -0.05876 | -0.664 |
| w2 | 17 | 0.008406 | 17.736 |
| w3 | 61 | -0.068922 | 80.059 |
| w4 | 17 | 0.168089 | 15.67 |
| w5 | 3 | 0.060191 | 11.588 |
| w6 | 21 | 0.003013 | 12.017 |
| w7 | 9 | 0.046907 | 6.25 |
| w8 | 25 | 0.124446 | 11.287 |
| w9 | 17 | -0.025247 | -35.838 |
| w10 | 17 | 0.085877 | 46.583 |
| w11 | 11 | 0.170741 | 32.934 |
| w12 | 30 | -0.036784 | -12.373 |
| w13 | 30 | 0.071315 | 32.762 |
| w14 | 34 | 0.031407 | 20.624 |
| w15 | 36 | 0.023934 | 76.69 |
| w16 | 12 | -0.079512 | -1.762 |
| w17 | 25 | 0.092576 | 16.519 |
| w18 | 21 | -0.23428 | -27.862 |
| w19 | 22 | -0.091 | -18.078 |
| w20 | 25 | 0.013709 | -24.867 |
| w21 | 32 | 0.012953 | -17.555 |
| w22 | 40 | -0.052519 | 41.262 |
| w23 | 45 | -0.025852 | -13.357 |
| w24 | 21 | 0.029056 | 38.98 |
| w25 | 12 | 0.187862 | 42.067 |
| w26 | 7 | -0.029515 | -0.787 |
| w27 | 25 | 0.020713 | 35.836 |
| w28 | 21 | -0.108118 | -14.713 |
| w29 | 48 | 0.078552 | 13.923 |
| w30 | 23 | 0.048955 | -4.631 |
| w31 | 13 | -0.001896 | -8.016 |
| w32 | 29 | 0.172943 | 30.65 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.079713 | 0.0 |
| w2 | 0 | 0.007923 | 0.0 |
| w3 | 23 | -0.060736 | -0.996 |
| w4 | 16 | -0.059864 | 12.234 |
| w5 | 5 | 0.011525 | 6.706 |
| w6 | 25 | -0.017333 | 30.967 |
| w7 | 16 | -0.014326 | -5.44 |
| w8 | 26 | 0.078894 | -20.112 |
| w9 | 16 | -0.079323 | -29.785 |
| w10 | 14 | 0.145586 | 36.028 |
| w11 | 19 | -0.06801 | -9.367 |
| w12 | 39 | -0.026194 | -24.487 |
| w13 | 34 | 0.07449 | 34.265 |
| w14 | 34 | -0.113579 | 5.742 |
| w15 | 15 | -0.015891 | 18.138 |
| w16 | 7 | 0.114622 | 7.572 |
| w17 | 24 | 0.051304 | 11.035 |
| w18 | 38 | 0.082744 | 6.32 |
| w19 | 30 | -0.028661 | -21.379 |
| w20 | 23 | 0.007882 | -12.459 |
| w21 | 37 | -0.040219 | 3.014 |
| w22 | 40 | -0.054073 | -2.8 |
| w23 | 21 | -0.084817 | -20.133 |
| w24 | 44 | -0.191965 | -9.306 |
| w25 | 25 | 0.048566 | 15.122 |
| w26 | 20 | -0.052523 | -16.588 |
| w27 | 21 | -0.026225 | 2.559 |
| w28 | 1 | -0.125864 | -4.862 |
| w29 | 37 | 0.021024 | 22.241 |
| w30 | 29 | -0.144837 | -32.911 |
| w31 | 36 | 0.00674 | -22.253 |
| w32 | 35 | 0.163137 | 13.111 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 29 | -0.020037 | -13.895 |
| w13 | 16 | 0.129742 | 28.849 |
| w14 | 40 | 0.136481 | 50.746 |
| w15 | 25 | 0.136367 | 108.408 |
| w16 | 0 | None | 0.0 |
| w17 | 20 | 0.146406 | 45.905 |
| w18 | 30 | -0.031732 | -16.408 |
| w19 | 32 | 0.031704 | -8.836 |
| w21 | 0 | -0.082987 | 0.0 |
| w22 | 0 | 0.012715 | 0.0 |
| w23 | 12 | 0.042029 | 25.54 |
| w24 | 31 | 0.118925 | 53.756 |
| w25 | 22 | 0.032352 | 4.48 |
| w26 | 21 | -0.120767 | -19.795 |
| w27 | 20 | -0.021754 | 51.46 |
| w28 | 8 | -0.02266 | -3.184 |
| w29 | 37 | 0.09197 | 38.498 |
| w30 | 31 | -0.140095 | -29.617 |
| w31 | 22 | 0.093878 | -2.233 |
| w32 | 26 | 0.021953 | 19.414 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 14 | 0.007463 | 12.802 |
| w14 | 42 | -0.135103 | -4.626 |
| w15 | 24 | 0.007199 | 20.423 |
| w16 | 8 | 0.049712 | 7.601 |
| w17 | 20 | 0.030741 | 17.658 |
| w18 | 34 | -0.025978 | -18.979 |
| w19 | 35 | -0.055153 | -27.967 |
| w20 | 7 | 0.071617 | 2.523 |
| w21 | 22 | -0.137524 | -24.648 |
| w22 | 43 | -0.000779 | 15.141 |
| w23 | 19 | -0.133611 | 4.733 |
| w24 | 18 | -0.06786 | -4.78 |
| w25 | 10 | 0.044393 | 77.97 |
| w26 | 10 | -0.024419 | -8.609 |
| w27 | 21 | -0.054186 | 2.088 |
| w28 | 26 | 0.000958 | -3.591 |
| w29 | 59 | -0.104418 | 1.796 |
| w30 | 30 | -0.106824 | -12.374 |
| w31 | 36 | -0.04217 | -15.27 |
| w32 | 25 | 0.193956 | 17.59 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 15 | 0.050517 | 13.364 |
| w8 | 27 | 0.079785 | -17.155 |
| w9 | 12 | -0.115014 | -33.902 |
| w10 | 25 | 0.07554 | 17.839 |
| w11 | 28 | 0.167655 | 40.366 |
| w12 | 31 | 0.003423 | -10.891 |
| w13 | 29 | 0.106265 | 81.171 |
| w14 | 46 | 0.06334 | 57.42 |
| w15 | 31 | 0.062184 | 30.453 |
| w16 | 16 | -0.030779 | 11.129 |
| w17 | 22 | 0.071479 | 26.908 |
| w18 | 43 | -0.024969 | -7.115 |
| w19 | 19 | 0.112407 | 0.553 |
| w20 | 5 | -0.17887 | -10.857 |
| w21 | 27 | 0.001263 | -6.898 |
| w22 | 63 | -0.04946 | 24.825 |
| w23 | 40 | -0.158066 | -26.108 |
| w24 | 25 | 0.11205 | 54.745 |
| w25 | 15 | 0.196875 | 51.057 |
| w26 | 8 | -0.028041 | -3.257 |
| w27 | 11 | -0.093262 | -3.815 |
| w28 | 9 | -0.098395 | -16.037 |
| w29 | 34 | 0.071917 | 61.441 |
| w30 | 21 | -0.075644 | -17.244 |
| w31 | 31 | 0.07109 | -4.265 |
| w32 | 27 | 0.141091 | 27.822 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.090371 | -0.607 |
| w17 | 31 | 0.067522 | 64.589 |
| w18 | 23 | -0.022552 | -22.602 |
| w19 | 26 | 0.141116 | 0.347 |
| w20 | 23 | 0.044515 | -0.968 |
| w21 | 27 | -0.125184 | -33.252 |
| w22 | 55 | 0.029715 | 28.882 |
| w23 | 25 | 0.046321 | -12.504 |
| w24 | 37 | -0.088318 | 62.584 |
| w25 | 13 | 0.126269 | 18.041 |
| w26 | 13 | -0.046339 | -19.181 |
| w27 | 22 | -0.013021 | 42.543 |
| w28 | 2 | 0.051643 | 0.313 |
| w29 | 34 | 0.191193 | 47.172 |
| w30 | 26 | 0.000135 | -24.321 |
| w31 | 31 | -0.018609 | -17.142 |
| w32 | 27 | 0.089389 | -2.951 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 23 | -0.169831 | -20.109 |
| w19 | 36 | -0.093224 | -20.477 |
| w20 | 41 | 0.100481 | 2.24 |
| w21 | 29 | 0.084506 | 4.435 |
| w22 | 44 | -0.022685 | 6.61 |
| w23 | 37 | -0.123019 | -36.815 |
| w24 | 30 | 0.028679 | 45.713 |
| w25 | 14 | 0.128376 | 22.922 |
| w26 | 12 | -0.055066 | -16.525 |
| w27 | 13 | -0.067372 | -5.231 |
| w28 | 3 | -0.011246 | -0.208 |
| w29 | 41 | -0.029008 | -10.461 |
| w30 | 24 | -0.093564 | -26.782 |
| w31 | 31 | 0.077633 | 3.826 |
| w32 | 32 | 0.043506 | -3.412 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 39 | 0.09049 | 0.799 |
| w21 | 30 | 0.109777 | 7.897 |
| w22 | 25 | 0.050303 | 4.27 |
| w23 | 21 | -0.007739 | -27.704 |
| w24 | 37 | -0.087504 | 33.899 |
| w25 | 17 | 0.173269 | 35.235 |
| w26 | 27 | -0.014471 | -18.577 |
| w27 | 20 | -0.055291 | 17.125 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | 0.020352 | 16.781 |
| w30 | 33 | -0.268706 | -40.118 |
| w31 | 21 | 0.16977 | 24.269 |
| w32 | 39 | 0.021812 | -11.479 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 43 | -0.080848 | -21.597 |
| w22 | 29 | 0.060771 | 20.415 |
| w23 | 42 | 0.074473 | 21.74 |
| w24 | 38 | 0.039514 | 46.325 |
| w25 | 29 | 0.084422 | 14.523 |
| w26 | 40 | -0.100999 | -1.955 |
| w27 | 34 | -0.031724 | 25.286 |
| w28 | 9 | -0.030774 | -2.979 |
| w29 | 48 | 0.03483 | 40.278 |
| w30 | 29 | -0.114715 | -24.301 |
| w31 | 39 | 0.094618 | 23.986 |
| w32 | 44 | 0.100293 | 12.658 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 44 | 0.005845 | 27.463 |
| w23 | 40 | -0.097974 | -27.728 |
| w24 | 28 | -0.048513 | 21.547 |
| w25 | 13 | 0.168529 | 29.749 |
| w26 | 6 | -0.032257 | -4.477 |
| w27 | 22 | -0.014914 | 18.843 |
| w28 | 10 | 0.075457 | 2.589 |
| w29 | 17 | 0.152139 | 25.765 |
| w30 | 16 | -0.067277 | -16.438 |
| w31 | 21 | -0.037436 | -21.179 |
| w32 | 33 | 0.080823 | -15.986 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 9 | -0.0872 | 2.341 |
| w27 | 29 | 0.035462 | 22.321 |
| w28 | 5 | -0.031161 | -5.974 |
| w29 | 38 | 0.070586 | 8.89 |
| w30 | 28 | 0.025 | -11.659 |
| w31 | 28 | -0.004721 | -16.453 |
| w32 | 30 | -0.001946 | -11.956 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 26 | 0.088898 | 35.031 |
| w28 | 10 | -0.148421 | -20.876 |
| w29 | 27 | 0.059175 | 2.307 |
| w30 | 20 | 0.007866 | -2.122 |
| w31 | 25 | 0.002808 | -8.721 |
| w32 | 38 | 0.044833 | 53.099 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 19 | -0.044664 | -21.624 |
| w31 | 27 | 0.103436 | -1.702 |
| w32 | 25 | 0.231153 | 54.701 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 28 | 0.05665 | 19.007 |
| w11 | 28 | 0.084383 | 14.904 |
| w12 | 23 | -0.010567 | -14.887 |
| w13 | 0 | None | 0.0 |
| w14 | 42 | 0.080581 | 40.758 |
| w15 | 22 | 0.051228 | 13.889 |
| w16 | 14 | 0.087922 | 35.646 |
| w17 | 15 | 0.097391 | 23.04 |
| w18 | 29 | -0.015846 | 2.053 |
| w19 | 24 | -0.105693 | -11.383 |
| w20 | 16 | 0.112937 | 7.716 |
| w21 | 30 | -0.175021 | -33.749 |
| w22 | 40 | -0.015812 | -6.026 |
| w23 | 14 | -0.186753 | -29.328 |
| w24 | 50 | 0.005822 | 11.822 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.003599 | 10.335 |
| w27 | 14 | 0.028982 | 9.277 |
| w28 | 4 | -0.072071 | -1.699 |
| w29 | 37 | 0.019735 | 6.419 |
| w30 | 8 | -0.046299 | 8.88 |
| w31 | 8 | 0.184023 | 24.314 |
| w32 | 35 | 0.143286 | 82.794 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 28 | 0.175104 | 25.208 |
| w12 | 37 | -0.046817 | -25.197 |
| w13 | 24 | 0.076125 | 45.369 |
| w14 | 65 | -0.178304 | 7.291 |
| w15 | 37 | -0.013769 | 7.799 |
| w16 | 19 | 0.03742 | 20.487 |
| w17 | 20 | 0.087796 | 25.481 |
| w18 | 31 | -0.097837 | -18.952 |
| w19 | 25 | -0.029799 | -8.977 |
| w20 | 24 | 0.016914 | -1.759 |
| w21 | 40 | -0.086287 | -11.058 |
| w22 | 45 | -0.03841 | -3.659 |
| w23 | 38 | 0.038503 | -10.262 |
| w24 | 50 | -0.033155 | 12.454 |
| w25 | 1 | -0.108709 | -1.777 |
| w26 | 11 | -0.086759 | -4.418 |
| w27 | 33 | 0.064335 | 14.93 |
| w28 | 21 | -0.004803 | 14.358 |
| w29 | 23 | 0.140404 | 17.924 |
| w30 | 10 | -0.132752 | -10.047 |
| w31 | 29 | 0.102662 | 39.843 |
| w32 | 34 | 0.058749 | 36.107 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 38 | 0.085221 | 20.696 |
| w23 | 25 | -0.001324 | -18.363 |
| w24 | 27 | 0.019551 | 22.665 |
| w25 | 11 | 0.142508 | 30.114 |
| w26 | 14 | 0.02377 | 0.674 |
| w27 | 24 | -0.121867 | 3.111 |
| w28 | 5 | 0.030607 | 1.77 |
| w29 | 32 | 0.156638 | 37.804 |
| w30 | 31 | -0.13755 | -35.67 |
| w31 | 37 | 0.037051 | -15.879 |
| w32 | 38 | 0.147543 | 60.267 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | -0.017376 | -7.019 |
| w24 | 22 | 0.078993 | 52.806 |
| w25 | 14 | 0.110376 | 23.932 |
| w26 | 15 | 0.017401 | 10.578 |
| w27 | 11 | -0.093665 | -1.927 |
| w28 | 2 | -0.036235 | -2.551 |
| w29 | 51 | 0.050124 | 26.237 |
| w30 | 24 | -0.090261 | -26.198 |
| w31 | 26 | -0.058433 | -20.185 |
| w32 | 28 | 0.011243 | 15.533 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 24 | 0.101517 | 8.301 |
| w26 | 20 | 0.053405 | 0.985 |
| w27 | 20 | -0.002753 | 10.204 |
| w28 | 12 | 0.08313 | 6.547 |
| w29 | 36 | 0.001848 | -1.859 |
| w30 | 22 | -0.097466 | -27.63 |
| w31 | 35 | 0.116776 | 8.967 |
| w32 | 34 | 0.09283 | 43.637 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 18 | -0.040907 | 5.026 |
| w28 | 10 | -0.060197 | -17.403 |
| w29 | 38 | 0.121814 | 30.206 |
| w30 | 31 | -0.151047 | -29.18 |
| w31 | 33 | 0.10493 | -2.392 |
| w32 | 24 | 0.197409 | 39.102 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 19 | -0.046322 | -1.368 |
| w23 | 28 | -0.00729 | -21.437 |
| w24 | 35 | -0.062074 | 42.385 |
| w25 | 6 | 0.17398 | 34.719 |
| w26 | 14 | -0.015024 | -10.487 |
| w27 | 25 | 0.008143 | 10.927 |
| w28 | 12 | -0.064516 | -14.762 |
| w29 | 33 | -0.038997 | -12.874 |
| w30 | 24 | -0.076043 | -22.914 |
| w31 | 17 | -0.037247 | -17.177 |
| w32 | 27 | 0.104442 | 10.109 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 25 | 0.016092 | -15.441 |
| w24 | 41 | 0.022763 | 41.631 |
| w25 | 11 | 0.174832 | 38.23 |
| w26 | 12 | -0.064306 | -9.13 |
| w27 | 21 | 0.004769 | 9.967 |
| w28 | 15 | 0.060147 | -2.564 |
| w29 | 29 | 0.105817 | 10.938 |
| w30 | 18 | -0.078527 | -25.298 |
| w31 | 37 | 0.002897 | -21.894 |
| w32 | 24 | 0.20103 | 7.6 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 22 | -0.004661 | -15.135 |
| w21 | 24 | 0.174295 | 77.061 |
| w22 | 40 | 0.100609 | 16.943 |
| w23 | 36 | -0.157293 | -30.948 |
| w24 | 36 | -0.049165 | 19.702 |
| w25 | 12 | 0.130014 | 59.819 |
| w26 | 2 | -0.107423 | -4.576 |
| w27 | 23 | -0.018077 | 40.638 |
| w28 | 4 | -0.136311 | -10.012 |
| w29 | 25 | 0.216151 | 45.645 |
| w30 | 34 | -0.133604 | -30.762 |
| w31 | 33 | 0.063625 | 6.377 |
| w32 | 34 | 0.171004 | 10.404 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 22 | -0.09722 | -27.86 |
| w31 | 24 | 0.094034 | 28.679 |
| w32 | 27 | 0.209766 | 26.409 |

