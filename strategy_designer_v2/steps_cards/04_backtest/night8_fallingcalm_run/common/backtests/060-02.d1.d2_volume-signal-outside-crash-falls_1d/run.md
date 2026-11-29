# Backtest of 060-02.d1.d2_volume-signal-outside-crash-falls_1d

- Plan: `../../../../../03_test_plan/night8_fallingcalm_run/plans/060-02.d1.d2_volume-signal-outside-crash-falls_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.145862 | 22.702 |
| w2 | 4 | 0.032525 | 0.443 |
| w3 | 4 | -0.179349 | -5.714 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 8 | 0.057915 | 12.844 |
| w8 | 9 | 0.137775 | 7.84 |
| w9 | 12 | 0.114305 | 29.413 |
| w10 | 4 | 0.115154 | 1.77 |
| w11 | 2 | 0.056625 | 3.864 |
| w12 | 28 | 0.085124 | 12.301 |
| w13 | 6 | 0.031921 | -6.791 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.034784 | -2.784 |
| w17 | 18 | -0.054962 | -22.366 |
| w18 | 7 | 0.022056 | 5.843 |
| w19 | 26 | 0.198907 | 31.474 |
| w20 | 18 | 0.167009 | 9.775 |
| w21 | 27 | 0.071256 | 14.17 |
| w22 | 2 | 0.013896 | -2.594 |
| w23 | 6 | -0.033691 | -4.033 |
| w24 | 2 | 0.119839 | -0.921 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.017768 | -4.339 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | 0.023937 | -7.427 |
| w29 | 0 | None | 0.0 |
| w30 | 21 | -0.034277 | -8.25 |
| w31 | 17 | -0.073875 | -31.728 |
| w32 | 16 | -0.035666 | -9.167 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.088107 | 14.841 |
| w2 | 11 | 0.051218 | 7.761 |
| w3 | 0 | None | 0.0 |
| w4 | 6 | -0.02989 | -3.631 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | -0.024256 | -6.568 |
| w7 | 12 | 0.23269 | 17.73 |
| w8 | 19 | 0.153169 | 33.531 |
| w9 | 23 | 0.187783 | 43.57 |
| w10 | 0 | 0.023529 | 0.0 |
| w11 | 10 | 0.106034 | 14.231 |
| w12 | 23 | 0.014307 | 17.034 |
| w13 | 8 | -0.095495 | -14.678 |
| w14 | 5 | -0.033209 | -2.453 |
| w15 | 5 | -0.002746 | -5.598 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.035371 | 3.04 |
| w18 | 3 | 0.04809 | 1.525 |
| w19 | 21 | 0.073093 | 8.791 |
| w20 | 16 | 0.029826 | -5.897 |
| w21 | 12 | -0.059458 | -5.902 |
| w22 | 4 | 0.003799 | -0.922 |
| w23 | 7 | 0.063815 | 6.175 |
| w24 | 11 | -0.006125 | -0.796 |
| w25 | 4 | 0.011616 | 1.045 |
| w26 | 23 | 0.075348 | 4.785 |
| w27 | 2 | -0.051775 | -4.862 |
| w28 | 16 | 0.015754 | 0.413 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | -0.01001 | -10.084 |
| w31 | 28 | -0.327927 | -30.652 |
| w32 | 18 | 0.048429 | -12.837 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 8 | 0.09601 | 7.49 |
| w8 | 13 | -0.005516 | 11.169 |
| w9 | 10 | 0.115215 | 20.509 |
| w10 | 15 | 0.173762 | 9.971 |
| w11 | 16 | 0.079251 | 15.762 |
| w12 | 27 | 0.166292 | 33.228 |
| w13 | 7 | -0.113173 | -11.914 |
| w14 | 3 | -0.138875 | -6.386 |
| w15 | 7 | -0.013845 | -5.666 |
| w16 | 2 | -0.387895 | -2.667 |
| w17 | 12 | 0.049522 | 7.442 |
| w18 | 12 | -0.062627 | -2.765 |
| w19 | 13 | 0.13344 | 35.565 |
| w21 | 5 | 0.068934 | 10.924 |
| w22 | 4 | -0.000979 | -1.521 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.068307 | -8.737 |
| w25 | 15 | -0.045486 | -4.406 |
| w26 | 20 | -0.008738 | 9.011 |
| w27 | 5 | -0.075666 | 0.768 |
| w28 | 6 | 0.056405 | 4.577 |
| w29 | 0 | None | 0.0 |
| w30 | 28 | 0.001666 | 10.604 |
| w31 | 18 | -0.146653 | -38.848 |
| w32 | 31 | -0.083439 | -14.941 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 10 | 0.025863 | 7.195 |
| w9 | 17 | 0.015862 | -20.173 |
| w10 | 10 | -0.025317 | 0.402 |
| w11 | 9 | 0.047854 | 4.515 |
| w12 | 16 | -0.123119 | -13.603 |
| w13 | 10 | -0.070549 | -18.881 |
| w14 | 4 | -0.079166 | -1.411 |
| w15 | 8 | -0.093414 | -10.986 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.006906 | 1.369 |
| w18 | 14 | -0.089293 | -25.134 |
| w19 | 19 | 0.080837 | 16.78 |
| w20 | 13 | 0.049064 | -5.772 |
| w21 | 20 | -0.022448 | 7.389 |
| w22 | 12 | -0.036078 | -10.467 |
| w23 | 20 | -0.015282 | 6.97 |
| w24 | 3 | 0.011592 | 1.061 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | 0.018095 | 11.168 |
| w27 | 7 | -0.040688 | -9.353 |
| w28 | 19 | -0.055575 | -5.496 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.054345 | 6.126 |
| w31 | 22 | -0.06611 | -10.638 |
| w32 | 9 | 0.008736 | -1.646 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 8 | -0.076995 | -4.414 |
| w3 | 15 | -0.048963 | -33.665 |
| w4 | 2 | 0.003206 | 14.439 |
| w5 | 2 | 0.000234 | 4.091 |
| w6 | 8 | -0.034146 | -7.072 |
| w7 | 6 | 0.171067 | 16.51 |
| w8 | 20 | 0.018527 | 33.338 |
| w9 | 17 | 0.085418 | 7.875 |
| w10 | 0 | -0.00505 | 0.0 |
| w11 | 9 | 0.070539 | 8.174 |
| w12 | 23 | 0.075024 | 21.126 |
| w13 | 2 | -0.006572 | -1.647 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | -0.028358 | -5.055 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.00192 | -6.716 |
| w18 | 1 | -0.036724 | -1.255 |
| w19 | 18 | 0.263645 | 57.674 |
| w20 | 11 | 0.021956 | 5.408 |
| w21 | 31 | -0.011095 | -26.065 |
| w22 | 2 | -0.04153 | -4.913 |
| w23 | 7 | -0.027599 | 0.578 |
| w24 | 13 | 0.032801 | 3.802 |
| w25 | 1 | None | -0.034 |
| w26 | 13 | -0.19029 | -29.016 |
| w27 | 9 | -0.03503 | -15.217 |
| w28 | 27 | 0.07448 | 1.165 |
| w29 | 0 | None | 0.0 |
| w30 | 29 | 0.003074 | -2.019 |
| w31 | 8 | -0.015238 | -13.35 |
| w32 | 6 | -0.009207 | 0.526 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 9 | 0.145889 | 36.226 |
| w12 | 22 | -0.068843 | -10.445 |
| w13 | 4 | -0.009261 | -10.802 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | -0.078017 | -21.639 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.087095 | 0.461 |
| w18 | 15 | -0.055082 | -1.139 |
| w19 | 31 | -0.074992 | -28.407 |
| w20 | 14 | 0.032247 | 3.214 |
| w21 | 28 | 0.110858 | 23.613 |
| w22 | 2 | -0.071165 | -7.044 |
| w23 | 10 | -0.06341 | 6.041 |
| w24 | 6 | 0.061649 | -1.124 |
| w25 | 3 | 0.11586 | 7.653 |
| w26 | 27 | 0.016776 | 7.514 |
| w27 | 10 | 0.034575 | -9.306 |
| w28 | 25 | -0.072748 | -15.164 |
| w29 | 4 | 0.020351 | -7.524 |
| w30 | 12 | 0.007558 | -5.068 |
| w31 | 21 | 0.103964 | 29.224 |
| w32 | 5 | 0.119278 | -18.06 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.046805 | 4.289 |
| w14 | 2 | 0.037966 | 6.749 |
| w15 | 8 | -0.000661 | 3.759 |
| w16 | 2 | -0.134104 | -4.235 |
| w17 | 13 | -0.013162 | -9.306 |
| w18 | 10 | 0.021086 | 9.792 |
| w19 | 19 | 0.011 | -15.191 |
| w20 | 3 | 0.007378 | 22.379 |
| w21 | 16 | -0.023899 | 0.386 |
| w22 | 13 | -0.039319 | -7.363 |
| w23 | 27 | 0.083815 | 33.576 |
| w24 | 23 | 0.009534 | -0.117 |
| w25 | 3 | -0.078357 | -4.117 |
| w26 | 36 | 0.072179 | 4.775 |
| w27 | 5 | 0.002165 | 3.771 |
| w28 | 19 | 0.032681 | 2.179 |
| w29 | 6 | -0.100368 | -7.167 |
| w30 | 37 | 0.107501 | 16.945 |
| w31 | 24 | -0.147018 | -31.753 |
| w32 | 19 | 0.027756 | 2.948 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 18 | 0.03898 | 7.298 |
| w16 | 0 | 0.010803 | 0.0 |
| w17 | 12 | 0.068204 | 1.169 |
| w18 | 10 | -0.147386 | -11.045 |
| w19 | 18 | 0.020607 | 9.256 |
| w20 | 24 | 0.030791 | -9.178 |
| w21 | 20 | 0.014677 | -38.373 |
| w22 | 14 | -0.02863 | -3.76 |
| w23 | 33 | 0.067447 | 18.103 |
| w24 | 11 | 0.089584 | -19.896 |
| w25 | 2 | -0.084319 | -8.029 |
| w26 | 21 | -0.043778 | 7.866 |
| w27 | 6 | 0.004571 | -11.296 |
| w28 | 18 | 0.01493 | 0.542 |
| w29 | 8 | 0.057147 | 13.861 |
| w30 | 40 | 0.099241 | 7.474 |
| w31 | 22 | 0.109512 | 23.897 |
| w32 | 20 | -0.021183 | -7.508 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | -0.015985 | -3.671 |
| w16 | 2 | 0.010493 | 0.853 |
| w17 | 10 | 0.085521 | 3.102 |
| w18 | 6 | 0.058073 | 7.583 |
| w19 | 25 | 0.08417 | 27.822 |
| w20 | 6 | -0.028326 | -2.542 |
| w21 | 16 | 0.040359 | -12.955 |
| w22 | 2 | 0.013223 | -1.497 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.092492 | -15.361 |
| w26 | 2 | -0.061084 | 0.882 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.201406 | -10.588 |
| w29 | 0 | None | 0.0 |
| w30 | 34 | 0.019267 | 4.43 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.029323 | -4.863 |
| w18 | 3 | -0.006327 | 0.36 |
| w19 | 20 | -0.005815 | -11.517 |
| w20 | 17 | -0.101768 | -22.645 |
| w21 | 25 | 0.070202 | 9.168 |
| w22 | 9 | -0.012101 | -5.524 |
| w23 | 24 | 0.096889 | 30.994 |
| w24 | 20 | 0.013704 | 15.444 |
| w25 | 1 | 0.031903 | 2.909 |
| w26 | 31 | 0.036654 | -7.714 |
| w27 | 10 | 0.015019 | -7.293 |
| w28 | 25 | 0.031103 | 6.584 |
| w29 | 9 | 0.138339 | 1.579 |
| w30 | 20 | 0.089083 | 6.397 |
| w31 | 19 | -0.11189 | -13.319 |
| w32 | 26 | -0.090485 | -53.214 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | -0.035311 | 4.694 |
| w22 | 9 | -0.058 | -7.05 |
| w23 | 19 | 0.138644 | 33.345 |
| w24 | 14 | 0.134427 | 44.072 |
| w25 | 2 | -0.044079 | -2.332 |
| w26 | 22 | 0.007046 | 1.034 |
| w27 | 2 | 0.002051 | -8.941 |
| w28 | 18 | 0.168545 | 19.281 |
| w29 | 5 | 0.018635 | -17.42 |
| w30 | 12 | -0.016151 | 7.222 |
| w31 | 17 | -0.198562 | -29.706 |
| w32 | 15 | -0.114913 | -25.436 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.019726 | -5.785 |
| w23 | 26 | 0.083379 | 24.397 |
| w24 | 25 | -0.071899 | -17.635 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.043708 | 2.818 |
| w27 | 8 | -0.032926 | -9.917 |
| w28 | 24 | 0.140708 | 18.634 |
| w29 | 5 | 0.033547 | -8.988 |
| w30 | 19 | 0.044881 | -10.965 |
| w31 | 6 | -0.026483 | -9.005 |
| w32 | 3 | 0.069234 | 1.08 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 2 | 0.000174 | 3.013 |
| w26 | 24 | 0.020343 | 7.784 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | -0.165971 | -26.494 |
| w29 | 4 | -0.003082 | -2.085 |
| w30 | 19 | -0.02218 | -17.546 |
| w31 | 11 | -0.0754 | -1.511 |
| w32 | 10 | -0.042569 | -4.683 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 2 | -0.024076 | -0.381 |
| w6 | 8 | 0.058624 | 4.245 |
| w7 | 11 | 0.024399 | 4.642 |
| w8 | 11 | -0.110835 | -12.401 |
| w9 | 22 | -0.046888 | -2.889 |
| w10 | 8 | 0.080709 | -1.865 |
| w11 | 4 | 0.186075 | 36.408 |
| w12 | 32 | -0.254916 | -32.526 |
| w13 | 3 | 0.041758 | 16.662 |
| w14 | 0 | None | 0.0 |
| w15 | 14 | -0.031948 | 10.375 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.074975 | 7.965 |
| w18 | 3 | -0.041679 | -10.428 |
| w19 | 13 | -0.025518 | -10.058 |
| w20 | 10 | -0.071591 | -13.755 |
| w21 | 26 | -0.014049 | 24.003 |
| w22 | 12 | -0.181674 | -11.016 |
| w23 | 19 | 0.047614 | 26.316 |
| w24 | 13 | 0.016065 | -0.307 |
| w25 | 14 | -0.112543 | -28.244 |
| w26 | 14 | 0.067185 | 7.857 |
| w27 | 7 | -0.046023 | -14.954 |
| w28 | 13 | 0.161922 | 21.145 |
| w29 | 10 | 0.021369 | 4.402 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | -0.083308 | -0.193 |
| w32 | 3 | 0.006162 | -0.517 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | -0.00123 | -6.804 |
| w7 | 15 | 0.004929 | -11.022 |
| w8 | 14 | 0.079854 | 31.492 |
| w9 | 13 | 0.117915 | 11.467 |
| w10 | 8 | 0.093353 | -2.227 |
| w11 | 7 | 0.009345 | -6.102 |
| w12 | 22 | -0.059933 | -0.628 |
| w13 | 6 | 0.036197 | 27.24 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.007327 | -2.485 |
| w18 | 15 | -0.201612 | -15.836 |
| w19 | 21 | -0.200215 | -18.597 |
| w20 | 8 | 0.179075 | 19.007 |
| w21 | 20 | -0.081337 | -6.837 |
| w22 | 6 | 0.225941 | 2.561 |
| w23 | 10 | -0.182474 | -7.257 |
| w24 | 10 | 0.028666 | -1.323 |
| w25 | 13 | 0.008319 | 11.886 |
| w26 | 8 | -0.110838 | -5.664 |
| w27 | 4 | 0.128093 | 0.483 |
| w28 | 6 | -0.138915 | -17.312 |
| w29 | 14 | -0.016893 | -2.368 |
| w30 | 4 | -0.04276 | -2.305 |
| w31 | 9 | -0.021218 | -1.598 |
| w32 | 5 | 0.016182 | 5.349 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.086698 | 2.639 |
| w18 | 0 | None | 0.0 |
| w19 | 10 | 0.014229 | 9.211 |
| w20 | 7 | -0.108677 | -20.522 |
| w21 | 18 | -0.042031 | -5.077 |
| w22 | 8 | -0.067713 | -10.674 |
| w23 | 30 | 0.080093 | 11.384 |
| w24 | 4 | 0.037513 | 1.241 |
| w25 | 19 | -0.045008 | -11.577 |
| w26 | 16 | -0.062829 | -8.853 |
| w27 | 8 | 0.076937 | -3.192 |
| w28 | 9 | 0.23224 | 25.825 |
| w29 | 6 | 0.06091 | -1.217 |
| w30 | 29 | -0.088303 | -12.031 |
| w31 | 28 | 0.072622 | 12.346 |
| w32 | 4 | 0.069304 | 42.431 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.103303 | -20.516 |
| w19 | 5 | -0.006366 | -13.251 |
| w20 | 5 | 0.017388 | -4.375 |
| w21 | 16 | -0.137736 | -6.409 |
| w22 | 17 | -0.064092 | -22.036 |
| w23 | 25 | 0.307041 | 72.336 |
| w24 | 4 | 0.018273 | -8.077 |
| w25 | 3 | -0.049224 | -10.307 |
| w26 | 11 | -0.09028 | -3.909 |
| w27 | 0 | None | 0.0 |
| w28 | 23 | 0.086217 | -0.545 |
| w29 | 0 | None | 0.0 |
| w30 | 21 | 0.181924 | 10.941 |
| w31 | 34 | 0.040275 | 14.231 |
| w32 | 16 | 0.060257 | 14.152 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | -0.080261 | -16.534 |
| w21 | 7 | 0.100285 | 8.741 |
| w22 | 4 | 0.016257 | -3.635 |
| w23 | 8 | -0.024008 | 2.248 |
| w24 | 3 | 0.0845 | -4.371 |
| w25 | 4 | 0.063787 | 2.721 |
| w26 | 25 | -0.045153 | 4.225 |
| w27 | 5 | 0.015079 | -3.69 |
| w28 | 26 | -0.119608 | -11.158 |
| w29 | 2 | 0.183403 | 2.486 |
| w30 | 22 | 0.059666 | 1.016 |
| w31 | 21 | -0.095227 | -29.168 |
| w32 | 6 | -0.023005 | -2.841 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.09422 | 7.026 |
| w23 | 19 | -0.060589 | -3.215 |
| w24 | 13 | 0.031393 | -2.117 |
| w25 | 9 | -0.015758 | -2.455 |
| w26 | 21 | 0.032325 | 1.582 |
| w27 | 8 | -0.02014 | -8.208 |
| w28 | 13 | 0.05585 | 7.697 |
| w29 | 3 | 0.002174 | -0.04 |
| w30 | 16 | 0.086832 | 20.459 |
| w31 | 15 | -0.006734 | -1.375 |
| w32 | 5 | 0.086459 | 4.259 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 14 | -0.17256 | -23.184 |
| w29 | 4 | 0.018567 | -13.064 |
| w30 | 34 | 0.05082 | 39.621 |
| w31 | 22 | -0.100869 | -33.034 |
| w32 | 3 | 0.033594 | 4.198 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 18 | 1.5e-05 | -2.041 |
| w18 | 20 | 0.021706 | 5.738 |
| w19 | 20 | -0.069447 | 4.617 |
| w20 | 16 | 0.042339 | -5.928 |
| w21 | 17 | 0.112971 | 22.694 |
| w22 | 3 | 0.039957 | 3.298 |
| w23 | 15 | 0.119508 | 27.494 |
| w24 | 16 | 0.023769 | 19.654 |
| w25 | 0 | None | 0.0 |
| w26 | 30 | -0.152108 | -11.445 |
| w27 | 6 | -0.027873 | -3.527 |
| w28 | 19 | 0.000678 | 21.319 |
| w29 | 7 | 0.027147 | 0.825 |
| w30 | 13 | 0.134968 | 148.956 |
| w31 | 8 | 0.055506 | 11.761 |
| w32 | 21 | 0.009157 | 4.836 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.024345 | -7.354 |
| w19 | 12 | 0.079986 | 0.053 |
| w20 | 12 | -0.062892 | 11.409 |
| w21 | 20 | -0.158219 | -7.411 |
| w22 | 9 | -0.026548 | -4.93 |
| w23 | 20 | 0.026061 | 3.105 |
| w24 | 19 | 0.025285 | 2.489 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.14287 | 1.821 |
| w27 | 2 | -0.024747 | -6.827 |
| w28 | 18 | 0.005742 | -6.668 |
| w29 | 6 | -0.085629 | -10.699 |
| w30 | 20 | -0.074418 | -38.105 |
| w31 | 27 | 0.038336 | 2.139 |
| w32 | 11 | 0.027653 | 13.003 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 27 | 0.100239 | 7.722 |
| w29 | 11 | 0.074004 | 0.436 |
| w30 | 21 | 0.202531 | 41.807 |
| w31 | 10 | -0.047148 | -1.455 |
| w32 | 20 | 0.031584 | -0.893 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | 0.056591 | -1.598 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.034032 | 3.976 |
| w18 | 5 | 0.047221 | 5.767 |
| w19 | 20 | 0.085774 | 16.256 |
| w20 | 19 | 0.193801 | 17.306 |
| w21 | 17 | -0.041928 | 18.275 |
| w22 | 12 | -0.047032 | 0.008 |
| w23 | 8 | -0.004195 | 9.518 |
| w24 | 5 | 0.053166 | -1.486 |
| w25 | 3 | 0.020413 | -2.999 |
| w26 | 20 | 0.041376 | 5.878 |
| w27 | 9 | -0.011625 | -4.454 |
| w28 | 23 | -0.044852 | 5.641 |
| w29 | 4 | -0.06722 | -6.769 |
| w30 | 17 | 0.066456 | 24.799 |
| w31 | 17 | -0.136298 | -19.754 |
| w32 | 24 | 0.068366 | 5.133 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 10 | -0.00821 | -15.763 |
| w26 | 7 | -0.246852 | -11.792 |
| w27 | 6 | 0.021825 | -5.262 |
| w28 | 15 | 0.067297 | 2.924 |
| w29 | 5 | -0.081599 | -10.336 |
| w30 | 21 | 0.010063 | -7.706 |
| w31 | 8 | 0.011918 | -0.687 |
| w32 | 16 | -0.048186 | -33.614 |

