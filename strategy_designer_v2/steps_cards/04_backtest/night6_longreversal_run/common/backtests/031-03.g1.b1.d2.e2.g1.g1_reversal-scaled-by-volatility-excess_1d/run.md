# Backtest of 031-03.g1.b1.d2.e2.g1.g1_reversal-scaled-by-volatility-excess_1d

- Plan: `../../../../../03_test_plan/night6_longreversal_run/plans/031-03.g1.b1.d2.e2.g1.g1_reversal-scaled-by-volatility-excess_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 93 | 0.165176 | 19.22 |
| w2 | 112 | -0.0934 | -46.923 |
| w3 | 109 | -0.05045 | -26.676 |
| w4 | 104 | -0.054257 | -37.517 |
| w5 | 108 | 0.069792 | -8.109 |
| w6 | 106 | -0.114714 | -41.509 |
| w7 | 112 | 0.060673 | 12.714 |
| w8 | 107 | 0.012105 | -2.886 |
| w9 | 108 | 0.158313 | 25.879 |
| w10 | 102 | 0.165958 | 17.587 |
| w11 | 115 | -0.032087 | -25.66 |
| w12 | 105 | -0.001681 | -8.403 |
| w13 | 113 | 0.172371 | 54.762 |
| w14 | 101 | 0.136488 | 24.319 |
| w15 | 111 | -0.066753 | -46.97 |
| w16 | 107 | 0.019545 | -11.688 |
| w17 | 110 | 0.1642 | 44.378 |
| w18 | 115 | -0.050945 | -18.484 |
| w19 | 110 | -0.013391 | -12.868 |
| w20 | 106 | 0.064106 | 6.199 |
| w21 | 100 | 0.009749 | -13.385 |
| w22 | 115 | -0.088423 | -44.7 |
| w23 | 103 | 0.073819 | 0.083 |
| w24 | 113 | 0.096448 | 0.693 |
| w25 | 111 | 0.064528 | -3.741 |
| w26 | 110 | 0.052099 | -2.135 |
| w27 | 116 | -0.088371 | -36.313 |
| w28 | 108 | 0.138761 | 23.829 |
| w29 | 115 | 0.056283 | 1.168 |
| w30 | 113 | -0.07527 | -31.772 |
| w31 | 109 | -0.017787 | -25.995 |
| w32 | 106 | -0.183179 | -40.65 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.258312 | 0.0 |
| w2 | 88 | -0.057304 | -37.144 |
| w3 | 109 | 0.05443 | 4.803 |
| w4 | 103 | -0.035578 | -58.189 |
| w5 | 101 | 0.000159 | -5.691 |
| w6 | 100 | 0.036493 | -2.848 |
| w7 | 112 | 0.130591 | 30.88 |
| w8 | 100 | 0.130319 | 19.076 |
| w9 | 102 | 0.134373 | 26.84 |
| w10 | 103 | 0.068549 | 4.813 |
| w11 | 110 | -0.037892 | -16.558 |
| w12 | 105 | 0.024054 | -8.77 |
| w13 | 100 | 0.144684 | 31.398 |
| w14 | 114 | 0.212718 | 43.772 |
| w15 | 104 | -0.007274 | -20.078 |
| w16 | 111 | -0.078322 | -26.56 |
| w17 | 105 | 0.209919 | 58.244 |
| w18 | 111 | -0.085035 | -30.658 |
| w19 | 113 | 0.069231 | 4.679 |
| w20 | 113 | 0.188141 | 62.446 |
| w21 | 111 | -0.042982 | -18.293 |
| w22 | 110 | 0.001978 | -16.526 |
| w23 | 108 | -0.053406 | -24.625 |
| w24 | 109 | 0.071248 | -0.393 |
| w25 | 109 | 0.106119 | 4.585 |
| w26 | 108 | 0.099335 | 2.402 |
| w27 | 111 | 0.046725 | -11.818 |
| w28 | 107 | -0.093396 | -20.851 |
| w29 | 106 | 0.079151 | 4.545 |
| w30 | 108 | 0.058691 | 8.379 |
| w31 | 109 | 0.033262 | -4.235 |
| w32 | 112 | -0.120773 | -50.458 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 510 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 100 | 0.255891 | 40.213 |
| w11 | 109 | -0.046657 | -30.585 |
| w12 | 111 | 0.062171 | -1.832 |
| w13 | 108 | 0.100298 | 3.338 |
| w14 | 108 | 0.077237 | 5.23 |
| w15 | 103 | -0.057959 | -64.168 |
| w16 | 104 | -0.062958 | -23.564 |
| w17 | 103 | 0.10804 | 9.597 |
| w18 | 105 | 0.06004 | 3.741 |
| w19 | 104 | 0.037271 | -8.431 |
| w21 | 0 | 0.135897 | 0.0 |
| w22 | 90 | 0.2925 | 100.347 |
| w23 | 101 | 0.068688 | 53.613 |
| w24 | 101 | 0.107137 | 4.421 |
| w25 | 110 | 0.096019 | 27.035 |
| w26 | 112 | -0.06489 | -28.539 |
| w27 | 111 | -0.27173 | -73.593 |
| w28 | 107 | 0.048946 | 3.455 |
| w29 | 106 | -0.003444 | -19.147 |
| w30 | 110 | -0.068294 | -29.884 |
| w31 | 107 | -0.06008 | -30.564 |
| w32 | 114 | -0.209246 | -59.858 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 99 | 0.030251 | -2.036 |
| w11 | 109 | 0.110332 | 7.937 |
| w12 | 114 | -0.055371 | -37.121 |
| w13 | 105 | 0.181139 | 58.629 |
| w14 | 105 | 0.233218 | 27.778 |
| w15 | 110 | 0.020048 | -31.474 |
| w16 | 107 | -0.015586 | -23.387 |
| w17 | 109 | 0.284602 | 54.599 |
| w18 | 110 | -0.020838 | -23.277 |
| w19 | 112 | -0.041469 | -34.953 |
| w20 | 110 | 0.108759 | 11.719 |
| w21 | 105 | 0.105089 | 0.912 |
| w22 | 110 | 0.053531 | -19.2 |
| w23 | 108 | 0.063691 | 3.08 |
| w24 | 97 | 0.150206 | 14.585 |
| w25 | 106 | -0.027621 | -64.949 |
| w26 | 111 | 0.0022 | -14.535 |
| w27 | 103 | 0.039253 | -9.697 |
| w28 | 108 | 0.052823 | -2.532 |
| w29 | 110 | 0.199061 | 27.782 |
| w30 | 113 | 0.098302 | 0.188 |
| w31 | 99 | 0.17372 | 16.733 |
| w32 | 106 | -0.169306 | -74.7 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 104 | -0.16663 | -72.809 |
| w5 | 109 | -0.075042 | -32.224 |
| w6 | 100 | -0.018829 | -23.418 |
| w7 | 109 | -0.025757 | -13.174 |
| w8 | 106 | 0.094526 | 11.348 |
| w9 | 103 | 0.069916 | 8.76 |
| w10 | 102 | 0.176517 | 28.317 |
| w11 | 112 | -0.006604 | -11.077 |
| w12 | 105 | 0.047518 | -2.269 |
| w13 | 115 | 0.120779 | 16.676 |
| w14 | 108 | 0.101495 | 2.521 |
| w15 | 111 | 0.013651 | -18.788 |
| w16 | 104 | -0.023242 | -33.355 |
| w17 | 111 | 0.187228 | 61.789 |
| w18 | 112 | 0.072737 | 13.606 |
| w19 | 110 | -0.062254 | -21.593 |
| w20 | 108 | 0.048405 | 5.777 |
| w21 | 103 | 0.070857 | 4.618 |
| w22 | 112 | 0.061109 | -1.065 |
| w23 | 106 | 0.154846 | 21.749 |
| w24 | 116 | 0.123395 | 14.668 |
| w25 | 110 | 0.017865 | -11.064 |
| w26 | 107 | 0.063232 | 1.561 |
| w27 | 114 | -0.0316 | -17.821 |
| w28 | 112 | 0.207598 | 59.999 |
| w29 | 106 | -0.054622 | -27.794 |
| w30 | 113 | -0.064515 | -20.204 |
| w31 | 112 | -0.052371 | -25.025 |
| w32 | 111 | -0.105497 | -32.553 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 107 | 0.178879 | 26.634 |
| w15 | 113 | 0.032602 | -10.913 |
| w16 | 99 | -0.016016 | -29.096 |
| w17 | 107 | 0.129385 | 16.332 |
| w18 | 107 | 0.104249 | 10.782 |
| w19 | 113 | -0.050748 | -25.42 |
| w20 | 113 | 0.16575 | 36.751 |
| w21 | 104 | 0.024151 | -10.497 |
| w22 | 109 | 0.099486 | 3.856 |
| w23 | 108 | 0.092075 | 5.352 |
| w24 | 105 | -0.097741 | -61.591 |
| w25 | 107 | 0.115331 | 15.952 |
| w26 | 104 | 0.017795 | -8.387 |
| w27 | 111 | -0.192559 | -65.264 |
| w28 | 102 | -0.053944 | -33.24 |
| w29 | 108 | -0.046339 | -21.24 |
| w30 | 113 | -0.032486 | -27.329 |
| w31 | 101 | 0.045999 | -2.581 |
| w32 | 103 | -0.320891 | -71.594 |

- ATOMUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 113 | 0.08218 | 2.193 |
| w17 | 102 | 0.167111 | 38.35 |
| w18 | 103 | 0.092707 | 7.128 |
| w19 | 109 | 0.164212 | 18.763 |
| w20 | 115 | 0.033108 | -8.277 |
| w21 | 105 | -0.039457 | -20.822 |
| w22 | 114 | 0.176075 | 20.931 |
| w23 | 112 | 0.036981 | -24.224 |
| w24 | 111 | 0.066218 | -26.659 |
| w25 | 114 | 0.050317 | -5.346 |
| w26 | 103 | 0.0214 | -22.229 |
| w27 | 112 | -0.092773 | -48.93 |
| w28 | 105 | -0.003557 | -11.901 |
| w29 | 112 | -0.108807 | -38.274 |
| w30 | 109 | 0.016137 | -22.378 |
| w31 | 112 | -0.007979 | -19.992 |
| w32 | 112 | 0.023587 | -18.722 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 110 | 0.152645 | 51.774 |
| w19 | 107 | 0.05964 | -8.629 |
| w20 | 109 | 0.098386 | 10.822 |
| w21 | 105 | 0.023683 | -11.304 |
| w22 | 106 | 0.014537 | -15.57 |
| w23 | 108 | 0.026241 | -18.245 |
| w24 | 109 | -0.007828 | -40.726 |
| w25 | 110 | 0.00429 | -20.721 |
| w26 | 110 | -0.041888 | -26.051 |
| w27 | 112 | -0.088554 | -51.093 |
| w28 | 106 | -0.007493 | -7.993 |
| w29 | 109 | 0.01073 | -17.146 |
| w30 | 108 | -0.001858 | -20.366 |
| w31 | 102 | -0.119078 | -41.433 |
| w32 | 106 | -0.187246 | -48.844 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 107 | 0.089432 | 14.45 |
| w19 | 110 | 0.03477 | -4.606 |
| w20 | 108 | 0.295794 | 74.064 |
| w21 | 107 | 0.126325 | 8.32 |
| w22 | 108 | 0.111032 | 3.67 |
| w23 | 109 | 0.022915 | -5.679 |
| w24 | 108 | 0.053058 | -17.437 |
| w25 | 107 | -0.054626 | -35.67 |
| w26 | 114 | -0.127089 | -48.842 |
| w27 | 109 | -0.171809 | -87.294 |
| w28 | 98 | 0.086411 | 5.848 |
| w29 | 108 | 0.02159 | -17.926 |
| w30 | 110 | 0.054494 | -9.553 |
| w31 | 107 | 0.105845 | -3.289 |
| w32 | 110 | -0.186406 | -43.164 |

- DOTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 114 | 0.159934 | 32.331 |
| w21 | 106 | 0.142038 | 6.114 |
| w22 | 111 | 0.162063 | 14.584 |
| w23 | 110 | 0.055281 | -18.477 |
| w24 | 110 | -0.046497 | -53.919 |
| w25 | 107 | 0.074238 | -2.697 |
| w26 | 110 | -0.120481 | -36.058 |
| w27 | 113 | -0.185187 | -68.714 |
| w28 | 107 | -0.01346 | -11.477 |
| w29 | 110 | -0.049948 | -30.512 |
| w30 | 106 | -0.067674 | -33.006 |
| w31 | 101 | 0.008485 | -9.438 |
| w32 | 109 | -0.126774 | -46.863 |

- AVAXUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 108 | -0.107951 | -55.205 |
| w25 | 108 | 0.107809 | 15.239 |
| w26 | 101 | -0.094728 | -30.473 |
| w27 | 112 | -0.119249 | -45.315 |
| w28 | 107 | 0.028226 | -0.258 |
| w29 | 106 | -0.054949 | -21.39 |
| w30 | 105 | -0.10172 | -29.679 |
| w31 | 102 | 0.041854 | -1.299 |
| w32 | 113 | -0.017276 | -26.243 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 106 | 0.16197 | 39.662 |
| w26 | 97 | -0.036579 | -17.187 |
| w27 | 110 | -0.018407 | -16.015 |
| w28 | 109 | 0.01415 | -7.736 |
| w29 | 102 | -0.048757 | -18.49 |
| w30 | 106 | -0.200115 | -52.467 |
| w31 | 100 | -0.006592 | -9.654 |
| w32 | 108 | -0.002372 | -18.4 |

- SUIUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 111 | 0.019716 | 0.945 |
| w29 | 105 | 0.01406 | -2.938 |
| w30 | 112 | -0.005498 | -13.798 |
| w31 | 100 | -0.042206 | -14.316 |
| w32 | 106 | -0.104021 | -38.589 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 103 | 0.082715 | 8.143 |
| w9 | 108 | 0.095885 | 3.081 |
| w10 | 108 | 0.182909 | 18.794 |
| w11 | 110 | 0.058725 | 1.843 |
| w12 | 99 | 0.035065 | -8.21 |
| w13 | 108 | -0.019918 | -32.076 |
| w14 | 104 | 0.060208 | -1.295 |
| w15 | 110 | 0.051129 | 2.364 |
| w16 | 108 | -0.034007 | -28.653 |
| w17 | 100 | 0.305113 | 95.319 |
| w18 | 107 | -0.070527 | -29.742 |
| w19 | 111 | -0.046492 | -21.426 |
| w20 | 115 | 0.09705 | 10.819 |
| w21 | 103 | 0.039671 | -2.918 |
| w22 | 110 | 0.132412 | 24.79 |
| w23 | 107 | -0.014567 | -13.655 |
| w24 | 113 | 0.127075 | 19.51 |
| w25 | 109 | -0.022319 | -24.428 |
| w26 | 101 | -0.082152 | -25.309 |
| w27 | 110 | -0.066844 | -34.132 |
| w28 | 110 | -0.02685 | -11.48 |
| w29 | 107 | -0.071686 | -23.545 |
| w30 | 110 | -0.073739 | -41.654 |
| w31 | 96 | -0.095669 | -19.21 |
| w32 | 107 | 0.012302 | -10.165 |

- XMRUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 110 | 0.146907 | 30.083 |
| w10 | 109 | 0.180966 | 14.47 |
| w11 | 109 | -0.026811 | -22.921 |
| w12 | 107 | 0.055681 | -3.668 |
| w13 | 111 | 0.149171 | 18.879 |
| w14 | 104 | 0.34106 | 63.336 |
| w15 | 115 | 0.204049 | 46.384 |
| w16 | 108 | 0.076258 | 0.651 |
| w17 | 104 | 0.21395 | 53.824 |
| w18 | 105 | 0.004575 | -8.97 |
| w19 | 104 | 0.037199 | -7.519 |
| w20 | 113 | 0.107526 | 17.086 |
| w21 | 112 | 0.140317 | 5.797 |
| w22 | 112 | 0.116582 | 6.449 |
| w23 | 114 | -0.017917 | -30.074 |
| w24 | 117 | 0.09321 | -12.392 |
| w25 | 112 | 0.139621 | 33.247 |
| w26 | 102 | 0.179274 | 14.789 |
| w27 | 106 | 0.062554 | -15.812 |
| w28 | 106 | 0.072476 | -3.279 |
| w29 | 109 | -0.109505 | -44.874 |
| w30 | 103 | -0.009086 | -18.912 |
| w31 | 102 | 0.031976 | -5.332 |
| w32 | 111 | 0.110648 | 18.759 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 105 | -0.021398 | -16.114 |
| w21 | 106 | 0.140549 | 13.024 |
| w22 | 109 | 0.157782 | 24.852 |
| w23 | 103 | 0.155506 | 20.722 |
| w24 | 111 | 0.171386 | 26.391 |
| w25 | 110 | 0.134262 | 22.717 |
| w26 | 112 | 0.130349 | 21.147 |
| w27 | 107 | -0.035713 | -27.592 |
| w28 | 103 | 0.057377 | 6.705 |
| w29 | 105 | -0.092434 | -37.834 |
| w30 | 112 | -0.013238 | -19.234 |
| w31 | 106 | 0.03446 | -9.606 |
| w32 | 108 | -0.103318 | -54.02 |

- AAVEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 101 | 0.082201 | 1.908 |
| w22 | 110 | 0.112641 | 10.747 |
| w23 | 109 | 0.000833 | -11.662 |
| w24 | 110 | -0.014742 | -29.14 |
| w25 | 108 | 0.071303 | 10.372 |
| w26 | 116 | -0.074561 | -30.926 |
| w27 | 107 | -0.017423 | -25.185 |
| w28 | 101 | 0.140908 | 27.718 |
| w29 | 111 | 0.005041 | -11.104 |
| w30 | 101 | 0.037454 | -1.897 |
| w31 | 106 | 0.013416 | -8.595 |
| w32 | 111 | -0.083785 | -31.225 |

- INJUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 103 | 0.053174 | -6.772 |
| w24 | 111 | 0.034569 | -49.054 |
| w25 | 105 | 0.121213 | 6.831 |
| w26 | 102 | -0.006473 | -15.951 |
| w27 | 111 | -0.070289 | -34.929 |
| w28 | 110 | 0.010444 | -11.583 |
| w29 | 111 | -0.093266 | -34.028 |
| w30 | 108 | 0.011817 | -16.134 |
| w31 | 103 | -0.007729 | -13.528 |
| w32 | 112 | 0.034513 | -12.71 |

- LDOUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 104 | -0.086117 | -35.521 |
| w26 | 109 | 0.044746 | -3.225 |
| w27 | 109 | -0.054722 | -30.688 |
| w28 | 103 | 0.030817 | -2.374 |
| w29 | 112 | -0.155974 | -46.362 |
| w30 | 106 | 0.058673 | 0.883 |
| w31 | 111 | -0.005447 | -19.192 |
| w32 | 104 | -0.070724 | -32.337 |

- ONDOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 105 | -0.010462 | -12.484 |
| w32 | 110 | -0.022951 | -34.458 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 114 | 0.060348 | -5.619 |
| w21 | 103 | 0.056902 | -8.432 |
| w22 | 108 | 0.112977 | 5.239 |
| w23 | 109 | 0.068886 | -6.729 |
| w24 | 106 | 0.000987 | -46.522 |
| w25 | 104 | 0.000839 | -15.088 |
| w26 | 108 | 0.10534 | 4.933 |
| w27 | 105 | -0.103945 | -49.858 |
| w28 | 106 | 0.004256 | -8.877 |
| w29 | 109 | -0.010427 | -21.129 |
| w30 | 108 | -0.220701 | -65.688 |
| w31 | 97 | 0.055251 | -3.07 |
| w32 | 111 | 0.046078 | -12.849 |

- GRTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 101 | 0.013249 | -16.848 |
| w22 | 106 | 0.037392 | -18.541 |
| w23 | 104 | -0.067589 | -25.556 |
| w24 | 111 | 0.03969 | -33.415 |
| w25 | 113 | 0.069178 | 1.443 |
| w26 | 110 | 0.025741 | -11.671 |
| w27 | 109 | -0.112507 | -45.573 |
| w28 | 103 | 0.010699 | -9.744 |
| w29 | 111 | -0.024782 | -19.892 |
| w30 | 110 | -0.002786 | -24.594 |
| w31 | 97 | 0.056904 | -1.352 |
| w32 | 109 | -0.055255 | -44.878 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 107 | -0.113977 | -34.103 |
| w32 | 111 | 0.021386 | -1.842 |

- DOGEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 111 | 0.108938 | 23.394 |
| w19 | 109 | 0.057393 | 9.728 |
| w20 | 114 | 0.196851 | 46.727 |
| w21 | 103 | -0.117209 | -59.001 |
| w22 | 109 | 0.100143 | 18.232 |
| w23 | 109 | 0.117542 | 20.248 |
| w24 | 109 | 0.073679 | -14.994 |
| w25 | 110 | -0.03278 | -33.923 |
| w26 | 105 | -0.007459 | -6.659 |
| w27 | 108 | -0.246083 | -70.598 |
| w28 | 105 | 0.022113 | -1.574 |
| w29 | 105 | -0.04899 | -24.537 |
| w30 | 104 | -0.01157 | -9.726 |
| w31 | 108 | -0.032351 | -16.785 |
| w32 | 109 | -0.16385 | -49.781 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 510 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 105 | 0.086499 | 8.142 |
| w29 | 106 | -0.136822 | -38.091 |
| w30 | 106 | -0.023113 | -24.206 |
| w31 | 111 | 0.037876 | -6.34 |
| w32 | 129 | -0.244181 | -63.222 |

