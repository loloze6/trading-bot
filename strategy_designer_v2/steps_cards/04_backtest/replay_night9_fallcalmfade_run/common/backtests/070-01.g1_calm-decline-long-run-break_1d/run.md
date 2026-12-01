# Backtest of 070-01.g1_calm-decline-long-run-break_1d

- Plan: `../../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.g1_calm-decline-long-run-break_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 11 | 0.14087 | 18.691 |
| w9 | 16 | 0.024216 | 20.566 |
| w10 | 1 | -0.078295 | -5.068 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.081176 | -6.861 |
| w13 | 5 | 0.066736 | 9.722 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | -0.090213 | -12.473 |
| w20 | 1 | -0.012666 | -0.16 |
| w21 | 11 | -0.131012 | -16.675 |
| w22 | 1 | 0.006236 | -0.477 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.042071 | -1.082 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.127829 | -7.538 |
| w31 | 2 | -0.02891 | -2.467 |
| w32 | 6 | -0.061538 | -7.626 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.007229 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 15 | 0.092777 | 17.897 |
| w9 | 17 | 0.222612 | 63.915 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | -0.107657 | -14.09 |
| w13 | 5 | 0.024098 | 1.643 |
| w14 | 2 | 0.002732 | -1.067 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.021459 | -1.98 |
| w19 | 15 | 0.137017 | 21.983 |
| w20 | 3 | 0.138401 | 12.651 |
| w21 | 9 | 0.044887 | -2.311 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.056192 | 2.225 |
| w25 | 2 | 0.005493 | -0.394 |
| w26 | 2 | 0.058269 | 3.547 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.080664 | -11.067 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | -0.039735 | -4.666 |
| w32 | 17 | -0.065383 | -14.502 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.024331 | 2.244 |
| w14 | 4 | -0.047132 | -7.157 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.038429 | 6.127 |
| w21 | 0 | -0.004545 | 0.0 |
| w22 | 0 | 0.011389 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.011238 | -0.924 |
| w26 | 1 | 0.177847 | 11.899 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.037389 | -4.855 |
| w30 | 7 | -0.014255 | -0.228 |
| w31 | 1 | 0.055299 | 3.116 |
| w32 | 11 | 0.023351 | 0.731 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.004865 | -1.698 |
| w15 | 2 | 0.07633 | 3.913 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.062308 | -9.619 |
| w19 | 18 | 0.105229 | 15.454 |
| w20 | 1 | -0.0125 | -0.393 |
| w21 | 5 | 0.058371 | 2.943 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.037767 | 1.803 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.048802 | -9.703 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.131999 | 17.055 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.201129 | 38.747 |
| w9 | 7 | 0.060685 | 11.11 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.076692 | 15.674 |
| w13 | 4 | 0.042748 | 4.427 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | -0.00473 | -0.438 |
| w20 | 5 | 0.062567 | 10.243 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.014654 | -7.551 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.034227 | 3.518 |
| w32 | 11 | -0.040154 | -9.052 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.016232 | -0.679 |
| w19 | 17 | 0.059924 | 10.059 |
| w20 | 2 | 0.139985 | 11.17 |
| w21 | 21 | -0.046185 | -6.99 |
| w22 | 3 | -0.072646 | -10.256 |
| w23 | 4 | -0.023562 | -2.461 |
| w24 | 4 | 0.024588 | -4.255 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.115183 | 10.36 |
| w27 | 4 | 0.005658 | -8.078 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.055913 | -5.671 |
| w30 | 6 | 0.058362 | 7.64 |
| w31 | 5 | 0.05872 | 4.671 |
| w32 | 13 | -0.023592 | -6.584 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | -0.006358 | -0.213 |
| w20 | 11 | 0.151567 | 24.709 |
| w21 | 5 | -0.049315 | -5.665 |
| w22 | 1 | -0.025166 | -1.623 |
| w23 | 15 | -0.060412 | -10.842 |
| w24 | 9 | -0.035275 | -19.574 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.109426 | -8.197 |
| w27 | 3 | -0.032575 | -6.697 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.010322 | -1.153 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | -0.047971 | -12.119 |
| w32 | 12 | -0.03818 | -10.888 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.013616 | 0.697 |
| w22 | 6 | 0.003341 | -2.714 |
| w23 | 15 | -0.043953 | -6.59 |
| w24 | 6 | -0.024821 | -14.986 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.089832 | 5.937 |
| w27 | 9 | 0.021704 | -11.476 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.0316 | -4.385 |
| w30 | 10 | 0.014804 | 2.588 |
| w31 | 16 | 0.004531 | -7.247 |
| w32 | 6 | -0.015319 | -2.784 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.023595 | -1.797 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.080091 | -7.778 |
| w31 | 4 | -0.037468 | -4.484 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | -0.017357 | -7.939 |
| w24 | 10 | -0.036491 | -25.491 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.044567 | -3.756 |
| w27 | 9 | -0.088034 | -29.21 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.074335 | -12.705 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.031154 | -1.371 |
| w32 | 14 | 0.106955 | 12.821 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 8 | -0.073633 | -17.841 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.029119 | -3.142 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.038149 | -4.669 |
| w32 | 17 | 0.057577 | 8.404 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.12747 | -6.171 |
| w31 | 8 | -0.108738 | -11.242 |
| w32 | 2 | -0.146401 | -18.97 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 8 | -0.037801 | -4.475 |
| w32 | 16 | 0.021923 | 1.032 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.054767 | -5.624 |
| w13 | 1 | -0.041094 | -3.856 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.0062 | -0.416 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.045816 | -2.262 |
| w21 | 19 | 0.006651 | 4.314 |
| w22 | 15 | 0.099663 | 11.579 |
| w23 | 12 | -0.051369 | -6.344 |
| w24 | 5 | -0.055223 | -8.542 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.140975 | 6.613 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 12 | -0.061425 | -7.793 |
| w13 | 1 | 0.017783 | 0.707 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.083803 | -6.828 |
| w19 | 8 | 0.022256 | -0.728 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | 0.063785 | 5.751 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.065001 | -6.328 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 10 | 0.120489 | 16.129 |
| w24 | 8 | 0.028549 | -3.846 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.100685 | -10.833 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.031706 | -3.082 |
| w30 | 4 | 0.00713 | 1.785 |
| w31 | 19 | -0.013939 | -3.26 |
| w32 | 13 | 0.128104 | 12.256 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | 0.046963 | -0.295 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.028614 | -1.206 |
| w31 | 8 | -0.085139 | -8.262 |
| w32 | 12 | 0.016379 | -4.567 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | 0.113068 | 4.855 |
| w27 | 6 | -0.072405 | -17.207 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.117199 | -12.054 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.01934 | -0.282 |
| w32 | 2 | -0.099109 | -11.065 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.082382 | -11.049 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | 0.036965 | 4.269 |
| w32 | 9 | 0.151796 | 14.274 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.019476 | -9.983 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.064191 | 3.586 |
| w27 | 8 | -0.031355 | -13.436 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.077204 | -16.979 |
| w30 | 2 | -0.004253 | -1.073 |
| w31 | 3 | 0.172339 | 11.066 |
| w32 | 9 | 0.033427 | 3.601 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.052801 | -24.618 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.067505 | 5.033 |
| w27 | 10 | -0.059984 | -17.153 |
| w28 | 1 | 0.070087 | 3.449 |
| w29 | 7 | -0.029454 | -5.88 |
| w30 | 15 | 0.000842 | 0.897 |
| w31 | 15 | 0.044381 | 6.815 |
| w32 | 19 | 0.003515 | -4.307 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.038809 | -8.787 |
| w22 | 1 | 0.052366 | 2.137 |
| w23 | 7 | 0.116096 | 15.001 |
| w24 | 11 | -0.017268 | -11.599 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.041777 | -3.951 |
| w30 | 8 | 0.072241 | 13.333 |
| w31 | 16 | 0.01776 | 0.461 |
| w32 | 18 | -0.148823 | -26.387 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 3 | -0.041529 | -3.602 |
| w32 | 15 | -0.05901 | -22.564 |

