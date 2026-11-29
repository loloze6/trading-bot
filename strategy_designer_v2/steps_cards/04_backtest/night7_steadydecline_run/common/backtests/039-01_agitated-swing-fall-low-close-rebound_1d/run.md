# Backtest of 039-01_agitated-swing-fall-low-close-rebound_1d

- Plan: `../../../../../03_test_plan/night7_steadydecline_run/plans/039-01_agitated-swing-fall-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 15 | 0.241375 | 21.195 |
| w2 | 36 | 0.044952 | 2.0 |
| w3 | 2 | 0.035778 | 2.353 |
| w4 | 28 | -0.079146 | -18.465 |
| w5 | 41 | 0.031874 | 38.377 |
| w6 | 33 | -0.120078 | -5.304 |
| w7 | 36 | 0.036715 | 1.393 |
| w8 | 0 | None | 0.0 |
| w9 | 20 | 0.190098 | 19.988 |
| w10 | 15 | 0.005674 | 0.945 |
| w11 | 39 | -0.082747 | -2.308 |
| w12 | 16 | -0.0227 | -5.428 |
| w13 | 20 | 0.250015 | 28.243 |
| w14 | 13 | 0.003116 | 9.217 |
| w15 | 19 | -0.008703 | 8.575 |
| w16 | 33 | 0.093031 | 34.252 |
| w17 | 42 | 0.164759 | 28.465 |
| w18 | 13 | 0.054103 | 5.788 |
| w19 | 13 | -0.054616 | -7.406 |
| w20 | 25 | 0.098022 | 3.073 |
| w21 | 22 | 0.210014 | 21.573 |
| w22 | 11 | 0.113552 | 12.788 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.223462 | 53.349 |
| w25 | 41 | 0.027682 | 11.839 |
| w26 | 38 | 0.089825 | 8.347 |
| w27 | 17 | 0.06962 | 17.15 |
| w28 | 24 | 0.209396 | 29.592 |
| w29 | 2 | -0.04473 | -1.335 |
| w30 | 35 | 0.008116 | -11.539 |
| w31 | 37 | -0.008467 | -20.175 |
| w32 | 19 | -0.006039 | -3.259 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.076328 | 0.0 |
| w3 | 3 | -0.076429 | -3.422 |
| w4 | 36 | 0.006613 | 11.347 |
| w5 | 48 | -0.070267 | 9.521 |
| w6 | 33 | -0.041393 | -2.548 |
| w7 | 24 | -0.093822 | -7.413 |
| w8 | 0 | None | 0.0 |
| w9 | 27 | 0.183957 | 18.135 |
| w10 | 42 | 0.069337 | 25.52 |
| w11 | 30 | 0.150324 | 21.566 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | 0.039133 | -9.322 |
| w14 | 9 | 0.044429 | 4.646 |
| w15 | 26 | 0.074678 | 21.25 |
| w16 | 42 | -0.086427 | -4.605 |
| w17 | 34 | 0.125073 | 18.409 |
| w18 | 21 | -0.051843 | -12.494 |
| w19 | 0 | None | 0.0 |
| w20 | 28 | 0.062358 | 1.596 |
| w21 | 19 | 0.129877 | 18.443 |
| w22 | 10 | 0.118865 | 9.7 |
| w23 | 23 | 0.028045 | -1.679 |
| w24 | 1 | 0.066606 | 2.334 |
| w25 | 33 | 0.140868 | 34.563 |
| w26 | 23 | 0.07889 | 0.97 |
| w27 | 34 | -0.015779 | -1.783 |
| w28 | 45 | 0.006033 | -4.346 |
| w29 | 13 | 0.067685 | 7.197 |
| w30 | 27 | -0.026162 | -9.582 |
| w31 | 18 | 0.085405 | 2.995 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 12 | 0.084108 | 6.252 |
| w13 | 39 | 0.011267 | -12.322 |
| w14 | 7 | 0.047617 | 5.359 |
| w15 | 32 | -0.004414 | 4.479 |
| w16 | 47 | 0.003469 | 34.927 |
| w17 | 28 | 0.124787 | 13.107 |
| w18 | 3 | -0.011968 | -0.893 |
| w19 | 6 | 0.098475 | 5.257 |
| w21 | 0 | 0.123569 | 0.0 |
| w22 | 0 | 0.07944 | 0.0 |
| w23 | 25 | -0.037821 | -0.305 |
| w24 | 16 | -0.027682 | 2.352 |
| w25 | 34 | -0.009917 | -7.414 |
| w26 | 28 | -0.029509 | -2.97 |
| w27 | 33 | -0.047383 | 19.809 |
| w28 | 44 | 0.026905 | -1.059 |
| w29 | 11 | 0.079085 | 8.576 |
| w30 | 12 | -0.001935 | -5.674 |
| w31 | 18 | 0.24473 | 17.889 |
| w32 | 5 | -0.011012 | -1.18 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 39 | 0.068271 | 10.796 |
| w14 | 3 | 0.02767 | 1.034 |
| w15 | 25 | 0.05872 | 3.459 |
| w16 | 45 | 0.056143 | 28.149 |
| w17 | 30 | 0.282646 | 52.69 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.081142 | 3.054 |
| w20 | 48 | 0.039404 | -17.228 |
| w21 | 22 | 0.283074 | 28.827 |
| w22 | 0 | None | 0.0 |
| w23 | 22 | 0.147404 | 34.882 |
| w24 | 29 | 0.162645 | 29.395 |
| w25 | 44 | 0.013577 | 2.823 |
| w26 | 31 | -0.090577 | -22.815 |
| w27 | 22 | 0.003715 | -1.347 |
| w28 | 23 | -0.070031 | -14.313 |
| w29 | 4 | 0.015358 | 0.849 |
| w30 | 22 | 0.096239 | 9.194 |
| w31 | 14 | 0.228358 | 16.114 |
| w32 | 22 | -0.009646 | -13.974 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 20 | -0.084554 | -15.906 |
| w8 | 0 | None | 0.0 |
| w9 | 36 | 0.180483 | 20.717 |
| w10 | 20 | 0.188071 | 16.372 |
| w11 | 19 | 0.044911 | 6.482 |
| w12 | 13 | 0.032505 | 0.663 |
| w13 | 29 | -0.01127 | -13.164 |
| w14 | 15 | 0.061851 | 10.742 |
| w15 | 23 | -0.015287 | -2.351 |
| w16 | 32 | 0.103021 | 47.109 |
| w17 | 36 | 0.062438 | 17.463 |
| w18 | 9 | 0.052783 | 4.733 |
| w19 | 11 | -0.145291 | -15.985 |
| w20 | 46 | 0.053958 | -8.894 |
| w21 | 23 | 0.276306 | 32.526 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | 0.132946 | 25.609 |
| w25 | 37 | -0.101621 | -19.509 |
| w26 | 41 | 0.157787 | 12.143 |
| w27 | 32 | 0.021279 | 9.033 |
| w28 | 45 | 0.122964 | 5.662 |
| w29 | 18 | 0.115068 | 29.502 |
| w30 | 23 | 0.028545 | -3.71 |
| w31 | 20 | -0.080318 | -20.332 |
| w32 | 11 | 0.034704 | 2.88 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 40 | 0.092673 | 44.458 |
| w17 | 26 | 0.080438 | 23.046 |
| w18 | 10 | -0.007106 | -4.717 |
| w19 | 10 | -0.20493 | -19.369 |
| w20 | 32 | 0.045196 | -2.578 |
| w21 | 13 | 0.183948 | 10.402 |
| w22 | 4 | 0.047918 | 3.631 |
| w23 | 20 | 0.032692 | -0.217 |
| w24 | 16 | 0.070908 | 19.497 |
| w25 | 42 | 0.016777 | -12.498 |
| w26 | 33 | 0.054914 | -0.195 |
| w27 | 21 | -0.071727 | -1.122 |
| w28 | 55 | -0.020789 | -13.973 |
| w29 | 12 | 0.128662 | 13.809 |
| w30 | 23 | 0.016054 | -11.682 |
| w31 | 21 | -0.007032 | -7.142 |
| w32 | 19 | 0.005533 | -4.889 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 20 | 0.175993 | 31.087 |
| w19 | 8 | 0.130744 | 6.977 |
| w20 | 19 | -0.013669 | -5.015 |
| w21 | 23 | 0.150038 | 15.293 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | 0.117394 | 17.118 |
| w25 | 41 | -0.127535 | -34.691 |
| w26 | 42 | -0.030458 | -33.632 |
| w27 | 38 | -0.067442 | -10.358 |
| w28 | 48 | -0.031746 | -18.994 |
| w29 | 2 | -0.021024 | -2.171 |
| w30 | 26 | 0.013952 | -9.694 |
| w31 | 14 | -0.070732 | -9.237 |
| w32 | 16 | -0.030104 | -7.769 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 23 | -0.060123 | -14.204 |
| w21 | 19 | -0.022322 | -10.125 |
| w22 | 27 | -0.121626 | -21.775 |
| w23 | 12 | -0.051665 | -14.636 |
| w24 | 17 | 0.072551 | 15.769 |
| w25 | 45 | -0.053109 | -23.674 |
| w26 | 25 | -0.040072 | -15.896 |
| w27 | 24 | 0.019886 | 14.047 |
| w28 | 48 | -0.051751 | -23.025 |
| w29 | 23 | -0.022628 | -6.42 |
| w30 | 1 | 0.013645 | -0.051 |
| w31 | 31 | -0.025683 | -9.147 |
| w32 | 3 | -0.036891 | -3.278 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.078274 | 2.705 |
| w22 | 28 | 0.056647 | 4.94 |
| w23 | 13 | -0.068538 | -7.582 |
| w24 | 14 | 0.006919 | 2.8 |
| w25 | 18 | 0.082444 | 9.332 |
| w26 | 19 | -0.040402 | -3.163 |
| w27 | 32 | -0.064784 | -7.749 |
| w28 | 42 | -0.024365 | -4.277 |
| w29 | 3 | 0.089987 | 4.966 |
| w30 | 12 | 0.250452 | 17.304 |
| w31 | 3 | 0.14834 | 5.34 |
| w32 | 12 | -0.06064 | -5.526 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | -0.073227 | -7.91 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | 0.078919 | 17.004 |
| w25 | 46 | -0.030613 | -20.692 |
| w26 | 39 | -0.066593 | -32.951 |
| w27 | 26 | -0.060391 | -3.275 |
| w28 | 39 | -0.150463 | -29.909 |
| w29 | 20 | -0.002776 | -7.799 |
| w30 | 32 | -0.041046 | -17.177 |
| w31 | 39 | 0.062858 | -1.51 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 37 | -0.003254 | -11.98 |
| w27 | 24 | -0.022007 | 4.179 |
| w28 | 45 | -0.041762 | -20.704 |
| w29 | 5 | -0.041823 | -3.736 |
| w30 | 20 | -0.011885 | -6.639 |
| w31 | 17 | -0.038974 | -6.506 |
| w32 | 4 | 0.165455 | 8.043 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 16 | -0.06248 | -7.601 |
| w28 | 35 | 0.117452 | 4.764 |
| w29 | 11 | -0.122497 | -14.118 |
| w30 | 23 | -0.111746 | -20.949 |
| w31 | 29 | -0.080012 | -10.323 |
| w32 | 22 | -0.01132 | 2.296 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 24 | 0.037211 | -4.295 |
| w31 | 16 | 0.132897 | 10.475 |
| w32 | 10 | -0.097451 | -11.38 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | 0.17813 | 6.118 |
| w11 | 30 | 0.01442 | -5.255 |
| w12 | 22 | 0.089372 | 2.871 |
| w13 | 45 | -0.03088 | 1.946 |
| w14 | 18 | -0.086101 | -9.112 |
| w15 | 27 | 0.023435 | -5.192 |
| w16 | 35 | -0.006922 | 21.949 |
| w17 | 37 | 0.195756 | 38.048 |
| w18 | 27 | -0.002639 | -2.383 |
| w19 | 15 | 0.138642 | 13.241 |
| w20 | 33 | 0.084988 | 2.541 |
| w21 | 9 | 0.192543 | 15.23 |
| w22 | 6 | -0.029172 | -1.816 |
| w23 | 16 | 0.085812 | 7.251 |
| w24 | 10 | 0.110726 | 9.215 |
| w25 | 57 | 0.026844 | -9.986 |
| w26 | 39 | -0.099384 | -11.549 |
| w27 | 38 | -0.047247 | 3.047 |
| w28 | 42 | -0.094037 | -23.392 |
| w29 | 11 | -0.074466 | -7.882 |
| w30 | 38 | -0.117994 | 3.115 |
| w31 | 53 | -0.169058 | -33.043 |
| w32 | 22 | -0.042561 | -0.89 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 30 | 0.018034 | 1.125 |
| w12 | 2 | 0.034824 | 0.55 |
| w13 | 32 | 0.066562 | 0.201 |
| w14 | 5 | 0.112101 | 9.995 |
| w15 | 21 | 0.010765 | 0.802 |
| w16 | 38 | 0.021639 | 25.249 |
| w17 | 35 | 0.206132 | 39.111 |
| w18 | 9 | -0.009508 | -5.673 |
| w19 | 29 | -0.026312 | -11.046 |
| w20 | 28 | 0.008073 | -6.695 |
| w21 | 9 | 0.110186 | 7.704 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.021405 | 0.561 |
| w25 | 48 | 0.208079 | 37.795 |
| w26 | 26 | 0.142428 | 23.274 |
| w27 | 22 | 0.105273 | 16.834 |
| w28 | 23 | 0.032127 | 7.891 |
| w29 | 25 | -0.175811 | -28.928 |
| w30 | 35 | -0.08267 | -7.781 |
| w31 | 23 | 0.018384 | -1.769 |
| w32 | 19 | -0.035668 | -1.899 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.043648 | -3.005 |
| w23 | 1 | 0.066974 | 0.36 |
| w24 | 18 | 0.12932 | 17.603 |
| w25 | 35 | -0.030023 | -19.407 |
| w26 | 45 | 0.137661 | 11.138 |
| w27 | 22 | 0.125504 | 42.709 |
| w28 | 53 | 0.051425 | 4.886 |
| w29 | 1 | 0.052056 | 2.041 |
| w30 | 15 | -0.035579 | -11.393 |
| w31 | 14 | 0.015104 | -3.517 |
| w32 | 18 | 0.115145 | 15.885 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.130378 | 11.314 |
| w24 | 33 | 0.003872 | 11.69 |
| w25 | 40 | -0.044133 | -19.882 |
| w26 | 29 | -0.048929 | -3.59 |
| w27 | 38 | 0.011599 | 19.681 |
| w28 | 45 | 0.043827 | -4.249 |
| w29 | 1 | 0.052219 | 2.463 |
| w30 | 22 | 0.039294 | -3.333 |
| w31 | 19 | 0.086969 | 3.836 |
| w32 | 23 | -0.060801 | -6.911 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 36 | 0.075149 | -3.7 |
| w26 | 29 | 0.030304 | -5.791 |
| w27 | 23 | 0.054297 | 8.308 |
| w28 | 34 | 0.000626 | -13.174 |
| w29 | 14 | -0.104179 | -12.719 |
| w30 | 35 | 0.053656 | -8.728 |
| w31 | 10 | -0.082444 | -8.85 |
| w32 | 22 | -0.083864 | -10.408 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 21 | -0.006166 | 2.988 |
| w28 | 33 | -0.06426 | -20.901 |
| w29 | 7 | -0.083413 | -8.408 |
| w30 | 14 | 0.13246 | 9.184 |
| w31 | 19 | -0.087414 | -16.119 |
| w32 | 13 | 0.002074 | -1.094 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 33 | 0.12457 | 29.841 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.056617 | 7.553 |
| w25 | 44 | -0.098391 | -29.02 |
| w26 | 35 | 0.081541 | -1.539 |
| w27 | 22 | -0.026745 | 0.532 |
| w28 | 32 | 0.02544 | -8.181 |
| w29 | 4 | 0.126424 | 6.653 |
| w30 | 31 | -0.083062 | -14.979 |
| w31 | 29 | 0.078879 | 0.485 |
| w32 | 26 | -0.043886 | -14.477 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.056063 | 12.178 |
| w25 | 50 | -0.066301 | -14.212 |
| w26 | 39 | 0.047824 | -10.885 |
| w27 | 19 | -0.042808 | -3.803 |
| w28 | 32 | -0.091833 | -25.967 |
| w29 | 12 | -0.135302 | -17.318 |
| w30 | 25 | -0.061807 | -21.226 |
| w31 | 17 | 0.179833 | 9.488 |
| w32 | 6 | 0.128706 | 6.475 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 29 | 0.223199 | 22.065 |
| w21 | 24 | 0.009156 | -1.488 |
| w22 | 12 | -0.190266 | -14.468 |
| w23 | 2 | 0.114266 | 4.224 |
| w24 | 14 | 0.048557 | 6.367 |
| w25 | 39 | -0.05667 | -5.95 |
| w26 | 51 | 0.001082 | -14.308 |
| w27 | 28 | -0.115289 | -1.133 |
| w28 | 48 | -0.008762 | -16.227 |
| w29 | 25 | 0.029956 | 7.853 |
| w30 | 16 | 0.052046 | 0.971 |
| w31 | 18 | -0.010769 | -2.431 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 13 | 0.007221 | -5.065 |
| w31 | 37 | -0.014255 | -7.148 |
| w32 | 6 | 0.018699 | 0.149 |

