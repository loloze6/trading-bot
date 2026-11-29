# Backtest of 023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days_1d

- Plan: `../../../../../03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 48 | -0.051141 | -4.517 |
| w2 | 29 | 0.200291 | 78.278 |
| w3 | 67 | -0.159983 | 38.299 |
| w4 | 21 | 0.019795 | -0.298 |
| w5 | 34 | 0.048096 | 68.267 |
| w6 | 31 | 0.095358 | 76.521 |
| w7 | 41 | -0.087426 | -14.97 |
| w8 | 17 | 0.049048 | -1.97 |
| w9 | 34 | -0.030107 | 7.976 |
| w10 | 52 | 0.056142 | 28.402 |
| w11 | 31 | 0.064927 | 28.243 |
| w12 | 40 | -0.03545 | 0.191 |
| w13 | 34 | 0.049459 | 17.487 |
| w14 | 29 | -0.046319 | 12.578 |
| w15 | 33 | 0.113189 | 114.014 |
| w16 | 20 | 0.033379 | 39.626 |
| w17 | 37 | 0.077285 | 6.09 |
| w18 | 16 | -0.005852 | -3.483 |
| w19 | 42 | -0.117328 | -23.166 |
| w20 | 27 | 0.025523 | 1.075 |
| w21 | 20 | -0.091679 | -19.193 |
| w22 | 55 | -0.021586 | 76.208 |
| w23 | 17 | 0.044824 | -9.459 |
| w24 | 49 | 0.050334 | 43.002 |
| w25 | 22 | 0.106118 | 42.854 |
| w26 | 44 | -0.089386 | -15.868 |
| w27 | 54 | -0.074969 | 26.214 |
| w28 | 19 | 0.039142 | 9.541 |
| w29 | 37 | -0.014955 | -0.376 |
| w30 | 15 | 0.004694 | -2.314 |
| w31 | 33 | -0.022891 | -22.089 |
| w32 | 35 | 0.078283 | 10.143 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 57 | -0.022736 | 15.621 |
| w2 | 39 | -0.006572 | -5.153 |
| w3 | 59 | -0.114812 | -23.736 |
| w4 | 22 | 0.167214 | 95.926 |
| w5 | 17 | 0.081438 | 18.37 |
| w6 | 24 | 0.072289 | 54.849 |
| w7 | 27 | -0.052612 | -7.693 |
| w8 | 37 | -0.083555 | -12.937 |
| w9 | 52 | -0.044525 | 3.692 |
| w10 | 56 | -0.190317 | -21.163 |
| w11 | 28 | 0.010224 | -1.207 |
| w12 | 48 | -0.030868 | 8.49 |
| w13 | 25 | 0.076991 | 31.53 |
| w14 | 64 | -0.124519 | -11.748 |
| w15 | 31 | -0.034366 | 18.929 |
| w16 | 20 | 0.023902 | 17.715 |
| w17 | 33 | 0.070519 | -1.751 |
| w18 | 9 | 0.188609 | 26.329 |
| w19 | 42 | -0.100253 | -16.592 |
| w20 | 25 | 0.037977 | 20.068 |
| w21 | 26 | -0.047513 | -7.338 |
| w22 | 33 | -0.145866 | -10.501 |
| w23 | 14 | -0.264123 | -36.578 |
| w24 | 40 | -0.123156 | -26.671 |
| w25 | 29 | 0.044553 | 22.953 |
| w26 | 48 | -0.035515 | 13.885 |
| w27 | 48 | -0.073484 | 0.536 |
| w28 | 16 | -0.183866 | -12.906 |
| w29 | 28 | 0.024399 | 17.801 |
| w30 | 32 | -0.159252 | -3.352 |
| w31 | 55 | -0.045294 | 16.951 |
| w32 | 37 | -0.044417 | -28.461 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 19 | 0.038803 | 1.176 |
| w8 | 27 | -0.064335 | -7.51 |
| w9 | 19 | 0.047559 | 0.759 |
| w10 | 58 | -0.145323 | -17.63 |
| w11 | 25 | -0.056716 | -11.584 |
| w12 | 33 | -0.01335 | -7.309 |
| w13 | 21 | 0.076054 | 32.601 |
| w14 | 42 | 0.031002 | 34.239 |
| w15 | 30 | 0.160147 | 60.023 |
| w16 | 18 | 0.111937 | 58.258 |
| w17 | 24 | 0.131202 | 31.684 |
| w18 | 13 | -0.057511 | -8.965 |
| w19 | 48 | -0.127821 | -29.947 |
| w21 | 23 | 0.028276 | 16.894 |
| w22 | 36 | -0.138929 | -27.23 |
| w23 | 20 | -0.121594 | -20.054 |
| w24 | 21 | 0.077721 | 7.76 |
| w25 | 33 | -0.002555 | -1.842 |
| w26 | 51 | 3.4e-05 | -2.879 |
| w27 | 16 | 0.44602 | 247.983 |
| w28 | 18 | -0.003667 | -1.778 |
| w29 | 11 | 0.14786 | 43.086 |
| w30 | 46 | 0.01123 | 9.44 |
| w31 | 55 | -0.16956 | -42.883 |
| w32 | 45 | 0.02668 | -5.134 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 29 | 0.014873 | -1.901 |
| w9 | 37 | -0.107169 | -30.712 |
| w10 | 64 | 0.04298 | 26.582 |
| w11 | 18 | -0.064365 | -8.228 |
| w12 | 31 | 0.02889 | 10.816 |
| w13 | 31 | 0.069283 | 37.799 |
| w14 | 59 | -0.191819 | -16.804 |
| w15 | 28 | -0.12874 | -24.18 |
| w16 | 17 | 0.066729 | 28.982 |
| w17 | 32 | -0.018244 | 8.887 |
| w18 | 11 | 0.010687 | -25.36 |
| w19 | 37 | -0.049569 | -14.458 |
| w20 | 21 | 0.003173 | -2.553 |
| w21 | 66 | -0.169204 | -25.288 |
| w22 | 33 | -0.005175 | -2.85 |
| w23 | 39 | 0.183833 | 24.25 |
| w24 | 30 | -0.079656 | 1.339 |
| w25 | 33 | 0.131592 | 34.837 |
| w26 | 46 | -0.071066 | -18.825 |
| w27 | 59 | -0.127427 | -31.761 |
| w28 | 43 | -0.112768 | -24.866 |
| w29 | 44 | -0.149417 | -23.158 |
| w30 | 33 | -0.154443 | -21.274 |
| w31 | 33 | -0.082445 | -12.822 |
| w32 | 41 | -0.029441 | 2.014 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 28 | 0.01796 | -5.84 |
| w3 | 27 | 0.011559 | -0.777 |
| w4 | 52 | 0.096858 | 177.965 |
| w5 | 20 | 0.219849 | 131.719 |
| w6 | 24 | 0.069861 | 73.957 |
| w7 | 18 | 0.114813 | 5.344 |
| w8 | 25 | 0.088693 | 26.352 |
| w9 | 45 | -0.051458 | 4.021 |
| w10 | 32 | -0.1318 | -15.305 |
| w11 | 24 | 0.006145 | 8.589 |
| w12 | 49 | -0.036629 | -5.28 |
| w13 | 20 | 0.054028 | 45.192 |
| w14 | 44 | -0.072343 | 49.94 |
| w15 | 28 | 0.002886 | 15.883 |
| w16 | 40 | 0.015129 | 87.137 |
| w17 | 34 | 0.077804 | 33.5 |
| w18 | 25 | -0.060031 | -4.986 |
| w19 | 30 | -0.031279 | -5.62 |
| w20 | 17 | 0.129104 | 27.949 |
| w21 | 28 | -0.06687 | -14.612 |
| w22 | 56 | -0.123617 | 19.265 |
| w23 | 21 | -0.087934 | -16.787 |
| w24 | 55 | 0.013096 | 8.753 |
| w25 | 24 | 0.106533 | 43.324 |
| w26 | 21 | -0.002419 | 0.003 |
| w27 | 52 | -0.079663 | -7.641 |
| w28 | 17 | 0.010723 | 15.925 |
| w29 | 42 | 0.111558 | 60.701 |
| w30 | 16 | -0.007004 | 2.566 |
| w31 | 41 | -0.033919 | -10.666 |
| w32 | 38 | 0.097561 | 33.143 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 17 | -0.152303 | -19.628 |
| w12 | 67 | -0.04355 | -6.404 |
| w13 | 22 | 0.069442 | 30.309 |
| w14 | 42 | -0.118834 | 21.228 |
| w15 | 32 | 0.01854 | 14.702 |
| w16 | 34 | 0.143465 | 68.847 |
| w17 | 30 | 0.07083 | 65.734 |
| w18 | 20 | 0.030058 | 16.093 |
| w19 | 43 | -0.024808 | -16.021 |
| w20 | 39 | -0.025106 | -17.194 |
| w21 | 31 | -0.077031 | 2.654 |
| w22 | 32 | -0.122268 | -13.995 |
| w23 | 30 | -0.07719 | -5.589 |
| w24 | 51 | 0.099432 | 57.398 |
| w25 | 17 | 0.055535 | -0.11 |
| w26 | 50 | -0.10887 | -19.687 |
| w27 | 30 | 0.165493 | 64.97 |
| w28 | 8 | -0.262583 | -20.33 |
| w29 | 20 | 0.094796 | 10.862 |
| w30 | 11 | 0.01939 | 13.827 |
| w31 | 66 | -0.190255 | -19.305 |
| w32 | 37 | 0.096301 | 20.365 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 16 | -0.027938 | -15.778 |
| w14 | 40 | -0.097038 | 24.029 |
| w15 | 36 | -0.114891 | -18.689 |
| w16 | 26 | 0.087066 | 21.864 |
| w17 | 31 | 0.026005 | 14.853 |
| w18 | 21 | -0.133523 | -15.735 |
| w19 | 33 | -0.017793 | 0.058 |
| w20 | 32 | 0.066667 | 29.223 |
| w21 | 26 | 0.024459 | 2.742 |
| w22 | 37 | -0.090527 | -1.306 |
| w23 | 60 | -0.013175 | 30.157 |
| w24 | 56 | -0.108945 | -37.083 |
| w25 | 12 | 0.054459 | -6.194 |
| w26 | 36 | 0.034471 | 47.609 |
| w27 | 55 | -0.020267 | -6.463 |
| w28 | 36 | -0.104315 | -33.494 |
| w29 | 18 | -0.020241 | -5.682 |
| w30 | 25 | 0.082101 | 38.07 |
| w31 | 42 | -0.082514 | -21.481 |
| w32 | 32 | -0.094246 | -24.818 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 36 | -0.147434 | -32.431 |
| w16 | 27 | 0.135408 | 84.239 |
| w17 | 34 | 0.001594 | 5.323 |
| w18 | 12 | -0.019255 | -7.536 |
| w19 | 35 | -0.047905 | 1.856 |
| w20 | 42 | 0.015934 | 3.761 |
| w21 | 13 | -0.128686 | -23.381 |
| w22 | 29 | -0.055138 | -15.862 |
| w23 | 49 | -0.006704 | 24.776 |
| w24 | 68 | -0.015284 | -1.038 |
| w25 | 12 | 0.06598 | -2.575 |
| w26 | 52 | -0.081714 | -21.708 |
| w27 | 44 | 0.064556 | 44.81 |
| w28 | 26 | 0.034454 | 7.705 |
| w29 | 13 | 0.162257 | 31.245 |
| w30 | 26 | 0.00753 | 21.224 |
| w31 | 49 | -0.020909 | -30.329 |
| w32 | 33 | -0.135079 | -36.915 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 18 | -0.106134 | -40.795 |
| w16 | 27 | 0.130065 | 80.01 |
| w17 | 28 | 0.060607 | 8.379 |
| w18 | 11 | -0.07781 | -10.361 |
| w19 | 36 | -0.020314 | -6.521 |
| w20 | 29 | -0.249066 | -29.046 |
| w21 | 22 | -0.022222 | -5.467 |
| w22 | 39 | -0.090415 | -2.519 |
| w23 | 32 | -0.024941 | -5.266 |
| w24 | 35 | -0.043048 | 11.302 |
| w25 | 31 | 0.125696 | 26.221 |
| w26 | 35 | -0.045333 | -0.12 |
| w27 | 23 | 0.151375 | 106.294 |
| w28 | 49 | -0.062997 | -21.349 |
| w29 | 53 | -0.053491 | 10.141 |
| w30 | 26 | 0.025051 | 5.967 |
| w31 | 27 | 0.075368 | 20.673 |
| w32 | 34 | 0.051597 | 3.669 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.032363 | 5.14 |
| w18 | 25 | -0.193982 | -18.082 |
| w19 | 48 | -0.025647 | 0.302 |
| w20 | 29 | 0.026244 | 3.017 |
| w21 | 36 | -0.098888 | -14.704 |
| w22 | 34 | -0.02863 | -7.857 |
| w23 | 36 | -0.093186 | -15.093 |
| w24 | 32 | 0.046995 | 30.644 |
| w25 | 10 | 0.08845 | 7.008 |
| w26 | 47 | -0.081888 | -13.682 |
| w27 | 57 | 0.095843 | 36.73 |
| w28 | 39 | -0.104794 | -11.235 |
| w29 | 25 | 0.070486 | 1.22 |
| w30 | 26 | -0.037454 | -8.017 |
| w31 | 55 | -0.125362 | -27.356 |
| w32 | 52 | -0.101549 | -4.313 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 30 | -0.120438 | -21.537 |
| w22 | 30 | -0.129283 | -25.01 |
| w23 | 22 | -0.058662 | -12.082 |
| w24 | 41 | 0.181734 | 151.497 |
| w25 | 18 | 0.041967 | 14.496 |
| w26 | 46 | -0.106384 | -13.479 |
| w27 | 49 | 0.027193 | 42.202 |
| w28 | 32 | -0.006572 | 7.861 |
| w29 | 21 | 0.020002 | -5.481 |
| w30 | 18 | 0.075907 | 14.961 |
| w31 | 50 | -0.200956 | -28.551 |
| w32 | 51 | 0.031868 | 7.48 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 34 | -0.133305 | -17.667 |
| w23 | 40 | 0.05061 | 27.953 |
| w24 | 48 | 0.055168 | 70.302 |
| w25 | 15 | 0.091381 | 41.998 |
| w26 | 20 | -0.046312 | -8.354 |
| w27 | 28 | -0.051653 | 16.377 |
| w28 | 32 | -0.08716 | 1.459 |
| w29 | 21 | 0.076235 | 11.743 |
| w30 | 16 | -0.15013 | -20.112 |
| w31 | 53 | -0.08228 | -18.785 |
| w32 | 34 | -0.03788 | -9.607 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 23 | -0.067133 | -1.439 |
| w26 | 33 | 0.010778 | 7.755 |
| w27 | 32 | -0.008897 | 34.874 |
| w28 | 23 | 0.105648 | 12.133 |
| w29 | 24 | -0.069266 | -11.72 |
| w30 | 24 | 0.016321 | 11.222 |
| w31 | 30 | -0.122438 | -27.127 |
| w32 | 36 | -0.0364 | -27.303 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 25 | 0.163912 | 111.874 |
| w6 | 15 | -0.010343 | 3.548 |
| w7 | 21 | -0.014991 | -6.029 |
| w8 | 21 | -0.052077 | -17.039 |
| w9 | 37 | -0.067449 | -14.041 |
| w10 | 61 | -0.057729 | 0.043 |
| w11 | 27 | -0.052409 | -12.653 |
| w12 | 41 | -0.021498 | 10.298 |
| w13 | 32 | 0.062001 | 55.526 |
| w14 | 43 | -0.129032 | 3.085 |
| w15 | 31 | -0.072666 | -8.577 |
| w16 | 16 | 0.104131 | 29.85 |
| w17 | 28 | 0.023803 | -1.372 |
| w18 | 25 | -0.132228 | -17.742 |
| w19 | 32 | -0.014603 | -24.952 |
| w20 | 29 | 0.025983 | 4.331 |
| w21 | 36 | -0.095609 | -7.262 |
| w22 | 37 | -0.230098 | -37.757 |
| w23 | 34 | -0.075757 | -9.541 |
| w24 | 41 | -0.129238 | -17.955 |
| w25 | 17 | 0.053236 | 6.075 |
| w26 | 41 | -0.01982 | -0.47 |
| w27 | 27 | -0.01672 | 20.943 |
| w28 | 30 | -0.13518 | -26.964 |
| w29 | 36 | -0.096188 | -25.744 |
| w30 | 30 | 0.147848 | 213.07 |
| w31 | 34 | 0.144818 | 26.07 |
| w32 | 36 | 0.107584 | 46.125 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 26 | 0.121276 | 73.179 |
| w7 | 16 | -0.123934 | -15.934 |
| w8 | 40 | -0.033328 | -3.853 |
| w9 | 44 | -0.050002 | -7.722 |
| w10 | 59 | -0.036218 | -3.365 |
| w11 | 16 | 0.062581 | 18.942 |
| w12 | 57 | -0.032195 | 3.759 |
| w13 | 28 | 0.035753 | 20.964 |
| w14 | 52 | -0.249067 | -4.439 |
| w15 | 31 | -0.079149 | -1.444 |
| w16 | 26 | -0.051292 | 9.668 |
| w17 | 31 | 0.028052 | -5.398 |
| w18 | 16 | -0.257993 | -28.846 |
| w19 | 55 | -0.081951 | -14.82 |
| w20 | 20 | 0.020513 | -6.658 |
| w21 | 31 | -0.14569 | -25.97 |
| w22 | 22 | -0.001269 | 3.472 |
| w23 | 29 | -0.005936 | -8.026 |
| w24 | 42 | -0.022854 | 3.729 |
| w25 | 35 | -0.064088 | -13.523 |
| w26 | 32 | -0.047179 | -6.999 |
| w27 | 29 | -0.030523 | -4.253 |
| w28 | 20 | 0.039071 | 11.233 |
| w29 | 33 | 0.180279 | 66.816 |
| w30 | 52 | -0.082526 | -4.077 |
| w31 | 23 | 0.054218 | 33.681 |
| w32 | 26 | 0.056887 | 48.583 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 36 | -0.025737 | 2.274 |
| w18 | 26 | -0.150694 | -5.773 |
| w19 | 33 | -0.100398 | -19.442 |
| w20 | 24 | 0.049739 | 3.745 |
| w21 | 34 | -0.193215 | -29.811 |
| w22 | 33 | -0.093764 | -3.601 |
| w23 | 27 | -0.094397 | -12.825 |
| w24 | 40 | -0.185158 | -35.725 |
| w25 | 14 | 0.062324 | 3.88 |
| w26 | 42 | -0.02604 | -9.995 |
| w27 | 29 | 0.230506 | 116.803 |
| w28 | 28 | -0.031135 | -5.596 |
| w29 | 15 | 0.021184 | 3.586 |
| w30 | 36 | -0.020744 | 10.177 |
| w31 | 39 | -0.163337 | -27.725 |
| w32 | 34 | 0.084526 | 24.474 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 33 | -0.046653 | -6.392 |
| w19 | 35 | 0.001789 | -2.941 |
| w20 | 28 | -0.00542 | -6.52 |
| w21 | 12 | -0.015787 | -9.517 |
| w22 | 35 | -0.039655 | 11.198 |
| w23 | 31 | -0.077012 | -31.072 |
| w24 | 46 | -0.133753 | -7.09 |
| w25 | 10 | 0.026238 | 2.423 |
| w26 | 48 | -0.047203 | -2.383 |
| w27 | 29 | 0.015413 | 6.624 |
| w28 | 17 | -0.025943 | 0.957 |
| w29 | 39 | 0.03456 | 2.956 |
| w30 | 29 | -0.140576 | -1.663 |
| w31 | 54 | -0.191869 | -26.077 |
| w32 | 38 | -0.035205 | -12.833 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 32 | 0.136838 | 44.126 |
| w21 | 17 | 0.005419 | -8.051 |
| w22 | 31 | 0.051099 | 39.108 |
| w23 | 15 | 0.019837 | 6.086 |
| w24 | 43 | 0.072889 | 179.758 |
| w25 | 13 | -0.092631 | -12.083 |
| w26 | 24 | -0.021248 | -10.887 |
| w27 | 30 | -0.077632 | -9.71 |
| w28 | 25 | -0.026248 | 9.491 |
| w29 | 18 | -0.041725 | -12.494 |
| w30 | 18 | 0.02998 | 18.615 |
| w31 | 58 | -0.111574 | -0.258 |
| w32 | 37 | -0.044615 | 0.147 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 22 | -0.047075 | 16.258 |
| w23 | 45 | -0.1498 | -28.703 |
| w24 | 47 | -0.22238 | -33.189 |
| w25 | 15 | 0.024243 | -2.912 |
| w26 | 44 | -0.021028 | 14.769 |
| w27 | 53 | -0.090404 | -22.578 |
| w28 | 11 | -0.001472 | 4.259 |
| w29 | 20 | 0.170776 | 36.836 |
| w30 | 24 | -0.013009 | 6.312 |
| w31 | 37 | 0.045662 | 4.717 |
| w32 | 19 | 0.038779 | 5.364 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 29 | 0.03005 | 6.811 |
| w29 | 11 | 0.142426 | 23.549 |
| w30 | 21 | 0.028692 | 18.825 |
| w31 | 59 | -0.112391 | -13.437 |
| w32 | 16 | 0.107218 | 18.797 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 22 | 0.039779 | 5.742 |
| w18 | 31 | 0.114355 | 50.721 |
| w19 | 38 | 0.005181 | 6.516 |
| w20 | 29 | 0.175909 | 34.214 |
| w21 | 29 | -0.190025 | -35.86 |
| w22 | 27 | -0.147129 | -31.636 |
| w23 | 39 | -0.05248 | -12.866 |
| w24 | 49 | -0.036149 | -5.462 |
| w25 | 14 | 0.022039 | 1.351 |
| w26 | 44 | -0.105186 | -16.457 |
| w27 | 48 | -0.030068 | -20.618 |
| w28 | 37 | -0.080745 | 1.612 |
| w29 | 16 | 0.066279 | 1.405 |
| w30 | 19 | -0.181358 | -27.768 |
| w31 | 51 | -0.125652 | -22.666 |
| w32 | 29 | 0.008748 | 1.496 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | -0.118993 | -19.435 |
| w19 | 37 | -0.033963 | -8.579 |
| w20 | 28 | 0.065997 | 10.637 |
| w21 | 32 | -0.042681 | 6.304 |
| w22 | 34 | 0.030949 | 50.008 |
| w23 | 36 | -0.291212 | -42.958 |
| w24 | 48 | -0.003522 | 1.711 |
| w25 | 20 | 0.103045 | 32.759 |
| w26 | 37 | -0.042992 | -8.214 |
| w27 | 34 | -0.059514 | 3.902 |
| w28 | 28 | -0.0875 | 0.937 |
| w29 | 16 | 0.032179 | -5.499 |
| w30 | 34 | 0.048453 | 32.513 |
| w31 | 57 | -0.166134 | -18.136 |
| w32 | 25 | -0.085994 | -28.333 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 33 | 0.011921 | -3.101 |
| w29 | 19 | -0.019177 | -4.29 |
| w30 | 21 | -0.189216 | 9.691 |
| w31 | 43 | 0.013087 | -2.062 |
| w32 | 32 | 0.0146 | -22.146 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 34 | 0.095226 | 1.5 |
| w16 | 19 | 0.060852 | 212.476 |
| w17 | 30 | 0.060418 | 5.035 |
| w18 | 22 | -0.091076 | -16.551 |
| w19 | 44 | -0.061205 | -11.488 |
| w20 | 31 | 0.021849 | -5.959 |
| w21 | 15 | 0.284302 | 24.091 |
| w22 | 37 | -0.178458 | -34.572 |
| w23 | 23 | 0.057189 | 9.476 |
| w24 | 34 | 0.034664 | 21.33 |
| w25 | 25 | 0.207219 | 88.932 |
| w26 | 47 | -0.030312 | -6.52 |
| w27 | 43 | 0.121501 | 98.335 |
| w28 | 26 | -0.012981 | 5.452 |
| w29 | 16 | 0.128518 | 24.744 |
| w30 | 20 | 0.003025 | -1.518 |
| w31 | 55 | -0.105206 | -10.024 |
| w32 | 30 | 0.116008 | 14.486 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 17 | 0.252018 | 127.52 |
| w26 | 22 | 0.062335 | 19.096 |
| w27 | 34 | 0.140426 | 49.342 |
| w28 | 32 | 0.03921 | 11.102 |
| w29 | 16 | 0.015247 | -1.278 |
| w30 | 27 | 0.03683 | 21.74 |
| w31 | 29 | 0.038216 | 16.847 |
| w32 | 27 | 0.053539 | -30.165 |

