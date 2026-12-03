# Backtest of 074-01.b1.d1.d2_depth-graded-run-break-fade_1d

- Plan: `../../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d2_depth-graded-run-break-fade_1d.md`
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
| w7 | 2 | -0.038097 | -1.355 |
| w8 | 16 | 0.112158 | 14.28 |
| w9 | 16 | 0.070309 | 24.756 |
| w10 | 9 | 0.058363 | -1.142 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | -0.041706 | -1.856 |
| w13 | 8 | 0.027579 | 3.593 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.081142 | 4.744 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | -0.098393 | -9.556 |
| w20 | 12 | 0.066217 | 10.736 |
| w21 | 19 | -0.108342 | -11.7 |
| w22 | 1 | 0.006236 | -0.178 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.061964 | 1.167 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.0729 | -1.629 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.053473 | -2.414 |
| w31 | 16 | 0.002329 | 1.416 |
| w32 | 14 | 0.006049 | -1.536 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.006396 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 8 | -0.020363 | -6.577 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 15 | 0.185576 | 25.463 |
| w9 | 18 | 0.227713 | 46.441 |
| w10 | 3 | 0.080358 | 2.169 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | -0.069966 | -7.985 |
| w13 | 8 | 0.005501 | -0.662 |
| w14 | 10 | 0.081925 | 5.082 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.070837 | -5.037 |
| w18 | 3 | -0.036088 | -1.676 |
| w19 | 15 | 0.109436 | 12.433 |
| w20 | 15 | -0.02851 | -0.21 |
| w21 | 9 | 0.05877 | 0.703 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.019924 | -2.673 |
| w25 | 2 | 0.010825 | 0.077 |
| w26 | 5 | 0.137763 | 10.348 |
| w27 | 5 | -0.050453 | -8.828 |
| w28 | 3 | 0.058715 | 3.479 |
| w29 | 8 | -0.008954 | -3.264 |
| w30 | 6 | -0.010845 | -0.32 |
| w31 | 17 | -0.002744 | 0.682 |
| w32 | 17 | -0.017929 | -4.4 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 10 | -0.052197 | -8.967 |
| w10 | 19 | 0.15361 | 13.176 |
| w11 | 8 | 0.004076 | -0.003 |
| w12 | 16 | 0.044899 | 6.508 |
| w13 | 8 | 0.004364 | -0.251 |
| w14 | 11 | 0.017687 | -1.759 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.042623 | 2.065 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.044413 | 4.966 |
| w21 | 0 | -0.004545 | 0.0 |
| w22 | 2 | 0.035604 | 0.575 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.011886 | -0.771 |
| w26 | 9 | 0.162437 | 19.172 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.03817 | -2.5 |
| w30 | 10 | -0.058181 | -3.286 |
| w31 | 17 | 0.027026 | 4.795 |
| w32 | 14 | 0.029432 | 0.837 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 13 | -0.030813 | -7.728 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.029981 | -7.35 |
| w13 | 6 | -0.00618 | -1.518 |
| w14 | 8 | 0.005571 | -3.984 |
| w15 | 2 | 0.070475 | 2.562 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.042668 | 2.459 |
| w18 | 10 | -0.060746 | -5.939 |
| w19 | 18 | 0.093145 | 9.541 |
| w20 | 11 | 0.105347 | 13.925 |
| w21 | 18 | 0.001602 | -3.844 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.050319 | 3.118 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.024504 | -0.82 |
| w27 | 10 | -0.060571 | -11.535 |
| w28 | 5 | -0.04242 | -2.586 |
| w29 | 1 | -0.054669 | -1.279 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.040275 | -3.232 |
| w32 | 20 | 0.104848 | 13.842 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 1 | -0.003206 | -0.949 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.112332 | -3.103 |
| w8 | 12 | 0.239901 | 35.204 |
| w9 | 20 | 0.212668 | 49.989 |
| w10 | 11 | 0.116179 | 3.812 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.135905 | 15.816 |
| w13 | 4 | 0.041163 | 2.127 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | -0.024844 | -1.598 |
| w20 | 15 | 0.146586 | 25.45 |
| w21 | 18 | 0.086071 | 8.75 |
| w22 | 1 | -0.02418 | -0.255 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.005526 | -5.039 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.002217 | -0.048 |
| w27 | 6 | -0.060772 | -11.094 |
| w28 | 9 | 0.138241 | 12.138 |
| w29 | 4 | 0.001066 | -1.266 |
| w30 | 4 | -0.011528 | -0.082 |
| w31 | 19 | -0.024902 | -1.625 |
| w32 | 13 | -0.02812 | -6.253 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | -0.003022 | -0.421 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.008697 | -0.006 |
| w19 | 17 | 0.05373 | 6.517 |
| w20 | 12 | 0.012329 | 4.281 |
| w21 | 20 | -0.046914 | -5.58 |
| w22 | 3 | -0.099774 | -7.056 |
| w23 | 7 | -0.036303 | -2.804 |
| w24 | 7 | 0.020741 | -6.979 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.145614 | 18.429 |
| w27 | 8 | -0.020284 | -11.891 |
| w28 | 2 | 0.002253 | -0.04 |
| w29 | 7 | -0.009465 | -3.076 |
| w30 | 11 | -0.006743 | 1.762 |
| w31 | 17 | -0.042533 | -5.025 |
| w32 | 13 | -0.049796 | -7.122 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.133066 | -4.99 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.005311 | 0.595 |
| w20 | 15 | 0.066155 | 6.937 |
| w21 | 5 | -0.034754 | -2.949 |
| w22 | 1 | -0.025166 | -0.975 |
| w23 | 15 | -0.097545 | -11.251 |
| w24 | 9 | -0.03237 | -14.665 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.042599 | -4.767 |
| w27 | 11 | -0.097648 | -17.033 |
| w28 | 9 | -0.002608 | -1.402 |
| w29 | 13 | 0.026245 | -2.246 |
| w30 | 13 | -0.062421 | -6.107 |
| w31 | 12 | -0.078174 | -11.397 |
| w32 | 12 | 0.007094 | -2.922 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.025776 | -5.211 |
| w18 | 0 | None | 0.0 |
| w19 | 10 | 0.057263 | 8.57 |
| w20 | 13 | -0.012021 | -1.612 |
| w21 | 14 | 0.061379 | 4.827 |
| w22 | 8 | -0.107863 | -12.763 |
| w23 | 15 | -0.01231 | -0.293 |
| w24 | 6 | -0.026781 | -12.542 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.102725 | 8.948 |
| w27 | 9 | 0.009783 | -8.585 |
| w28 | 2 | 0.005929 | 0.181 |
| w29 | 9 | 0.001754 | -3.17 |
| w30 | 10 | 0.041175 | 4.415 |
| w31 | 18 | -0.003939 | -5.8 |
| w32 | 11 | -0.087146 | -8.767 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 13 | 0.092126 | 7.825 |
| w20 | 1 | 0.050104 | 0.691 |
| w21 | 15 | -0.040877 | -7.14 |
| w22 | 1 | -0.023595 | -1.099 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.058383 | -4.132 |
| w31 | 4 | -0.030389 | -3.661 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | 0.058862 | 4.522 |
| w20 | 14 | 0.033221 | 7.648 |
| w21 | 17 | 0.04361 | -0.56 |
| w22 | 1 | 0.128026 | 3.088 |
| w23 | 13 | -0.050443 | -8.608 |
| w24 | 9 | -0.023525 | -17.499 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.144002 | -14.807 |
| w27 | 9 | -0.086085 | -20.478 |
| w28 | 7 | 0.161741 | 12.19 |
| w29 | 15 | -0.031837 | -8.382 |
| w30 | 10 | -0.013184 | -0.916 |
| w31 | 21 | -0.035851 | -4.803 |
| w32 | 17 | 0.107704 | 9.047 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 10 | -0.005011 | 1.176 |
| w24 | 5 | 0.018352 | -6.51 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.019874 | 0.433 |
| w27 | 8 | -0.059499 | -10.183 |
| w28 | 8 | 0.124701 | 11.156 |
| w29 | 10 | 0.026725 | -0.374 |
| w30 | 11 | -0.041253 | -2.474 |
| w31 | 16 | -0.00041 | 0.557 |
| w32 | 17 | 0.056398 | 5.639 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.032549 | -6.427 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.036826 | 0.936 |
| w27 | 8 | -0.029536 | -5.273 |
| w28 | 8 | -0.093907 | -8.288 |
| w29 | 10 | -0.001279 | -1.519 |
| w30 | 7 | -0.023025 | -2.514 |
| w31 | 15 | -0.062076 | -5.776 |
| w32 | 2 | -0.098113 | -8.846 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.023676 | -0.027 |
| w28 | 4 | 0.053217 | 3.07 |
| w29 | 1 | -0.079314 | -1.711 |
| w30 | 12 | 0.014405 | 4.022 |
| w31 | 19 | -0.02282 | -0.707 |
| w32 | 16 | -0.004997 | -2.792 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 16 | 0.086946 | 10.488 |
| w9 | 18 | 0.136029 | 23.048 |
| w10 | 18 | 0.072463 | 3.686 |
| w11 | 4 | 0.071217 | 3.057 |
| w12 | 18 | 0.01622 | 3.367 |
| w13 | 3 | 0.00836 | -0.462 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.037647 | 1.456 |
| w18 | 3 | -0.02389 | -1.635 |
| w19 | 4 | 0.030215 | 1.965 |
| w20 | 11 | 0.121462 | 10.27 |
| w21 | 19 | 0.011886 | 3.923 |
| w22 | 15 | 0.093846 | 7.018 |
| w23 | 13 | -0.033313 | -1.776 |
| w24 | 6 | -0.04848 | -5.481 |
| w25 | 5 | -0.018568 | -1.466 |
| w26 | 6 | 0.064577 | 2.592 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.046529 | 3.715 |
| w29 | 2 | -0.030236 | -1.187 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.118175 | -6.046 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.295236 | 30.82 |
| w9 | 15 | 0.070563 | 12.274 |
| w10 | 7 | 0.022697 | -1.875 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.031167 | -1.838 |
| w13 | 2 | -0.018042 | -0.663 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.033299 | -2.007 |
| w18 | 3 | -0.086071 | -5.187 |
| w19 | 11 | 0.092548 | 5.527 |
| w20 | 6 | -0.008242 | -2.098 |
| w21 | 10 | 0.111539 | 6.963 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.058845 | -5.507 |
| w25 | 8 | -0.10192 | -12.131 |
| w26 | 1 | -0.008578 | -0.433 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.048829 | -1.877 |
| w32 | 6 | 0.054186 | 0.703 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | -0.024573 | -0.759 |
| w20 | 15 | -0.170923 | -19.873 |
| w21 | 20 | 0.082317 | 14.111 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | 0.120085 | 11.166 |
| w24 | 8 | 0.00523 | -4.327 |
| w25 | 2 | -0.03589 | -1.341 |
| w26 | 17 | 0.144801 | 22.501 |
| w27 | 11 | -0.015082 | -14.223 |
| w28 | 1 | -0.028223 | -0.682 |
| w29 | 2 | -0.031706 | -1.547 |
| w30 | 10 | -0.030844 | -1.726 |
| w31 | 19 | -0.035936 | -3.722 |
| w32 | 13 | 0.088977 | 3.381 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 18 | 0.075513 | 7.59 |
| w21 | 11 | 0.035824 | 3.858 |
| w22 | 1 | -0.032077 | -1.322 |
| w23 | 8 | -0.032273 | -3.572 |
| w24 | 5 | 0.044072 | -0.328 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.051721 | -4.976 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.134205 | 6.513 |
| w29 | 1 | -0.006165 | -0.348 |
| w30 | 9 | 0.021035 | 3.257 |
| w31 | 17 | -0.089594 | -8.969 |
| w32 | 16 | 0.070639 | 2.62 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.012228 | -0.918 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.058132 | 3.468 |
| w27 | 9 | -0.070444 | -13.598 |
| w28 | 9 | 0.016138 | 1.862 |
| w29 | 9 | -0.107475 | -10.109 |
| w30 | 12 | 0.053112 | 7.131 |
| w31 | 18 | -0.034706 | -5.673 |
| w32 | 2 | -0.100204 | -6.451 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.079962 | -15.471 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.047471 | 4.113 |
| w27 | 11 | -0.168422 | -27.478 |
| w28 | 3 | 0.050571 | 3.065 |
| w29 | 11 | -0.153825 | -20.045 |
| w30 | 10 | 0.090406 | 8.663 |
| w31 | 16 | 0.01637 | 0.858 |
| w32 | 9 | 0.108977 | 6.703 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 10 | 0.014429 | 4.041 |
| w31 | 20 | -0.057957 | -6.373 |
| w32 | 1 | -0.090776 | -3.932 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 18 | 0.001848 | 1.153 |
| w20 | 13 | 0.07924 | 9.509 |
| w21 | 16 | -0.029386 | -2.945 |
| w22 | 2 | 0.084152 | 2.021 |
| w23 | 13 | -0.009997 | -2.097 |
| w24 | 7 | 0.016044 | -7.576 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.109288 | 11.679 |
| w27 | 8 | -0.050679 | -10.774 |
| w28 | 8 | -0.031807 | -2.887 |
| w29 | 17 | -0.066951 | -11.097 |
| w30 | 13 | -0.120756 | -22.434 |
| w31 | 19 | 0.055551 | 3.453 |
| w32 | 14 | 0.033892 | 1.256 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | -0.10987 | -13.281 |
| w21 | 18 | -0.019345 | -4.115 |
| w22 | 2 | -0.089624 | -7.801 |
| w23 | 5 | -0.137637 | -9.208 |
| w24 | 9 | -0.042068 | -16.987 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.139108 | 11.351 |
| w27 | 10 | -0.084095 | -13.493 |
| w28 | 8 | 0.049973 | 4.787 |
| w29 | 18 | 0.006066 | -3.516 |
| w30 | 15 | -0.030831 | -2.836 |
| w31 | 19 | 0.01156 | 0.438 |
| w32 | 19 | 0.068698 | 6.356 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 10 | -0.011817 | -2.927 |
| w32 | 8 | -0.033972 | -0.959 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.04282 | 3.913 |
| w19 | 15 | 0.065885 | 6.879 |
| w20 | 16 | 0.000852 | 1.429 |
| w21 | 8 | -0.042196 | -7.437 |
| w22 | 1 | 0.052366 | 1.339 |
| w23 | 7 | 0.103912 | 9.199 |
| w24 | 11 | -0.016531 | -9.342 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.106743 | -5.56 |
| w27 | 5 | -0.017844 | -5.399 |
| w28 | 6 | -0.060749 | -3.121 |
| w29 | 11 | -0.00557 | -2.728 |
| w30 | 12 | 0.056062 | 7.973 |
| w31 | 16 | 0.009528 | -0.15 |
| w32 | 17 | -0.15452 | -18.212 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | -0.026119 | -1.285 |
| w28 | 8 | -0.021643 | -1.631 |
| w29 | 2 | -0.042426 | -2.428 |
| w30 | 16 | -0.008935 | -0.202 |
| w31 | 18 | 0.072391 | 3.015 |
| w32 | 15 | 0.019958 | -3.907 |

