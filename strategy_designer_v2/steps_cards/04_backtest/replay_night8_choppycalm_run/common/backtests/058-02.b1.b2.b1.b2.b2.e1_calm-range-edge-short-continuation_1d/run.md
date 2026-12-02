# Backtest of 058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d

- Plan: `../../../../../03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 57 | -0.038319 | 60.554 |
| w4 | 6 | 0.055523 | 7.433 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 50 | 0.053293 | 10.847 |
| w9 | 57 | 0.032856 | 50.946 |
| w10 | 27 | 0.109089 | 39.269 |
| w11 | 9 | 0.143182 | 42.198 |
| w12 | 39 | -0.090523 | -33.097 |
| w13 | 39 | 0.095145 | 72.088 |
| w14 | 42 | 0.031588 | 22.525 |
| w15 | 65 | 0.089583 | 87.656 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 69 | 0.025411 | -2.874 |
| w19 | 73 | -0.008255 | -7.7 |
| w20 | 8 | 0.086576 | 16.146 |
| w21 | 36 | -0.095779 | -14.066 |
| w22 | 67 | -0.00661 | 39.728 |
| w23 | 79 | -0.040879 | -8.064 |
| w24 | 54 | -0.014163 | 28.91 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.054199 | -0.342 |
| w28 | 21 | -0.080169 | -8.05 |
| w29 | 50 | 0.03246 | 8.967 |
| w30 | 70 | -0.012143 | -15.577 |
| w31 | 12 | 0.052797 | 10.325 |
| w32 | 32 | 0.139669 | 22.169 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | -0.191984 | -0.088 |
| w4 | 2 | -0.065897 | -7.264 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.066881 | -8.07 |
| w7 | 10 | -0.03293 | -4.597 |
| w8 | 73 | 0.041916 | 26.444 |
| w9 | 69 | -0.026637 | 11.776 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 58 | 0.039755 | 3.961 |
| w13 | 41 | 0.070683 | 31.104 |
| w14 | 44 | -0.057072 | -5.728 |
| w15 | 1 | 0.191886 | -7.857 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 75 | 0.035948 | 9.489 |
| w19 | 84 | -0.04171 | -12.756 |
| w20 | 14 | 0.053912 | 13.661 |
| w21 | 63 | -0.086439 | -24.378 |
| w22 | 60 | 0.027963 | 5.144 |
| w23 | 32 | -0.020495 | -4.546 |
| w24 | 62 | -0.133035 | -22.951 |
| w25 | 52 | -0.028897 | -15.252 |
| w26 | 19 | 0.116124 | 10.919 |
| w27 | 20 | -0.021617 | -5.069 |
| w28 | 0 | None | 0.0 |
| w29 | 56 | 0.002571 | 2.285 |
| w30 | 30 | -0.189261 | -37.021 |
| w31 | 60 | -0.083111 | -18.46 |
| w32 | 86 | 0.093129 | 27.617 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 30 | 0.052558 | 20.693 |
| w14 | 37 | 0.131112 | 38.756 |
| w15 | 32 | 0.161314 | 109.445 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.046114 | -3.677 |
| w18 | 76 | -0.037925 | -7.018 |
| w19 | 75 | 0.020233 | 13.411 |
| w21 | 0 | -0.048979 | 0.0 |
| w22 | 0 | -0.110057 | 0.0 |
| w23 | 0 | -0.011625 | 0.0 |
| w24 | 32 | 0.051437 | 19.295 |
| w25 | 46 | -0.003486 | -5.895 |
| w26 | 17 | 0.193354 | 54.385 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 44 | 0.039716 | 20.367 |
| w30 | 74 | -0.130569 | -30.597 |
| w31 | 6 | 0.367216 | 42.495 |
| w32 | 63 | 0.111907 | 29.153 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 42 | -0.034662 | -9.456 |
| w15 | 54 | 0.032631 | -1.102 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 77 | -0.061816 | -19.816 |
| w19 | 76 | -0.00949 | -7.409 |
| w20 | 6 | 0.119687 | 14.874 |
| w21 | 17 | -0.008786 | -0.752 |
| w22 | 78 | -0.005274 | -2.876 |
| w23 | 41 | 0.130304 | 35.261 |
| w24 | 32 | -0.181416 | -31.754 |
| w25 | 1 | -0.089002 | -8.814 |
| w26 | 27 | 0.077192 | 5.506 |
| w27 | 34 | -0.016665 | -2.323 |
| w28 | 0 | None | 0.0 |
| w29 | 57 | -0.138026 | -22.642 |
| w30 | 74 | -0.216952 | -51.616 |
| w31 | 9 | 0.126483 | 11.46 |
| w32 | 11 | 0.206367 | 96.891 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 75 | 0.023169 | 29.324 |
| w9 | 24 | -0.0429 | -3.485 |
| w10 | 14 | -0.071549 | -8.347 |
| w11 | 77 | 0.119934 | 43.321 |
| w12 | 79 | -0.041606 | -7.017 |
| w13 | 41 | 0.041297 | 47.546 |
| w14 | 32 | 0.085322 | 50.489 |
| w15 | 9 | 0.023768 | -1.116 |
| w16 | 3 | 0.35106 | 24.066 |
| w17 | 0 | None | 0.0 |
| w18 | 78 | -0.085555 | -20.026 |
| w19 | 81 | 0.026552 | 6.896 |
| w20 | 26 | 0.174938 | 45.379 |
| w21 | 2 | -0.174197 | -12.132 |
| w22 | 51 | -0.060461 | -5.165 |
| w23 | 81 | -0.126817 | -18.79 |
| w24 | 68 | 0.030333 | 21.817 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.107838 | -10.269 |
| w31 | 15 | 0.192543 | 35.637 |
| w32 | 61 | 0.119903 | 43.287 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 73 | -0.18591 | -15.207 |
| w19 | 72 | -0.015622 | -2.294 |
| w20 | 5 | 0.03268 | 4.103 |
| w21 | 72 | -0.122656 | -9.273 |
| w22 | 77 | -0.020513 | 4.59 |
| w23 | 68 | 0.020061 | 13.677 |
| w24 | 59 | 0.171504 | 111.309 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.076256 | 9.372 |
| w27 | 22 | 0.199611 | 39.607 |
| w28 | 0 | None | 0.0 |
| w29 | 49 | 0.071807 | 9.235 |
| w30 | 56 | -0.088479 | -0.872 |
| w31 | 34 | -0.05724 | -6.586 |
| w32 | 63 | 0.141981 | 55.973 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 75 | -0.029697 | 9.688 |
| w20 | 37 | 0.072862 | 12.619 |
| w21 | 80 | -0.041133 | -16.562 |
| w22 | 84 | -0.002483 | -3.345 |
| w23 | 85 | -0.074487 | -1.432 |
| w24 | 51 | 0.020752 | 3.088 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.059397 | 17.173 |
| w27 | 13 | 0.054052 | 7.025 |
| w28 | 0 | None | 0.0 |
| w29 | 54 | -0.102775 | -24.784 |
| w30 | 28 | 0.003115 | 5.822 |
| w31 | 60 | 0.004956 | -4.128 |
| w32 | 67 | 0.01295 | 2.555 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 48 | -0.063573 | -23.916 |
| w22 | 42 | -0.015443 | -5.189 |
| w23 | 69 | -0.098187 | 1.005 |
| w24 | 70 | 0.029289 | 26.754 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.102453 | 13.386 |
| w27 | 51 | 0.041384 | 6.975 |
| w28 | 0 | None | 0.0 |
| w29 | 50 | -0.031442 | -1.296 |
| w30 | 70 | -0.243999 | -5.308 |
| w31 | 63 | 0.027457 | -5.617 |
| w32 | 53 | -0.072729 | -16.508 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 48 | -0.021747 | -1.776 |
| w23 | 36 | 0.062535 | 11.8 |
| w24 | 79 | -0.132264 | 0.478 |
| w25 | 27 | -0.047409 | -7.599 |
| w26 | 30 | 0.191451 | 38.49 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 59 | 0.034614 | 14.773 |
| w30 | 84 | -0.111692 | -25.34 |
| w31 | 74 | 0.073617 | 14.559 |
| w32 | 70 | 0.054667 | 4.796 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 76 | -0.055329 | -7.69 |
| w24 | 73 | 0.106135 | 19.238 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.105105 | 15.438 |
| w27 | 65 | 0.028043 | -1.004 |
| w28 | 0 | None | 0.0 |
| w29 | 57 | -0.037523 | -15.83 |
| w30 | 32 | -0.05158 | -9.229 |
| w31 | 1 | -0.433661 | -6.003 |
| w32 | 59 | 0.065685 | 21.15 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 76 | 0.005392 | 7.896 |
| w28 | 0 | None | 0.0 |
| w29 | 49 | -0.044437 | -16.491 |
| w30 | 27 | 0.121748 | 14.154 |
| w31 | 60 | -0.080285 | -18.811 |
| w32 | 76 | 0.024967 | 13.733 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 31 | -0.115448 | -21.103 |
| w30 | 43 | -0.058044 | -13.678 |
| w31 | 39 | -0.041494 | -10.452 |
| w32 | 24 | 0.029321 | 6.3 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 33 | 0.058679 | 8.025 |
| w32 | 74 | 0.193488 | 52.338 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 51 | 0.004591 | 0.484 |
| w13 | 5 | 0.253146 | 38.436 |
| w14 | 36 | 0.013865 | 15.197 |
| w15 | 8 | -0.020021 | -1.594 |
| w16 | 6 | 0.069243 | 4.828 |
| w17 | 0 | None | 0.0 |
| w18 | 49 | 0.035482 | 11.919 |
| w19 | 43 | 0.114237 | 18.702 |
| w20 | 12 | 0.037331 | 5.766 |
| w21 | 80 | -0.126213 | -20.366 |
| w22 | 85 | -0.097003 | -15.377 |
| w23 | 69 | -0.013191 | 3.254 |
| w24 | 80 | -0.044653 | -19.699 |
| w25 | 5 | 0.066118 | 11.898 |
| w26 | 1 | -0.140975 | 0.295 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 38 | -0.094587 | -23.011 |
| w30 | 19 | 0.057549 | 44.536 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.034257 | 16.756 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 64 | -0.000326 | -1.765 |
| w13 | 35 | 0.046285 | 23.956 |
| w14 | 43 | -0.008235 | 21.824 |
| w15 | 26 | -0.138397 | -18.197 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 63 | -0.131422 | -31.107 |
| w19 | 50 | -0.096476 | -27.965 |
| w20 | 2 | -0.056133 | -3.193 |
| w21 | 63 | -0.110466 | -21.844 |
| w22 | 86 | -0.040631 | -16.727 |
| w23 | 83 | 0.038505 | 3.693 |
| w24 | 88 | -0.171087 | -29.832 |
| w25 | 3 | 0.136541 | 5.119 |
| w26 | 0 | None | 0.0 |
| w27 | 51 | 0.087948 | 21.675 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.234002 | 43.743 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.224618 | -8.735 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 73 | 0.007854 | 11.636 |
| w24 | 70 | -0.069692 | -23.028 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | 0.151476 | 35.984 |
| w28 | 0 | None | 0.0 |
| w29 | 40 | 0.104832 | 19.064 |
| w30 | 44 | -0.211061 | -31.319 |
| w31 | 78 | -0.017969 | -5.316 |
| w32 | 81 | 0.059185 | 13.361 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 80 | -0.090483 | -14.54 |
| w25 | 11 | 0.021855 | 0.472 |
| w26 | 5 | -0.082278 | -5.776 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 49 | -0.048577 | -10.589 |
| w30 | 72 | -0.146542 | -32.184 |
| w31 | 39 | -0.016415 | 4.856 |
| w32 | 55 | 0.149547 | 34.559 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 9 | 0.02115 | 0.861 |
| w27 | 59 | 0.012152 | -4.842 |
| w28 | 0 | None | 0.0 |
| w29 | 55 | -0.114764 | -28.751 |
| w30 | 33 | -0.083221 | -8.952 |
| w31 | 53 | 0.021843 | 7.925 |
| w32 | 37 | 0.035546 | 10.429 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 47 | 0.040658 | 9.692 |
| w30 | 26 | -0.182422 | -24.123 |
| w31 | 67 | -0.050698 | -14.391 |
| w32 | 67 | 0.154674 | 32.668 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 83 | -0.041038 | -18.476 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.054866 | 8.129 |
| w27 | 77 | 0.025742 | 0.68 |
| w28 | 0 | None | 0.0 |
| w29 | 68 | -0.036372 | -13.524 |
| w30 | 24 | -0.048352 | -16.237 |
| w31 | 12 | -0.115822 | -3.493 |
| w32 | 65 | -0.035432 | -14.339 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 60 | 0.056718 | 15.025 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.085249 | 14.489 |
| w27 | 74 | 0.017137 | 1.162 |
| w28 | 3 | -0.141424 | -5.639 |
| w29 | 36 | -0.026466 | -9.778 |
| w30 | 73 | -0.106992 | -2.085 |
| w31 | 60 | -0.104988 | -11.315 |
| w32 | 68 | 0.097434 | 39.391 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 22 | 0.295697 | 37.927 |
| w22 | 48 | 0.031442 | 3.424 |
| w23 | 76 | -0.044821 | -6.993 |
| w24 | 90 | 0.039168 | 4.276 |
| w25 | 3 | 0.152784 | 3.166 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.119386 | 17.743 |
| w28 | 0 | None | 0.0 |
| w29 | 54 | -0.021973 | -7.231 |
| w30 | 46 | -0.129251 | -14.364 |
| w31 | 77 | -0.102724 | -22.297 |
| w32 | 73 | 0.094161 | 38.015 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 11 | 0.078038 | 7.617 |
| w32 | 71 | 0.116792 | 32.267 |

