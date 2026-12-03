# Backtest of 031-01.b2.b1_long-up-streaks-ten-day-continuation_1d

- Plan: `../../../../../03_test_plan/night6_streak_run/plans/031-01.b2.b1_long-up-streaks-ten-day-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 19 | 0.099737 | 74.845 |
| w3 | 29 | 0.010845 | 97.495 |
| w4 | 27 | -0.070457 | -0.722 |
| w5 | 23 | -0.096151 | 62.83 |
| w6 | 25 | 0.08796 | 85.391 |
| w7 | 17 | -0.056613 | -10.24 |
| w8 | 17 | 0.100524 | -9.075 |
| w9 | 14 | 0.017166 | -43.315 |
| w10 | 8 | 0.026482 | 51.737 |
| w11 | 31 | 0.108883 | 73.212 |
| w12 | 11 | -0.013295 | -12.766 |
| w13 | 14 | -0.056855 | -12.399 |
| w14 | 11 | -0.177327 | 23.217 |
| w15 | 24 | 0.057883 | 188.87 |
| w16 | 28 | -0.008928 | 32.924 |
| w17 | 18 | 0.00537 | 5.054 |
| w18 | 11 | -0.060851 | -3.452 |
| w19 | 13 | 0.014507 | -8.037 |
| w20 | 19 | -0.065428 | -30.904 |
| w21 | 15 | -0.074669 | -23.287 |
| w22 | 21 | 0.166549 | 98.315 |
| w23 | 17 | 0.018055 | -13.247 |
| w24 | 17 | 0.10687 | 99.82 |
| w25 | 21 | 0.092674 | 49.267 |
| w26 | 16 | -0.034176 | -8.054 |
| w27 | 25 | 0.072092 | 61.471 |
| w28 | 19 | -0.039632 | -2.392 |
| w29 | 14 | 0.023318 | 9.062 |
| w30 | 22 | -0.003151 | -31.666 |
| w31 | 25 | 0.059963 | -21.826 |
| w32 | 22 | 0.092157 | -0.457 |

- LTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | 0.034063 | 0.0 |
| w3 | 1 | -0.10117 | 7.319 |
| w4 | 21 | 0.113659 | 112.434 |
| w5 | 19 | 0.070208 | 48.719 |
| w6 | 14 | -0.107338 | 99.139 |
| w7 | 11 | -0.142041 | -10.393 |
| w8 | 14 | -0.07738 | -35.26 |
| w9 | 11 | 0.030362 | -30.198 |
| w10 | 11 | -0.017848 | 64.187 |
| w11 | 8 | 0.003417 | -12.907 |
| w12 | 15 | -0.056373 | -23.513 |
| w13 | 28 | -0.067445 | 14.761 |
| w14 | 8 | -0.292221 | 27.835 |
| w15 | 30 | -0.090258 | 63.636 |
| w16 | 24 | 0.016505 | 15.525 |
| w17 | 18 | -0.017985 | -1.035 |
| w18 | 12 | 0.017786 | -7.705 |
| w19 | 12 | -0.057389 | -14.533 |
| w20 | 17 | -0.038956 | -25.635 |
| w21 | 13 | 0.008944 | 4.016 |
| w22 | 11 | -0.037809 | 8.609 |
| w23 | 19 | 0.118966 | -4.892 |
| w24 | 24 | -0.002945 | 7.844 |
| w25 | 23 | -0.015742 | 17.645 |
| w26 | 32 | 0.050463 | -12.894 |
| w27 | 29 | -0.142346 | 50.752 |
| w28 | 12 | 0.064064 | -8.061 |
| w29 | 15 | 0.040314 | 19.781 |
| w30 | 17 | -0.111833 | -25.48 |
| w31 | 18 | -0.027109 | -25.71 |
| w32 | 21 | 0.059652 | -18.017 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 914 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | -0.007801 | -2.812 |
| w14 | 14 | 0.139648 | 46.514 |
| w15 | 25 | 0.01809 | 98.766 |
| w16 | 16 | -0.106929 | 60.317 |
| w17 | 14 | -0.134229 | 26.989 |
| w18 | 19 | -0.090044 | -26.962 |
| w19 | 15 | 0.161808 | -10.679 |
| w21 | 0 | -0.079372 | 0.0 |
| w22 | 0 | -0.054756 | 0.0 |
| w23 | 2 | -0.027791 | -1.717 |
| w24 | 18 | 0.003803 | 31.813 |
| w25 | 9 | -0.137702 | -3.684 |
| w26 | 19 | 0.063655 | 28.611 |
| w27 | 17 | 0.159979 | 262.444 |
| w28 | 12 | -0.051876 | -5.516 |
| w29 | 23 | 0.047723 | 27.378 |
| w30 | 15 | -0.049526 | -25.838 |
| w31 | 21 | 0.128186 | -16.537 |
| w32 | 30 | 0.078143 | -26.807 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 9 | -0.32786 | 0.482 |
| w15 | 10 | -0.022525 | 19.29 |
| w16 | 17 | -0.117697 | 43.97 |
| w17 | 10 | -0.152396 | 6.672 |
| w18 | 11 | 0.009201 | -17.644 |
| w19 | 11 | -0.035512 | -18.535 |
| w20 | 18 | 0.058824 | -26.382 |
| w21 | 7 | -0.160446 | -13.728 |
| w22 | 30 | 0.081583 | 23.357 |
| w23 | 17 | -0.173139 | 67.324 |
| w24 | 16 | 0.008681 | 19.142 |
| w25 | 21 | 0.217688 | 86.236 |
| w26 | 20 | 0.093699 | -20.803 |
| w27 | 11 | -0.051963 | 24.197 |
| w28 | 26 | -0.034893 | -10.707 |
| w29 | 24 | -0.103683 | 29.3 |
| w30 | 12 | -0.126268 | -4.909 |
| w31 | 19 | -0.152061 | -20.514 |
| w32 | 17 | 0.068161 | -37.593 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 25 | 0.053758 | -26.851 |
| w9 | 10 | -0.022012 | -15.966 |
| w10 | 11 | -0.127692 | 6.824 |
| w11 | 14 | 0.037411 | 16.798 |
| w12 | 18 | 0.091871 | -19.818 |
| w13 | 18 | -0.043183 | 37.206 |
| w14 | 13 | 0.074784 | 75.842 |
| w15 | 21 | -0.059406 | 25.445 |
| w16 | 28 | -0.133433 | 49.748 |
| w17 | 22 | -0.008058 | 29.962 |
| w18 | 10 | -0.051435 | -1.971 |
| w19 | 17 | 0.03278 | -5.632 |
| w20 | 13 | -0.008015 | -24.963 |
| w21 | 9 | -0.042015 | -15.675 |
| w22 | 26 | 0.061596 | 42.035 |
| w23 | 12 | -0.04196 | -8.647 |
| w24 | 31 | 0.00526 | 60.391 |
| w25 | 14 | -0.025382 | 19.61 |
| w26 | 12 | -0.061124 | -17.097 |
| w27 | 25 | -0.018524 | 33.39 |
| w28 | 4 | -0.141054 | -31.256 |
| w29 | 22 | 0.014826 | 69.672 |
| w30 | 22 | 0.10011 | -20.848 |
| w31 | 27 | 0.043579 | -22.938 |
| w32 | 20 | 0.071939 | 13.387 |

- ADAUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 17 | -0.068878 | 44.984 |
| w18 | 18 | -0.088313 | -27.975 |
| w19 | 5 | -0.075638 | -24.498 |
| w20 | 17 | -0.04877 | -18.544 |
| w21 | 12 | -0.065895 | -38.268 |
| w22 | 26 | 0.070055 | 35.874 |
| w23 | 22 | -0.097548 | -23.585 |
| w24 | 32 | 0.055641 | 173.231 |
| w25 | 21 | 0.096002 | -4.003 |
| w26 | 22 | 0.109067 | -15.185 |
| w27 | 26 | 0.237051 | 157.15 |
| w28 | 15 | -0.018726 | -6.726 |
| w29 | 21 | -0.032585 | -0.408 |
| w30 | 14 | 0.004579 | -35.546 |
| w31 | 11 | -0.038077 | -18.148 |
| w32 | 27 | 0.190398 | -21.17 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 8 | -0.1716 | -24.208 |
| w20 | 15 | 0.074555 | 0.614 |
| w21 | 13 | 0.019092 | -16.184 |
| w22 | 25 | -0.004217 | 9.68 |
| w23 | 10 | -0.160659 | -31.446 |
| w24 | 21 | -0.104152 | 41.278 |
| w25 | 12 | -0.057532 | -2.278 |
| w26 | 12 | -0.022555 | -30.768 |
| w27 | 23 | 0.031116 | 43.56 |
| w28 | 17 | 0.039189 | -13.849 |
| w29 | 16 | 0.053702 | -4.352 |
| w30 | 12 | -0.106018 | -35.23 |
| w31 | 22 | 0.108263 | -15.689 |
| w32 | 15 | -0.113236 | -18.711 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 18 | 0.039944 | -25.571 |
| w22 | 26 | 0.020914 | 3.044 |
| w23 | 16 | -0.067084 | -32.561 |
| w24 | 28 | -0.133365 | 124.014 |
| w25 | 19 | -0.000631 | 18.685 |
| w26 | 28 | 0.063976 | -23.733 |
| w27 | 28 | 0.029141 | 142.059 |
| w28 | 19 | 0.083102 | -14.501 |
| w29 | 21 | 0.16505 | 8.378 |
| w30 | 14 | -0.030191 | -25.593 |
| w31 | 27 | 0.150817 | -9.012 |
| w32 | 20 | -0.037785 | -29.094 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 16 | -0.036565 | 29.721 |
| w23 | 20 | -0.067585 | 12.835 |
| w24 | 28 | 0.040481 | 47.259 |
| w25 | 26 | 0.058412 | 36.922 |
| w26 | 29 | 0.100556 | 40.006 |
| w27 | 25 | 0.246794 | 89.713 |
| w28 | 15 | -0.100108 | -1.78 |
| w29 | 18 | -0.060347 | 61.057 |
| w30 | 18 | -0.02804 | -17.162 |
| w31 | 10 | -0.201722 | 18.638 |
| w32 | 36 | 0.171857 | -5.154 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 9 | -0.033566 | -20.684 |
| w24 | 27 | -0.029861 | 77.04 |
| w25 | 16 | 0.000263 | 7.131 |
| w26 | 20 | 0.092035 | -28.869 |
| w27 | 27 | 0.096833 | 53.846 |
| w28 | 11 | 0.038189 | -18.035 |
| w29 | 13 | -0.131517 | -11.123 |
| w30 | 17 | -0.02034 | -29.461 |
| w31 | 16 | -0.06351 | -23.038 |
| w32 | 30 | 0.055458 | -35.121 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 30 | 0.022323 | 27.915 |
| w28 | 18 | -0.049458 | -27.296 |
| w29 | 16 | -0.047713 | -5.729 |
| w30 | 21 | 0.101801 | -26.692 |
| w31 | 25 | 0.046818 | -15.382 |
| w32 | 12 | -0.008832 | -15.663 |

- NEARUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 14 | -0.06589 | -30.93 |
| w29 | 12 | -0.086376 | -10.855 |
| w30 | 25 | 0.056769 | -6.96 |
| w31 | 20 | 0.003532 | -17.576 |
| w32 | 15 | -0.028354 | 19.312 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 23 | 0.114961 | -14.422 |
| w32 | 14 | 0.055686 | -6.836 |

- ZECUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 11 | -0.001352 | -1.761 |
| w12 | 30 | 0.082484 | -34.408 |
| w13 | 21 | 0.057751 | 57.241 |
| w14 | 10 | -0.128366 | 24.666 |
| w15 | 13 | -0.065479 | -6.301 |
| w16 | 31 | 0.123506 | 65.312 |
| w17 | 19 | -0.044161 | -2.873 |
| w18 | 13 | 0.101533 | 11.057 |
| w19 | 13 | -0.033463 | 0.957 |
| w20 | 17 | -0.051403 | -17.912 |
| w21 | 11 | -0.06694 | -29.718 |
| w22 | 22 | -0.024089 | -8.42 |
| w23 | 23 | 0.004153 | -16.36 |
| w24 | 26 | -0.052845 | 12.276 |
| w25 | 19 | 0.005911 | -2.335 |
| w26 | 18 | 0.067101 | 32.617 |
| w27 | 18 | 0.009449 | 42.501 |
| w28 | 18 | -0.018883 | -15.614 |
| w29 | 20 | -0.014518 | -6.987 |
| w30 | 30 | 0.093379 | 250.363 |
| w31 | 12 | 0.103379 | -0.069 |
| w32 | 22 | 0.125715 | 44.74 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 14 | -0.03007 | -27.803 |
| w13 | 23 | -0.019055 | 18.482 |
| w14 | 13 | -0.138656 | 59.088 |
| w15 | 17 | -0.212206 | 39.552 |
| w16 | 17 | -0.005429 | 65.862 |
| w17 | 24 | -0.05307 | -16.097 |
| w18 | 13 | -0.13408 | -14.823 |
| w19 | 18 | -0.068966 | -14.303 |
| w20 | 10 | -0.067395 | -0.897 |
| w21 | 5 | -0.158301 | -0.881 |
| w22 | 7 | -0.18681 | -2.359 |
| w23 | 22 | 0.220552 | -5.522 |
| w24 | 21 | -0.142549 | 20.429 |
| w25 | 24 | -0.056639 | -37.104 |
| w26 | 31 | -0.077224 | 28.267 |
| w27 | 30 | 0.007355 | 2.873 |
| w28 | 22 | -0.021375 | 10.323 |
| w29 | 21 | 0.03282 | -8.52 |
| w30 | 20 | -0.007904 | 24.281 |
| w31 | 10 | -0.123643 | -4.795 |
| w32 | 16 | -0.135454 | 29.366 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | -0.080826 | -18.561 |
| w24 | 27 | -0.11712 | 29.992 |
| w25 | 10 | -0.067378 | -4.798 |
| w26 | 10 | -0.205741 | -18.258 |
| w27 | 21 | -0.090203 | 219.613 |
| w28 | 13 | -0.14292 | -3.038 |
| w29 | 16 | 0.093518 | 30.747 |
| w30 | 12 | 0.033121 | -22.799 |
| w31 | 17 | -0.035144 | -16.234 |
| w32 | 21 | 0.128035 | 21.53 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 29 | 0.077441 | 52.756 |
| w25 | 7 | -0.081381 | -5.653 |
| w26 | 26 | 0.075955 | 20.312 |
| w27 | 25 | 0.048396 | 50.388 |
| w28 | 11 | -0.104026 | -13.808 |
| w29 | 14 | -0.052807 | 19.238 |
| w30 | 18 | -0.016915 | -30.432 |
| w31 | 12 | -0.086524 | -26.529 |
| w32 | 16 | 0.079358 | 20.274 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 22 | 0.056091 | -17.358 |
| w27 | 28 | 0.014842 | 5.909 |
| w28 | 21 | 0.059119 | -18.455 |
| w29 | 16 | -0.097713 | 0.382 |
| w30 | 9 | -0.074765 | -26.537 |
| w31 | 26 | 0.0295 | -10.843 |
| w32 | 19 | -0.003829 | 12.083 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 20 | -0.070249 | -25.418 |
| w29 | 23 | 0.100846 | 13.918 |
| w30 | 6 | -0.047345 | -14.558 |
| w31 | 12 | -0.081174 | -6.705 |
| w32 | 23 | 0.047963 | 9.516 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 914 days asked).
- FILUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 19 | 0.078093 | -21.94 |
| w24 | 20 | -0.007916 | 95.547 |
| w25 | 12 | 0.038529 | 21.076 |
| w26 | 23 | 0.026807 | -12.138 |
| w27 | 26 | 0.026664 | 31.286 |
| w28 | 7 | -0.054228 | -18.222 |
| w29 | 19 | -0.031307 | -13.352 |
| w30 | 20 | 0.075697 | -16.97 |
| w31 | 15 | -0.057777 | -19.272 |
| w32 | 14 | -0.087333 | -18.185 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 31 | -0.020498 | 69.422 |
| w25 | 19 | 0.075268 | 50.042 |
| w26 | 13 | 0.050253 | -11.634 |
| w27 | 18 | 0.077713 | 33.411 |
| w28 | 12 | -0.007221 | -25.725 |
| w29 | 17 | 0.029846 | -18.372 |
| w30 | 7 | -0.135261 | -31.19 |
| w31 | 14 | -0.06857 | -29.642 |
| w32 | 22 | -0.022541 | -34.194 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 914 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.192911 | 38.72 |
| w22 | 24 | -0.057877 | 3.989 |
| w23 | 9 | -0.059577 | -11.235 |
| w24 | 18 | -0.000557 | 61.446 |
| w25 | 16 | 0.127605 | 54.777 |
| w26 | 15 | 0.012016 | -10.676 |
| w27 | 26 | 0.038111 | 181.356 |
| w28 | 15 | 0.051665 | -16.819 |
| w29 | 26 | 0.146257 | 6.977 |
| w30 | 13 | -0.050701 | -25.446 |
| w31 | 22 | 0.051049 | -11.411 |
| w32 | 15 | 0.000119 | -28.69 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 914 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 19 | 0.032781 | -5.222 |
| w32 | 23 | 0.104478 | -15.795 |

