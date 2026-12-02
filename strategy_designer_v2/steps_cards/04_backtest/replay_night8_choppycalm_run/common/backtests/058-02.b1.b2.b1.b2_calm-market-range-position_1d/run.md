# Backtest of 058-02.b1.b2.b1.b2_calm-market-range-position_1d

- Plan: `../../../../../03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2_calm-market-range-position_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 56 | -0.038319 | 69.607 |
| w4 | 6 | 0.055523 | -8.694 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 50 | 0.053293 | 14.232 |
| w9 | 53 | 0.032856 | 42.231 |
| w10 | 24 | 0.109089 | 39.434 |
| w11 | 9 | 0.143182 | 42.198 |
| w12 | 38 | -0.090523 | -31.311 |
| w13 | 36 | 0.095145 | 74.405 |
| w14 | 35 | 0.031588 | 13.346 |
| w15 | 52 | 0.089583 | 100.28 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 58 | 0.025411 | -1.266 |
| w19 | 71 | -0.008255 | -4.674 |
| w20 | 7 | 0.086576 | 23.751 |
| w21 | 34 | -0.095779 | -31.745 |
| w22 | 62 | -0.00661 | 40.823 |
| w23 | 72 | -0.040879 | -1.889 |
| w24 | 46 | -0.014163 | 39.998 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | -0.054199 | 2.367 |
| w28 | 18 | -0.080169 | -10.554 |
| w29 | 42 | 0.03246 | 0.025 |
| w30 | 62 | -0.012143 | 0.134 |
| w31 | 11 | 0.052797 | 9.691 |
| w32 | 30 | 0.139669 | 10.287 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | -0.191984 | -0.088 |
| w4 | 1 | -0.065897 | -15.412 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.066881 | -4.459 |
| w7 | 5 | -0.03293 | -2.422 |
| w8 | 68 | 0.041916 | 32.189 |
| w9 | 58 | -0.026637 | 3.422 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 50 | 0.039755 | 8.414 |
| w13 | 35 | 0.070683 | 41.227 |
| w14 | 37 | -0.057072 | -7.768 |
| w15 | 1 | 0.191886 | -7.642 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 66 | 0.035948 | 12.383 |
| w19 | 68 | -0.04171 | -28.508 |
| w20 | 13 | 0.053912 | 19.542 |
| w21 | 58 | -0.086439 | -22.445 |
| w22 | 52 | 0.027963 | 11.482 |
| w23 | 33 | -0.020495 | -5.911 |
| w24 | 55 | -0.133035 | -41.933 |
| w25 | 41 | -0.028897 | -10.021 |
| w26 | 18 | 0.116124 | 0.65 |
| w27 | 17 | -0.021617 | -10.797 |
| w28 | 0 | None | 0.0 |
| w29 | 43 | 0.002571 | 15.036 |
| w30 | 28 | -0.189261 | -36.409 |
| w31 | 51 | -0.083111 | -3.553 |
| w32 | 75 | 0.093129 | 2.78 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 22 | 0.052558 | 13.251 |
| w14 | 33 | 0.131112 | 45.294 |
| w15 | 29 | 0.161314 | 146.874 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.046114 | -1.844 |
| w18 | 69 | -0.037925 | -10.022 |
| w19 | 63 | 0.020233 | 1.299 |
| w21 | 0 | -0.048979 | 0.0 |
| w22 | 0 | -0.110057 | 0.0 |
| w23 | 0 | -0.011625 | 0.0 |
| w24 | 29 | 0.051437 | 17.15 |
| w25 | 41 | -0.003486 | 6.439 |
| w26 | 14 | 0.193354 | 42.338 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | 0.039716 | 29.988 |
| w30 | 63 | -0.130569 | -18.083 |
| w31 | 6 | 0.367216 | 37.647 |
| w32 | 53 | 0.111907 | -14.301 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 35 | -0.034662 | -9.067 |
| w15 | 46 | 0.032631 | -31.526 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 68 | -0.061816 | -27.677 |
| w19 | 67 | -0.00949 | -12.725 |
| w20 | 6 | 0.119687 | 17.985 |
| w21 | 14 | -0.008786 | 2.898 |
| w22 | 65 | -0.005274 | -10.698 |
| w23 | 34 | 0.130304 | 79.277 |
| w24 | 27 | -0.181416 | -23.535 |
| w25 | 1 | -0.089002 | -8.336 |
| w26 | 26 | 0.077192 | 5.303 |
| w27 | 26 | -0.016665 | -3.567 |
| w28 | 0 | None | 0.0 |
| w29 | 45 | -0.138026 | -4.152 |
| w30 | 59 | -0.216952 | -43.437 |
| w31 | 7 | 0.126483 | 9.388 |
| w32 | 11 | 0.206367 | 96.891 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 67 | 0.023169 | 26.418 |
| w9 | 17 | -0.0429 | -17.705 |
| w10 | 14 | -0.071549 | -8.84 |
| w11 | 65 | 0.119934 | 45.493 |
| w12 | 76 | -0.041606 | -0.339 |
| w13 | 42 | 0.041297 | 41.348 |
| w14 | 30 | 0.085322 | 46.658 |
| w15 | 4 | 0.023768 | -12.116 |
| w16 | 4 | 0.35106 | 44.395 |
| w17 | 0 | None | 0.0 |
| w18 | 64 | -0.085555 | -14.165 |
| w19 | 73 | 0.026552 | 3.226 |
| w20 | 24 | 0.174938 | 51.056 |
| w21 | 1 | -0.174197 | -31.626 |
| w22 | 44 | -0.060461 | -10.519 |
| w23 | 69 | -0.126817 | -7.848 |
| w24 | 65 | 0.030333 | 28.81 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.107838 | -10.771 |
| w31 | 16 | 0.192543 | 29.094 |
| w32 | 57 | 0.119903 | 40.554 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 63 | -0.18591 | -17.357 |
| w19 | 61 | -0.015622 | -17.459 |
| w20 | 5 | 0.03268 | 12.398 |
| w21 | 56 | -0.122656 | -13.76 |
| w22 | 73 | -0.020513 | 4.445 |
| w23 | 58 | 0.020061 | -2.318 |
| w24 | 56 | 0.171504 | 79.007 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.076256 | 10.964 |
| w27 | 15 | 0.199611 | 62.194 |
| w28 | 0 | None | 0.0 |
| w29 | 40 | 0.071807 | 4.546 |
| w30 | 41 | -0.088479 | -15.28 |
| w31 | 25 | -0.05724 | -0.711 |
| w32 | 57 | 0.141981 | 19.083 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 69 | -0.029697 | 11.439 |
| w20 | 36 | 0.072862 | 17.38 |
| w21 | 69 | -0.041133 | -25.965 |
| w22 | 77 | -0.002483 | 0.513 |
| w23 | 75 | -0.074487 | 5.304 |
| w24 | 44 | 0.020752 | -4.845 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.059397 | 7.648 |
| w27 | 16 | 0.054052 | 0.012 |
| w28 | 0 | None | 0.0 |
| w29 | 45 | -0.102775 | -15.669 |
| w30 | 25 | 0.003115 | -2.7 |
| w31 | 51 | 0.004956 | -4.786 |
| w32 | 62 | 0.01295 | -20.594 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 45 | -0.063573 | -41.748 |
| w22 | 34 | -0.015443 | -8.123 |
| w23 | 64 | -0.098187 | -19.046 |
| w24 | 63 | 0.029289 | 36.345 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.102453 | 15.218 |
| w27 | 53 | 0.041384 | 8.685 |
| w28 | 0 | None | 0.0 |
| w29 | 39 | -0.031442 | 6.969 |
| w30 | 70 | -0.243999 | 11.246 |
| w31 | 56 | 0.027457 | -9.008 |
| w32 | 47 | -0.072729 | -18.283 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 47 | -0.021747 | 9.658 |
| w23 | 33 | 0.062535 | 14.237 |
| w24 | 72 | -0.132264 | -7.269 |
| w25 | 22 | -0.047409 | -15.3 |
| w26 | 30 | 0.191451 | 21.208 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 57 | 0.034614 | 16.39 |
| w30 | 70 | -0.111692 | -30.316 |
| w31 | 72 | 0.073617 | 18.637 |
| w32 | 67 | 0.054667 | 9.783 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 68 | -0.055329 | 5.653 |
| w24 | 65 | 0.106135 | 28.503 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.105105 | 6.144 |
| w27 | 56 | 0.028043 | 23.077 |
| w28 | 0 | None | 0.0 |
| w29 | 42 | -0.037523 | -8.377 |
| w30 | 29 | -0.05158 | -10.321 |
| w31 | 2 | -0.433661 | -6.032 |
| w32 | 58 | 0.065685 | 18.996 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 73 | 0.005392 | -4.555 |
| w28 | 0 | None | 0.0 |
| w29 | 38 | -0.044437 | 2.719 |
| w30 | 25 | 0.121748 | 13.432 |
| w31 | 48 | -0.080285 | 1.761 |
| w32 | 61 | 0.024967 | 4.062 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 25 | -0.115448 | -17.817 |
| w30 | 40 | -0.058044 | -24.344 |
| w31 | 33 | -0.041494 | -7.295 |
| w32 | 20 | 0.029321 | -4.384 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 25 | 0.058679 | 15.076 |
| w32 | 64 | 0.193488 | 11.776 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 40 | 0.004591 | -12.065 |
| w13 | 4 | 0.253146 | 43.864 |
| w14 | 32 | 0.013865 | 15.274 |
| w15 | 7 | -0.020021 | -5.753 |
| w16 | 7 | 0.069243 | 14.899 |
| w17 | 0 | None | 0.0 |
| w18 | 45 | 0.035482 | -7.702 |
| w19 | 41 | 0.114237 | 34.857 |
| w20 | 13 | 0.037331 | 8.542 |
| w21 | 70 | -0.126213 | 3.505 |
| w22 | 63 | -0.097003 | -2.884 |
| w23 | 60 | -0.013191 | 5.922 |
| w24 | 70 | -0.044653 | -14.837 |
| w25 | 6 | 0.066118 | 12.174 |
| w26 | 2 | -0.140975 | 3.164 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.094587 | -19.759 |
| w30 | 17 | 0.057549 | 84.816 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.034257 | 41.419 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 55 | -0.000326 | -2.65 |
| w13 | 34 | 0.046285 | -6.09 |
| w14 | 37 | -0.008235 | 11.963 |
| w15 | 21 | -0.138397 | -11.962 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 58 | -0.131422 | -12.62 |
| w19 | 42 | -0.096476 | -33.334 |
| w20 | 2 | -0.056133 | -2.107 |
| w21 | 57 | -0.110466 | -14.622 |
| w22 | 76 | -0.040631 | 0.834 |
| w23 | 72 | 0.038505 | 10.002 |
| w24 | 78 | -0.171087 | -31.306 |
| w25 | 3 | 0.136541 | 12.445 |
| w26 | 0 | None | 0.0 |
| w27 | 50 | 0.087948 | -0.006 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.234002 | 46.707 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.224618 | 9.364 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 65 | 0.007854 | 23.537 |
| w24 | 62 | -0.069692 | -6.847 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.151476 | 67.774 |
| w28 | 0 | None | 0.0 |
| w29 | 41 | 0.104832 | 40.317 |
| w30 | 37 | -0.211061 | -27.856 |
| w31 | 63 | -0.017969 | -15.681 |
| w32 | 66 | 0.059185 | 17.516 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 71 | -0.090483 | -46.46 |
| w25 | 10 | 0.021855 | 16.873 |
| w26 | 3 | -0.082278 | -10.164 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 39 | -0.048577 | -6.85 |
| w30 | 59 | -0.146542 | -19.908 |
| w31 | 34 | -0.016415 | 3.288 |
| w32 | 42 | 0.149547 | -5.41 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 10 | 0.02115 | -0.609 |
| w27 | 56 | 0.012152 | -10.418 |
| w28 | 0 | None | 0.0 |
| w29 | 40 | -0.114764 | -12.541 |
| w30 | 28 | -0.083221 | -13.565 |
| w31 | 44 | 0.021843 | 11.464 |
| w32 | 33 | 0.035546 | 15.868 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 40 | 0.040658 | -9.154 |
| w30 | 24 | -0.182422 | -17.615 |
| w31 | 52 | -0.050698 | -33.557 |
| w32 | 63 | 0.154674 | 11.532 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 76 | -0.041038 | -44.161 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.054866 | 6.594 |
| w27 | 68 | 0.025742 | -14.107 |
| w28 | 0 | None | 0.0 |
| w29 | 54 | -0.036372 | -8.695 |
| w30 | 24 | -0.048352 | -3.977 |
| w31 | 10 | -0.115822 | -0.211 |
| w32 | 56 | -0.035432 | -9.334 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 50 | 0.056718 | 9.482 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.085249 | 7.913 |
| w27 | 64 | 0.017137 | 2.579 |
| w28 | 4 | -0.141424 | -7.262 |
| w29 | 29 | -0.026466 | -2.019 |
| w30 | 59 | -0.106992 | 9.483 |
| w31 | 53 | -0.104988 | -11.511 |
| w32 | 57 | 0.097434 | 14.201 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 17 | 0.295697 | -21.845 |
| w22 | 42 | 0.031442 | 9.024 |
| w23 | 64 | -0.044821 | 0.862 |
| w24 | 74 | 0.039168 | -1.104 |
| w25 | 3 | 0.152784 | 4.784 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.119386 | 12.893 |
| w28 | 0 | None | 0.0 |
| w29 | 45 | -0.021973 | 2.981 |
| w30 | 45 | -0.129251 | -1.515 |
| w31 | 66 | -0.102724 | -23.739 |
| w32 | 73 | 0.094161 | 24.651 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 11 | 0.078038 | 8.635 |
| w32 | 66 | 0.116792 | 40.327 |

