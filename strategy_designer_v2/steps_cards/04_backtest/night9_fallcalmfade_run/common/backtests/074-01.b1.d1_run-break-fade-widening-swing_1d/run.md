# Backtest of 074-01.b1.d1_run-break-fade-widening-swing_1d

- Plan: `../../../../../03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d1_run-break-fade-widening-swing_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.07913 | -1.548 |
| w2 | 7 | 0.071286 | 1.21 |
| w3 | 1 | -0.194109 | -2.888 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 21 | 0.112083 | 8.699 |
| w8 | 15 | 0.094298 | 9.335 |
| w9 | 20 | 0.261375 | 51.085 |
| w10 | 11 | 0.122116 | 1.666 |
| w11 | 0 | None | 0.0 |
| w12 | 24 | -0.046755 | -3.119 |
| w13 | 17 | 0.12663 | 5.759 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.130543 | 11.486 |
| w18 | 8 | -0.052052 | -4.196 |
| w19 | 15 | -0.067514 | -6.741 |
| w20 | 24 | 0.126515 | 19.767 |
| w21 | 26 | -0.019324 | -1.907 |
| w22 | 1 | 0.01487 | -0.065 |
| w23 | 5 | 0.005357 | 0.355 |
| w24 | 5 | -0.0156 | -3.993 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.027441 | -2.517 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | -0.028209 | -3.95 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.001213 | 0.778 |
| w31 | 18 | 0.060139 | 7.276 |
| w32 | 14 | -0.072467 | -7.343 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | -0.168673 | -5.736 |
| w2 | 7 | -0.015701 | -1.352 |
| w3 | 1 | -0.056642 | -1.001 |
| w4 | 3 | -0.0087 | -3.744 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.055882 | -2.615 |
| w7 | 21 | -0.041642 | -4.856 |
| w8 | 29 | 0.146348 | 22.831 |
| w9 | 26 | 0.250995 | 43.099 |
| w10 | 6 | 0.054677 | 0.214 |
| w11 | 10 | 0.004994 | -0.719 |
| w12 | 32 | -0.019569 | -2.095 |
| w13 | 19 | 0.168801 | 9.171 |
| w14 | 4 | -0.066127 | -2.299 |
| w15 | 6 | -0.014106 | -2.994 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | -0.029566 | -1.622 |
| w18 | 4 | -0.029425 | -1.205 |
| w19 | 27 | -0.010815 | -1.399 |
| w20 | 22 | 0.11957 | 15.272 |
| w21 | 6 | 0.07134 | 2.098 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.035986 | -2.463 |
| w24 | 12 | 0.058432 | 0.053 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.099297 | 9.715 |
| w27 | 1 | -0.023316 | -1.349 |
| w28 | 15 | 0.056657 | 3.258 |
| w29 | 3 | 0.032789 | 0.019 |
| w30 | 18 | -0.075665 | -6.196 |
| w31 | 22 | -0.019566 | -0.46 |
| w32 | 15 | -0.008121 | -2.212 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 162 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 13 | -0.061184 | -6.75 |
| w8 | 26 | 0.091474 | 17.291 |
| w9 | 17 | 0.054867 | 2.406 |
| w10 | 18 | 0.023837 | 0.242 |
| w11 | 14 | -0.048269 | -5.238 |
| w12 | 20 | 0.130479 | 14.014 |
| w13 | 20 | 0.194218 | 10.676 |
| w14 | 4 | 0.036916 | 0.593 |
| w15 | 5 | -0.015483 | -2.701 |
| w16 | 5 | -0.039861 | -3.445 |
| w17 | 17 | 0.011257 | 0.25 |
| w18 | 12 | -0.032334 | -1.307 |
| w19 | 15 | -0.005471 | -0.326 |
| w21 | 12 | 0.016679 | 0.006 |
| w22 | 3 | 0.071712 | 0.887 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.032534 | -0.648 |
| w25 | 13 | 0.029242 | 1.555 |
| w26 | 16 | 0.135935 | 12.795 |
| w27 | 2 | 0.101341 | 4.997 |
| w28 | 11 | 0.042713 | 1.23 |
| w29 | 1 | 0.010489 | 0.029 |
| w30 | 21 | -0.09857 | -8.128 |
| w31 | 18 | -0.012881 | -0.829 |
| w32 | 16 | -0.01821 | -4.303 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 21 | 0.189922 | 20.716 |
| w9 | 26 | 0.040324 | 4.482 |
| w10 | 15 | 0.050433 | -0.819 |
| w11 | 15 | 0.054326 | 0.31 |
| w12 | 20 | -0.134792 | -17.976 |
| w13 | 18 | 0.112463 | 3.753 |
| w14 | 5 | -0.017687 | -2.258 |
| w15 | 6 | -0.010086 | -1.795 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.00854 | -1.353 |
| w18 | 15 | -0.05481 | -4.734 |
| w19 | 24 | 0.053468 | 3.078 |
| w20 | 28 | 0.179618 | 23.234 |
| w21 | 11 | -0.047505 | -4.322 |
| w22 | 4 | 0.017613 | -0.644 |
| w23 | 8 | 0.079696 | 3.435 |
| w24 | 6 | 0.042053 | -0.265 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | 0.15362 | 15.379 |
| w27 | 3 | -0.063468 | -3.093 |
| w28 | 19 | -0.081948 | -10.685 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.043404 | -6.702 |
| w31 | 15 | -0.079625 | -9.419 |
| w32 | 20 | 0.079775 | 9.439 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 9 | -0.123376 | -6.882 |
| w3 | 15 | -0.024095 | 1.793 |
| w4 | 1 | -0.003206 | -0.832 |
| w5 | 3 | 0.064037 | 0.485 |
| w6 | 3 | 0.045996 | 0.613 |
| w7 | 14 | 0.005414 | -1.591 |
| w8 | 20 | 0.214288 | 30.187 |
| w9 | 32 | 0.197991 | 40.673 |
| w10 | 6 | 0.058816 | 1.069 |
| w11 | 11 | 0.010487 | -0.42 |
| w12 | 20 | 0.109646 | 12.803 |
| w13 | 16 | 0.1056 | 5.395 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.083237 | -3.677 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.017775 | -1.498 |
| w18 | 1 | 0.020562 | 0.6 |
| w19 | 18 | -0.075849 | -6.194 |
| w20 | 20 | 0.025309 | 6.648 |
| w21 | 16 | -0.0099 | -0.799 |
| w22 | 1 | 0.011031 | 0.054 |
| w23 | 4 | -0.083694 | -3.643 |
| w24 | 8 | 0.012349 | -3.113 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.093374 | 9.125 |
| w27 | 7 | 0.012621 | -0.677 |
| w28 | 26 | 0.150122 | 21.334 |
| w29 | 2 | 0.023548 | -0.039 |
| w30 | 17 | -0.008968 | 0.766 |
| w31 | 14 | 0.011864 | 2.481 |
| w32 | 12 | -0.05279 | -5.986 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 14 | -0.052217 | -4.388 |
| w12 | 22 | 0.041921 | 3.367 |
| w13 | 17 | 0.184568 | 9.534 |
| w14 | 0 | None | 0.0 |
| w15 | 15 | -0.009195 | -4.786 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.048326 | 0.27 |
| w18 | 20 | 0.089746 | 16.706 |
| w19 | 26 | -0.074688 | -6.364 |
| w20 | 21 | 0.114124 | 12.464 |
| w21 | 25 | -0.046936 | -4.163 |
| w22 | 2 | -0.016982 | -0.415 |
| w23 | 15 | 0.110668 | 10.949 |
| w24 | 9 | 0.043449 | -5.004 |
| w25 | 5 | 0.044185 | 1.996 |
| w26 | 25 | 0.121768 | 13.242 |
| w27 | 4 | -0.051482 | -4.96 |
| w28 | 20 | -0.206527 | -33.093 |
| w29 | 8 | -0.052685 | -5.941 |
| w30 | 19 | -0.107082 | -6.561 |
| w31 | 24 | -0.082244 | -8.495 |
| w32 | 14 | -0.085196 | -8.576 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 17 | 0.025866 | 1.824 |
| w14 | 4 | -0.057106 | -5.164 |
| w15 | 8 | -0.021619 | -3.382 |
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.040233 | -0.331 |
| w18 | 11 | -0.072893 | -13.767 |
| w19 | 13 | 0.073022 | 5.161 |
| w20 | 21 | 0.2002 | 23.532 |
| w21 | 16 | -0.000902 | -1.642 |
| w22 | 11 | 0.097985 | 2.965 |
| w23 | 24 | -0.063728 | -7.458 |
| w24 | 12 | -0.021545 | -12.029 |
| w25 | 8 | -0.028526 | -4.15 |
| w26 | 28 | -0.061809 | -6.776 |
| w27 | 8 | -0.036588 | -6.232 |
| w28 | 19 | 0.03537 | 1.234 |
| w29 | 3 | -0.058573 | -3.241 |
| w30 | 25 | -0.08639 | -6.572 |
| w31 | 19 | -0.071265 | -10.646 |
| w32 | 13 | -0.056102 | -7.327 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.047922 | 2.568 |
| w16 | 1 | 0.056292 | 0.767 |
| w17 | 19 | -0.072527 | -6.541 |
| w18 | 8 | -0.039801 | -6.699 |
| w19 | 28 | 0.023378 | 4.091 |
| w20 | 30 | 0.094112 | 7.504 |
| w21 | 15 | 0.06713 | 3.234 |
| w22 | 14 | -0.144554 | -15.998 |
| w23 | 28 | 0.073047 | 8.887 |
| w24 | 7 | 0.022684 | -5.356 |
| w25 | 4 | 0.009264 | -0.467 |
| w26 | 28 | 0.080322 | 4.057 |
| w27 | 6 | 0.048707 | 0.524 |
| w28 | 23 | -0.050419 | -6.328 |
| w29 | 7 | -0.043003 | -5.731 |
| w30 | 26 | -0.069351 | -5.907 |
| w31 | 22 | -0.009508 | -6.359 |
| w32 | 17 | -0.111534 | -12.518 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | -0.020312 | -2.654 |
| w16 | 0 | None | 0.0 |
| w17 | 17 | -0.147633 | -7.625 |
| w18 | 5 | 0.032554 | 1.61 |
| w19 | 19 | 0.067401 | 4.652 |
| w20 | 6 | -0.056305 | -3.734 |
| w21 | 24 | 0.044735 | 1.757 |
| w22 | 1 | 0.072275 | 0.372 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.048827 | 0.691 |
| w26 | 1 | -0.07441 | -1.613 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.005844 | -1.587 |
| w29 | 0 | None | 0.0 |
| w30 | 19 | 0.023245 | 0.698 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.017096 | -0.145 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 20 | 0.082899 | 3.785 |
| w18 | 6 | -0.099262 | -7.575 |
| w19 | 23 | 0.01395 | -0.152 |
| w20 | 26 | 0.002348 | 0.213 |
| w21 | 26 | -0.088645 | -13.335 |
| w22 | 5 | 0.019186 | -0.59 |
| w23 | 16 | -0.034295 | -6.304 |
| w24 | 12 | -0.026091 | -18.083 |
| w25 | 4 | 0.030328 | 0.577 |
| w26 | 22 | -0.156207 | -16.331 |
| w27 | 8 | -0.02915 | -7.124 |
| w28 | 24 | 0.10804 | 9.102 |
| w29 | 9 | -0.072647 | -6.897 |
| w30 | 18 | -0.093673 | -8.491 |
| w31 | 23 | -0.132651 | -12.804 |
| w32 | 21 | 0.04063 | 0.602 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | 0.076922 | 7.413 |
| w22 | 8 | -0.015571 | -2.675 |
| w23 | 17 | -0.007627 | 0.503 |
| w24 | 11 | -0.035495 | -20.237 |
| w25 | 5 | 0.082412 | 3.748 |
| w26 | 26 | 0.051194 | 3.636 |
| w27 | 3 | -0.070342 | -3.027 |
| w28 | 26 | 0.110711 | 13.744 |
| w29 | 6 | -0.071039 | -4.358 |
| w30 | 17 | -0.077199 | -4.594 |
| w31 | 14 | -0.053081 | -4.045 |
| w32 | 17 | -0.056355 | -5.724 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 17 | 0.006111 | -3.79 |
| w23 | 23 | -0.139284 | -11.297 |
| w24 | 12 | 0.052404 | -6.665 |
| w25 | 1 | -0.034355 | -2.322 |
| w26 | 18 | 0.081692 | 7.047 |
| w27 | 5 | 0.056535 | 1.451 |
| w28 | 27 | -0.032719 | -2.071 |
| w29 | 5 | -0.089092 | -4.325 |
| w30 | 15 | -0.110762 | -12.033 |
| w31 | 17 | -0.0059 | -0.677 |
| w32 | 8 | 0.084292 | 2.816 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 4 | 0.035893 | 1.377 |
| w26 | 25 | 0.015861 | 1.968 |
| w27 | 0 | None | 0.0 |
| w28 | 23 | 0.032469 | 1.534 |
| w29 | 6 | -0.091339 | -6.364 |
| w30 | 21 | -0.058627 | -1.495 |
| w31 | 16 | 0.00221 | 1.482 |
| w32 | 18 | -0.062796 | -6.436 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 8 | 0.06207 | 1.048 |
| w6 | 2 | 0.019466 | 0.045 |
| w7 | 19 | 0.058381 | 3.931 |
| w8 | 22 | 0.032206 | 3.302 |
| w9 | 26 | 0.194689 | 31.068 |
| w10 | 19 | 0.026502 | -1.381 |
| w11 | 9 | 0.07622 | 3.824 |
| w12 | 27 | -0.030043 | -1.975 |
| w13 | 15 | -0.020443 | -5.499 |
| w14 | 1 | -0.015115 | -0.269 |
| w15 | 12 | -0.013448 | -1.39 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.056428 | 2.071 |
| w18 | 1 | -0.028359 | -0.854 |
| w19 | 16 | -0.10919 | -13.978 |
| w20 | 26 | 0.247076 | 23.953 |
| w21 | 25 | 0.083352 | 11.401 |
| w22 | 15 | 0.026828 | -0.565 |
| w23 | 14 | -0.083666 | -7.035 |
| w24 | 9 | -0.043882 | -5.432 |
| w25 | 14 | -0.102248 | -9.254 |
| w26 | 12 | -0.013977 | -5.76 |
| w27 | 4 | -0.099668 | -10.392 |
| w28 | 18 | -0.091153 | -8.21 |
| w29 | 5 | -0.071165 | -6.641 |
| w30 | 0 | None | 0.0 |
| w31 | 18 | -0.141831 | -12.98 |
| w32 | 4 | -0.015341 | -1.206 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | 0.042664 | 0.737 |
| w7 | 24 | 0.111017 | 5.319 |
| w8 | 31 | 0.20007 | 23.296 |
| w9 | 24 | 0.162916 | 25.322 |
| w10 | 12 | 0.067441 | 0.518 |
| w11 | 7 | 0.018473 | 0.012 |
| w12 | 26 | -0.047625 | -4.528 |
| w13 | 18 | 0.0892 | 1.003 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.052634 | -2.571 |
| w18 | 8 | -0.0868 | -6.486 |
| w19 | 13 | 0.079282 | 4.608 |
| w20 | 21 | -0.026678 | -4.714 |
| w21 | 8 | 0.046882 | 1.18 |
| w22 | 6 | -0.248464 | -11.995 |
| w23 | 4 | -0.119791 | -8.812 |
| w24 | 5 | -0.076085 | -5.766 |
| w25 | 14 | -0.022751 | -3.191 |
| w26 | 6 | 0.071607 | 1.729 |
| w27 | 2 | -0.020124 | -2.172 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.182386 | -19.913 |
| w30 | 4 | 0.037869 | 0.028 |
| w31 | 18 | -0.03822 | -3.493 |
| w32 | 10 | 0.072112 | 0.752 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 20 | -0.0098 | -6.423 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | -0.06889 | -4.757 |
| w20 | 14 | -0.117186 | -12.226 |
| w21 | 31 | 0.106781 | 13.742 |
| w22 | 6 | 0.056886 | 1.532 |
| w23 | 20 | 0.138506 | 16.688 |
| w24 | 11 | -0.03654 | -7.625 |
| w25 | 15 | 0.006156 | -2.329 |
| w26 | 29 | 0.193798 | 26.753 |
| w27 | 3 | 0.011328 | -1.546 |
| w28 | 16 | -0.026482 | -4.72 |
| w29 | 5 | -0.049453 | -4.552 |
| w30 | 26 | -0.117404 | -10.489 |
| w31 | 23 | -0.050259 | -4.678 |
| w32 | 7 | -0.049883 | -5.358 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 20 | -0.054314 | -6.617 |
| w19 | 20 | 0.064339 | 6.375 |
| w20 | 17 | -0.018165 | -1.944 |
| w21 | 25 | 0.043078 | 3.69 |
| w22 | 9 | 0.030049 | -0.351 |
| w23 | 11 | -0.030951 | -4.035 |
| w24 | 5 | 0.047609 | 0.065 |
| w25 | 7 | -0.022307 | -1.506 |
| w26 | 11 | 0.042907 | -1.048 |
| w27 | 0 | None | 0.0 |
| w28 | 22 | -0.059446 | -5.005 |
| w29 | 2 | -0.003954 | -0.427 |
| w30 | 21 | -0.024876 | -0.356 |
| w31 | 27 | -0.15 | -15.15 |
| w32 | 18 | 0.103696 | 5.533 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 26 | 0.095546 | 14.875 |
| w21 | 7 | 0.052302 | 1.623 |
| w22 | 3 | -0.032785 | -2.454 |
| w23 | 5 | -0.093103 | -4.551 |
| w24 | 6 | 0.05535 | -2.365 |
| w25 | 7 | 0.039246 | 1.256 |
| w26 | 21 | 0.041923 | 1.229 |
| w27 | 5 | 0.034553 | 0.22 |
| w28 | 29 | -0.026186 | -3.573 |
| w29 | 3 | -0.150904 | -5.459 |
| w30 | 23 | 0.014155 | 5.243 |
| w31 | 23 | -0.046653 | -7.201 |
| w32 | 4 | -0.17302 | -14.901 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | 0.084258 | 3.24 |
| w23 | 18 | 0.05294 | 1.152 |
| w24 | 10 | -0.042981 | -14.493 |
| w25 | 5 | 0.052912 | 2.077 |
| w26 | 21 | 0.033435 | 1.909 |
| w27 | 8 | 0.047387 | 1.102 |
| w28 | 19 | 0.097946 | 8.171 |
| w29 | 7 | -0.23058 | -16.157 |
| w30 | 21 | -0.049367 | -3.349 |
| w31 | 24 | 0.018025 | 1.201 |
| w32 | 7 | -0.031507 | -4.867 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 23 | 0.066235 | 6.146 |
| w29 | 7 | -0.113923 | -7.424 |
| w30 | 20 | -0.014822 | 3.157 |
| w31 | 20 | -0.081816 | -8.085 |
| w32 | 3 | -0.32038 | -17.54 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | -0.116198 | -8.757 |
| w18 | 19 | -0.031993 | -4.246 |
| w19 | 22 | 0.01476 | 1.997 |
| w20 | 26 | 0.07591 | 6.248 |
| w21 | 23 | 0.006205 | -0.087 |
| w22 | 8 | 0.031152 | -1.776 |
| w23 | 21 | -0.002932 | -2.526 |
| w24 | 12 | 0.025003 | -9.144 |
| w25 | 3 | 0.071182 | 1.286 |
| w26 | 30 | 0.122178 | 12.043 |
| w27 | 6 | 0.020252 | 0.431 |
| w28 | 26 | -0.119658 | -11.271 |
| w29 | 6 | -0.086271 | -5.582 |
| w30 | 22 | -0.159667 | -26.388 |
| w31 | 25 | -0.033875 | -5.987 |
| w32 | 19 | -0.079161 | -13.245 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | -0.080898 | -4.953 |
| w19 | 26 | 0.083034 | 7.906 |
| w20 | 27 | 0.091746 | 9.43 |
| w21 | 25 | 0.045902 | 4.245 |
| w22 | 5 | 0.008741 | -1.328 |
| w23 | 17 | -0.039262 | -5.386 |
| w24 | 12 | -0.015122 | -13.967 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | 0.115115 | 11.357 |
| w27 | 5 | -0.011413 | -2.205 |
| w28 | 26 | 0.029819 | 3.386 |
| w29 | 6 | -0.057307 | -3.468 |
| w30 | 29 | 0.01305 | 3.439 |
| w31 | 28 | -0.016736 | -4.272 |
| w32 | 17 | -0.006582 | -3.714 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 26 | 0.108572 | 10.867 |
| w29 | 5 | -0.135589 | -5.87 |
| w30 | 15 | 0.000895 | 0.409 |
| w31 | 16 | -0.043516 | -7.208 |
| w32 | 21 | 0.045275 | 1.757 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 19 | 0.061537 | 2.655 |
| w16 | 1 | 0.016188 | 0.168 |
| w17 | 13 | -0.08806 | -6.95 |
| w18 | 11 | 0.051867 | 4.084 |
| w19 | 20 | -0.033778 | -3.408 |
| w20 | 26 | -0.072972 | -4.97 |
| w21 | 13 | -0.008903 | -4.248 |
| w22 | 9 | -0.079298 | -7.44 |
| w23 | 10 | 0.03616 | 2.911 |
| w24 | 10 | 0.02112 | -1.932 |
| w25 | 5 | -0.01294 | -2.13 |
| w26 | 25 | -0.042197 | -5.693 |
| w27 | 5 | -0.026919 | -4.176 |
| w28 | 26 | -0.046383 | -2.592 |
| w29 | 6 | -0.04416 | -3.023 |
| w30 | 18 | -0.008742 | 2.405 |
| w31 | 19 | -0.059133 | -6.826 |
| w32 | 19 | -0.164364 | -16.54 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 7 | 0.040308 | -0.782 |
| w26 | 11 | 0.078701 | 3.418 |
| w27 | 7 | -0.07777 | -6.785 |
| w28 | 28 | 0.053256 | 5.512 |
| w29 | 3 | -0.072444 | -3.57 |
| w30 | 28 | -0.051518 | -3.777 |
| w31 | 16 | -0.134964 | -14.628 |
| w32 | 14 | -0.075503 | -11.629 |

