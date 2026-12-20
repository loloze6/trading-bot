# Backtest of 103-01.g2_wide-cluster-short-lift_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r02_run/plans/103-01.g2_wide-cluster-short-lift_1d.md`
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
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.037685 | 6.249 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | 0.026961 | 0.205 |
| w13 | 14 | -0.116742 | -38.823 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | 0.090447 | 11.679 |
| w19 | 2 | -0.052809 | -3.044 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.093229 | 25.724 |
| w23 | 5 | -0.142268 | -13.286 |
| w24 | 12 | 0.10792 | 26.03 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.064812 | -4.807 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.415209 | 22.396 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.056851 | 0.0 |
| w2 | 0 | 0.030036 | 0.0 |
| w3 | 1 | -0.114557 | -0.012 |
| w4 | 6 | -0.107528 | -5.622 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | 0.046222 | 3.977 |
| w8 | 9 | -0.084657 | -6.588 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.001654 | -1.489 |
| w14 | 6 | 0.06254 | 12.532 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.000687 | -2.661 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.077065 | -13.129 |
| w22 | 6 | 0.182697 | 21.767 |
| w23 | 19 | 0.044925 | 2.531 |
| w24 | 11 | -0.153322 | -13.347 |
| w25 | 21 | 0.063107 | 21.673 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.08041 | 21.214 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.132589 | 22.618 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.097529 | -10.283 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.008495 | -0.792 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.004079 | -0.425 |
| w14 | 4 | 0.314904 | 53.171 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.093322 | 6.41 |
| w18 | 26 | 0.049969 | 1.811 |
| w19 | 4 | -0.050699 | -2.642 |
| w21 | 0 | -0.253158 | 0.0 |
| w22 | 0 | -0.073351 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.083258 | -6.435 |
| w25 | 11 | 0.070733 | 10.947 |
| w26 | 5 | 0.014867 | 1.235 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.179512 | 39.588 |
| w30 | 9 | 0.137352 | 10.899 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.038293 | -3.389 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | -0.072252 | -0.889 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.007275 | -4.81 |
| w13 | 2 | -0.018015 | -1.231 |
| w14 | 6 | -0.003683 | -1.904 |
| w15 | 21 | 0.120813 | 20.998 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.163958 | -25.824 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.068609 | 10.72 |
| w23 | 5 | 0.173213 | 44.545 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.076138 | -12.688 |
| w27 | 11 | 0.007117 | 2.996 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.040844 | 1.32 |
| w30 | 18 | 0.056556 | 1.57 |
| w31 | 3 | -0.073948 | -10.389 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 6 | -0.126424 | -6.407 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.062037 | 5.302 |
| w8 | 12 | 0.028553 | -1.642 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.098103 | -6.684 |
| w11 | 7 | -0.009227 | 2.478 |
| w12 | 9 | -0.038107 | -9.517 |
| w13 | 10 | 0.075146 | 24.89 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 13 | -0.114208 | -17.125 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.018746 | -2.931 |
| w24 | 13 | -0.117488 | -7.522 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.126015 | 13.369 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.179464 | 14.922 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.055348 | -8.366 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.050781 | -3.749 |
| w23 | 5 | -0.229224 | -31.849 |
| w24 | 13 | 0.080114 | 37.568 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.37 | 53.196 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.060766 | 10.654 |
| w30 | 2 | 0.161473 | 8.823 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | 0.156864 | 20.546 |
| w16 | 8 | -0.056805 | 4.325 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.055121 | 4.081 |
| w19 | 18 | 0.026368 | -4.83 |
| w20 | 0 | None | 0.0 |
| w21 | 20 | 0.004747 | -7.862 |
| w22 | 30 | 0.015822 | 4.312 |
| w23 | 2 | 0.007581 | -0.775 |
| w24 | 12 | 0.015493 | 7.412 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.069045 | -9.725 |
| w30 | 13 | -0.014786 | -13.247 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.009587 | -0.888 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | 0.226944 | 47.81 |
| w19 | 9 | -0.113515 | -11.023 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.129016 | -27.278 |
| w22 | 1 | -0.044906 | 1.947 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.02459 | 16.884 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.178906 | 50.815 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.069834 | 8.632 |
| w30 | 9 | 0.020755 | -4.705 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.229897 | -26.264 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | 0.090746 | 9.939 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | -0.051727 | -7.135 |
| w21 | 2 | -0.039844 | 0.35 |
| w22 | 9 | 0.07298 | 9.654 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.236958 | 23.034 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.020525 | 2.256 |
| w31 | 20 | -0.068078 | -3.383 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 8 | -0.092219 | -10.36 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | 0.057428 | -0.016 |
| w23 | 2 | -0.109143 | -1.24 |
| w24 | 9 | -0.020926 | 2.105 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.008962 | -1.062 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.152066 | -12.214 |
| w30 | 13 | -0.068931 | -18.347 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 6 | 0.00703 | 2.104 |
| w24 | 3 | 0.162042 | 24.477 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.067135 | 22.371 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.009024 | 3.064 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.090677 | 5.363 |
| w27 | 13 | 0.021533 | 7.044 |
| w28 | 3 | -0.064945 | -0.81 |
| w29 | 12 | -0.021262 | -3.422 |
| w30 | 15 | 0.083136 | 9.918 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.055707 | 13.13 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.102396 | 20.345 |
| w30 | 8 | 0.121852 | 7.58 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | -0.024937 | -4.795 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.146469 | 17.517 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.009634 | -2.136 |
| w16 | 4 | 0.124876 | 5.421 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | 0.009012 | 17.344 |
| w19 | 23 | 0.008979 | -9.665 |
| w20 | 3 | -0.053065 | 2.73 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | 0.015575 | 1.169 |
| w25 | 4 | -0.035177 | -7.728 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.057099 | -9.015 |
| w30 | 2 | 0.018281 | -0.164 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.022975 | -1.501 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | -0.017467 | -2.248 |
| w11 | 8 | 0.10187 | 15.239 |
| w12 | 3 | -0.114129 | -8.138 |
| w13 | 14 | 0.001889 | 3.748 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | -0.03161 | -7.091 |
| w19 | 13 | -0.104898 | -16.289 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 0 | 0.007184 | 0.0 |
| w22 | 17 | 0.158455 | 28.9 |
| w23 | 28 | 0.024873 | -6.023 |
| w24 | 15 | 0.015728 | 6.011 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | 0.097514 | 20.92 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.18881 | -18.467 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.03935 | 2.747 |
| w23 | 14 | 0.05774 | -4.116 |
| w24 | 17 | -0.115629 | -8.343 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.128491 | 40.121 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.236646 | 39.845 |
| w30 | 4 | -0.342424 | 2.561 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.150589 | 33.683 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.276907 | -37.688 |
| w22 | 19 | 0.069578 | 13.787 |
| w23 | 16 | -0.03304 | -2.246 |
| w24 | 17 | 0.120571 | 27.707 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.106686 | -8.919 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.062657 | 4.305 |
| w30 | 3 | 0.164695 | 9.042 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.448172 | 41.616 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.023898 | 21.123 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.038927 | 9.853 |
| w25 | 2 | 0.068822 | 4.532 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.040673 | 16.549 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.044998 | -3.049 |
| w30 | 7 | 0.040895 | 0.881 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | 0.051885 | 16.833 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 13 | -0.02994 | 1.884 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.064837 | -6.715 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | -0.010974 | -1.913 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 13 | 0.010129 | -12.848 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.141345 | -12.2 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.031385 | 5.375 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.021115 | 7.437 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.020456 | 6.092 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.146654 | -0.759 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.010206 | 2.482 |
| w23 | 8 | -0.095127 | -16.4 |
| w24 | 7 | 0.04718 | 19.771 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.067295 | 10.981 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | 0.024837 | -10.711 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 6 | -0.19257 | -12.595 |
| w32 | 9 | -0.0931 | -9.841 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.0423 | -5.883 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 54.371 |
| w22 | 20 | 0.042547 | 9.663 |
| w23 | 6 | -0.135943 | -14.687 |
| w24 | 20 | -0.040313 | -2.242 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.112537 | 7.869 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.002448 | 3.497 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.067854 | -7.487 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 28 | -0.0539 | -9.407 |
| w30 | 14 | -0.090616 | -10.626 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.079099 | -6.437 |

