# Backtest of 074-01.b1.g2_calm-downtrend-relief-fade_1d

- Plan: `../../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.g2_calm-downtrend-relief-fade_1d.md`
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
| w8 | 11 | 0.149213 | 19.212 |
| w9 | 16 | 0.025804 | 20.106 |
| w10 | 1 | -0.078295 | -5.068 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.081176 | -6.861 |
| w13 | 5 | 0.071484 | 9.851 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | -0.088956 | -12.22 |
| w20 | 1 | -0.012666 | -0.16 |
| w21 | 11 | -0.129584 | -15.867 |
| w22 | 1 | 0.006236 | -0.282 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.069616 | 1.782 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.127829 | -7.538 |
| w31 | 2 | -0.02891 | -2.467 |
| w32 | 6 | -0.061426 | -7.611 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.005756 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 15 | 0.124033 | 21.928 |
| w9 | 17 | 0.19111 | 52.912 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | -0.107657 | -14.09 |
| w13 | 5 | 0.014126 | 0.359 |
| w14 | 2 | 0.002732 | -1.067 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.036788 | -2.715 |
| w19 | 15 | 0.115544 | 17.179 |
| w20 | 3 | 0.138401 | 12.651 |
| w21 | 9 | 0.044887 | -2.311 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.056192 | 2.225 |
| w25 | 2 | 0.005493 | -0.394 |
| w26 | 2 | 0.008942 | 0.264 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.075316 | -9.621 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | -0.039735 | -4.666 |
| w32 | 17 | -0.044827 | -11.036 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.021757 | 1.529 |
| w14 | 4 | -0.056041 | -7.463 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.036713 | 5.638 |
| w21 | 0 | -0.004545 | 0.0 |
| w22 | 0 | 0.011389 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.011238 | -0.924 |
| w26 | 1 | 0.177847 | 11.899 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.038561 | -4.854 |
| w30 | 7 | -0.024915 | -1.131 |
| w31 | 1 | 0.055299 | 3.116 |
| w32 | 11 | 0.023351 | 0.731 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.004865 | -1.698 |
| w15 | 2 | 0.07633 | 3.913 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.05718 | -8.319 |
| w19 | 18 | 0.105415 | 14.909 |
| w20 | 1 | -0.0125 | -0.393 |
| w21 | 5 | 0.049636 | 2.018 |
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
| w8 | 12 | 0.214587 | 39.922 |
| w9 | 7 | 0.064991 | 11.446 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.087478 | 16.729 |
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
| w24 | 7 | -0.020171 | -7.506 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.034227 | 3.518 |
| w32 | 11 | -0.065271 | -11.892 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.016232 | -0.679 |
| w19 | 17 | 0.059924 | 10.059 |
| w20 | 2 | 0.125735 | 9.097 |
| w21 | 20 | -0.049965 | -7.508 |
| w22 | 3 | -0.072646 | -10.256 |
| w23 | 4 | -0.011258 | -1.481 |
| w24 | 4 | 0.023258 | -3.762 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.115183 | 10.36 |
| w27 | 4 | 0.005658 | -8.078 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.055913 | -5.671 |
| w30 | 6 | 0.058362 | 7.64 |
| w31 | 5 | 0.05872 | 4.671 |
| w32 | 13 | -0.026665 | -6.656 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | -0.006358 | -0.213 |
| w20 | 11 | 0.141342 | 21.551 |
| w21 | 5 | -0.049315 | -5.665 |
| w22 | 1 | -0.025166 | -1.623 |
| w23 | 15 | -0.060228 | -10.808 |
| w24 | 9 | -0.035195 | -18.682 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.084132 | -5.672 |
| w27 | 3 | -0.032575 | -6.697 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.010322 | -1.153 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | -0.047971 | -12.119 |
| w32 | 12 | -0.035254 | -10.16 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.013616 | 0.697 |
| w22 | 6 | -0.003941 | -3.072 |
| w23 | 15 | -0.022301 | -2.887 |
| w24 | 6 | -0.024821 | -14.986 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.089832 | 5.937 |
| w27 | 9 | 0.021704 | -11.476 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.0316 | -4.385 |
| w30 | 10 | 0.014804 | 2.588 |
| w31 | 16 | 0.004531 | -7.247 |
| w32 | 6 | -0.020446 | -3.183 |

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
| w30 | 7 | -0.047257 | -4.455 |
| w31 | 4 | -0.03322 | -4.484 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | -0.028362 | -8.845 |
| w24 | 9 | -0.040356 | -24.306 |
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
| w27 | 8 | -0.071449 | -17.475 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.031671 | -2.523 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.038149 | -4.669 |
| w32 | 17 | 0.058536 | 8.415 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.12747 | -6.171 |
| w31 | 8 | -0.084085 | -8.6 |
| w32 | 2 | -0.146401 | -18.97 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 8 | 0.029218 | 3.784 |
| w32 | 16 | 0.019901 | 0.485 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.045548 | -4.12 |
| w13 | 1 | -0.041094 | -3.856 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.016825 | -2.165 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.045816 | -2.262 |
| w21 | 19 | 0.023624 | 7.444 |
| w22 | 15 | 0.118638 | 14.397 |
| w23 | 12 | -0.057012 | -6.922 |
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
| w12 | 12 | -0.059055 | -7.355 |
| w13 | 1 | 0.017783 | 0.707 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.082771 | -6.522 |
| w19 | 8 | 0.026704 | -0.169 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | 0.065757 | 5.897 |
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
| w23 | 10 | 0.118985 | 15.645 |
| w24 | 8 | 0.025656 | -3.914 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.100685 | -10.833 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.031706 | -3.082 |
| w30 | 4 | 0.00713 | 1.785 |
| w31 | 19 | -0.048363 | -7.615 |
| w32 | 13 | 0.117453 | 9.964 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | 0.045583 | -0.343 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.029457 | -1.269 |
| w31 | 8 | -0.08918 | -8.67 |
| w32 | 12 | 0.016379 | -4.567 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | 0.113068 | 4.855 |
| w27 | 6 | -0.088512 | -17.741 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.08826 | -8.707 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.01934 | -0.282 |
| w32 | 2 | -0.099109 | -11.065 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.069059 | -8.911 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | 0.034586 | 3.873 |
| w32 | 9 | 0.146747 | 12.952 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.019476 | -9.983 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.064191 | 3.586 |
| w27 | 8 | -0.031355 | -13.436 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.077316 | -16.76 |
| w30 | 2 | -0.004253 | -1.073 |
| w31 | 3 | 0.172339 | 11.066 |
| w32 | 9 | 0.029399 | 2.83 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.052801 | -24.618 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.067505 | 5.033 |
| w27 | 10 | -0.059984 | -17.153 |
| w28 | 1 | 0.070087 | 3.449 |
| w29 | 7 | -0.029454 | -5.88 |
| w30 | 15 | -0.013683 | -1.015 |
| w31 | 15 | 0.036788 | 5.263 |
| w32 | 19 | 0.039781 | 2.63 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.038809 | -8.787 |
| w22 | 1 | 0.052366 | 2.137 |
| w23 | 7 | 0.120184 | 14.709 |
| w24 | 11 | -0.013164 | -10.658 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.041777 | -3.951 |
| w30 | 8 | 0.045877 | 8.254 |
| w31 | 16 | 0.019479 | 0.689 |
| w32 | 18 | -0.128714 | -21.836 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 3 | -0.041529 | -3.562 |
| w32 | 15 | -0.00832 | -10.809 |

