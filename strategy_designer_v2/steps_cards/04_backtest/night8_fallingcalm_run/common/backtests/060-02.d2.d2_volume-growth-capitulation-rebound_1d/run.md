# Backtest of 060-02.d2.d2_volume-growth-capitulation-rebound_1d

- Plan: `../../../../../03_test_plan/night8_fallingcalm_run/plans/060-02.d2.d2_volume-growth-capitulation-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.040575 | 0.809 |
| w2 | 1 | -0.026533 | -0.147 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 25 | 0.116713 | 19.063 |
| w8 | 3 | 0.018701 | -4.35 |
| w9 | 16 | -0.022761 | -20.756 |
| w10 | 2 | 0.02785 | 0.792 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.194269 | 20.749 |
| w13 | 8 | 0.114739 | 17.988 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | -0.047177 | -17.746 |
| w18 | 11 | 0.077615 | 0.634 |
| w19 | 12 | 0.029282 | 7.31 |
| w20 | 19 | 0.131916 | -3.789 |
| w21 | 24 | 0.096676 | 4.55 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.102643 | 6.453 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.08187 | 3.139 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.151259 | 6.696 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.090714 | -12.702 |
| w31 | 14 | -0.02162 | -24.933 |
| w32 | 16 | 0.080801 | 8.774 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.047156 | 9.425 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 6 | 0.010225 | 0.685 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.143871 | 8.879 |
| w8 | 9 | 0.14235 | 3.275 |
| w9 | 24 | 0.116025 | 1.765 |
| w10 | 4 | -0.022702 | 0.816 |
| w11 | 8 | 0.21786 | 9.029 |
| w12 | 4 | -0.028045 | 1.017 |
| w13 | 9 | 0.106313 | 8.37 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.382226 | 8.396 |
| w18 | 7 | 0.039229 | -4.091 |
| w19 | 5 | -0.106155 | -2.898 |
| w20 | 18 | -0.010981 | -17.054 |
| w21 | 5 | 0.042675 | 0.958 |
| w22 | 4 | 0.06679 | 3.306 |
| w23 | 3 | 0.029156 | 2.03 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.023973 | 7.198 |
| w26 | 13 | 0.074491 | 3.442 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.044005 | -1.492 |
| w29 | 0 | None | 0.0 |
| w30 | 21 | 0.075907 | 3.294 |
| w31 | 16 | -0.052638 | -21.961 |
| w32 | 16 | 0.027401 | -3.5 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 7 | 0.209609 | 12.611 |
| w9 | 16 | -0.053846 | 7.37 |
| w10 | 10 | 0.07023 | 5.794 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.109668 | 10.085 |
| w13 | 7 | 0.071592 | 10.224 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.039852 | 0.79 |
| w16 | 4 | -0.006807 | 2.918 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.029715 | -2.923 |
| w19 | 5 | 0.044862 | -0.602 |
| w21 | 4 | 0.023689 | 0.925 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.012749 | 2.377 |
| w26 | 4 | 0.058855 | 6.345 |
| w27 | 7 | -0.052417 | 2.886 |
| w28 | 2 | 0.048025 | 1.579 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | 0.036979 | -5.92 |
| w31 | 18 | -0.084931 | -28.663 |
| w32 | 18 | 0.014724 | -0.933 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.020506 | 5.396 |
| w9 | 19 | -0.222212 | -55.826 |
| w10 | 9 | -0.069357 | -1.668 |
| w11 | 3 | -0.031873 | -2.011 |
| w12 | 15 | 0.000964 | 9.47 |
| w13 | 5 | 0.108919 | 9.634 |
| w14 | 2 | -0.018598 | -0.061 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.008902 | 2.456 |
| w19 | 3 | 0.017875 | 9.826 |
| w20 | 24 | 0.059686 | -12.847 |
| w21 | 5 | 0.043942 | 0.373 |
| w22 | 0 | None | 0.0 |
| w23 | 17 | 0.00395 | 2.28 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.156321 | 16.207 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | 0.008207 | 0.782 |
| w29 | 2 | 0.142667 | 4.952 |
| w30 | 11 | 0.307666 | 15.602 |
| w31 | 4 | -0.008895 | -1.013 |
| w32 | 11 | -0.173274 | -55.298 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | -0.022942 | 0.0 |
| w3 | 23 | 0.057309 | -16.352 |
| w4 | 0 | None | 0.0 |
| w5 | 2 | 0.000234 | 2.715 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.02614 | 0.533 |
| w8 | 17 | 0.128584 | 3.684 |
| w9 | 23 | -0.009102 | -17.665 |
| w10 | 8 | 0.060581 | 1.51 |
| w11 | 1 | -0.007355 | -3.517 |
| w12 | 10 | 0.110928 | 12.814 |
| w13 | 6 | 0.113511 | 8.383 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.024983 | -0.941 |
| w19 | 11 | 0.073454 | 0.374 |
| w20 | 24 | -0.02014 | -14.382 |
| w21 | 8 | 0.127834 | 17.646 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.02858 | 0.653 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.149176 | 6.645 |
| w27 | 4 | 0.006325 | -4.937 |
| w28 | 10 | 0.015591 | -7.208 |
| w29 | 2 | -0.023917 | 9.18 |
| w30 | 10 | 0.096635 | 3.218 |
| w31 | 12 | -0.018256 | -18.288 |
| w32 | 10 | 0.110212 | 14.855 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 9 | 0.037669 | 2.545 |
| w12 | 6 | 0.04595 | -3.455 |
| w13 | 4 | 0.085476 | 10.612 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.010274 | -12.92 |
| w19 | 14 | 0.054317 | -3.361 |
| w20 | 12 | 0.068349 | 1.015 |
| w21 | 10 | 0.022847 | -12.565 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.054561 | 2.756 |
| w24 | 5 | -0.043184 | 0.749 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.029514 | -2.508 |
| w27 | 2 | 0.004258 | -4.2 |
| w28 | 11 | -0.008968 | -3.092 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.064439 | -7.9 |
| w31 | 17 | 0.317778 | 7.596 |
| w32 | 12 | -0.044108 | -27.79 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 15 | 0.03933 | -15.429 |
| w14 | 3 | 0.069474 | 5.942 |
| w15 | 7 | 0.14228 | 15.947 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.017297 | -0.564 |
| w18 | 8 | 0.021446 | 0.727 |
| w19 | 13 | 0.065627 | -0.274 |
| w20 | 9 | -0.083848 | -7.314 |
| w21 | 9 | 0.081459 | 2.665 |
| w22 | 2 | 0.022052 | 0.594 |
| w23 | 6 | 0.11045 | -0.579 |
| w24 | 12 | -0.043556 | 3.193 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.166261 | -7.185 |
| w27 | 5 | -0.039259 | -3.285 |
| w28 | 13 | 0.03039 | 0.757 |
| w29 | 4 | -0.140642 | -0.79 |
| w30 | 17 | 0.133227 | -8.716 |
| w31 | 17 | -0.015967 | -17.349 |
| w32 | 1 | -0.118429 | -5.849 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.055715 | 5.106 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.103728 | 1.507 |
| w18 | 6 | -0.046032 | -10.182 |
| w19 | 14 | 0.063953 | -0.809 |
| w20 | 19 | 0.048869 | -11.764 |
| w21 | 16 | 0.108991 | -6.642 |
| w22 | 1 | -0.011654 | -0.544 |
| w23 | 18 | -0.061633 | -21.129 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.236696 | 13.462 |
| w27 | 4 | -0.052504 | 1.571 |
| w28 | 10 | 0.008643 | -0.343 |
| w29 | 10 | 0.052242 | 10.764 |
| w30 | 19 | 0.190264 | 6.624 |
| w31 | 10 | -0.011187 | -5.55 |
| w32 | 8 | 0.014445 | -2.857 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.010493 | 0.56 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.047276 | 1.491 |
| w19 | 2 | -0.070237 | -1.107 |
| w20 | 0 | 0.049164 | 0.0 |
| w21 | 5 | 0.10297 | -3.773 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | 0.042241 | 3.68 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | 0.031491 | -5.322 |
| w18 | 1 | -0.05944 | -0.916 |
| w19 | 6 | -0.098644 | -6.243 |
| w20 | 20 | 0.082179 | -7.67 |
| w21 | 9 | 0.057634 | -4.177 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.097581 | 1.4 |
| w24 | 25 | -0.069213 | 4.087 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.023975 | -7.941 |
| w27 | 6 | -0.046207 | 2.263 |
| w28 | 15 | 0.229843 | 8.403 |
| w29 | 6 | 0.062003 | 5.854 |
| w30 | 17 | 0.071938 | -2.4 |
| w31 | 20 | 0.143719 | -1.761 |
| w32 | 19 | 0.002322 | -15.316 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | 0.028816 | -3.43 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.152804 | 9.963 |
| w24 | 8 | -0.066557 | 3.363 |
| w25 | 2 | 0.088611 | 1.324 |
| w26 | 13 | 0.152712 | 7.29 |
| w27 | 4 | 0.06992 | 4.145 |
| w28 | 5 | 0.082889 | 2.678 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.071494 | -8.0 |
| w31 | 8 | -0.122223 | -17.277 |
| w32 | 16 | -0.078329 | -26.384 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.02854 | -0.228 |
| w23 | 14 | 0.095964 | 1.299 |
| w24 | 16 | -0.085004 | 0.905 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.141835 | 3.74 |
| w27 | 7 | 0.018219 | -0.624 |
| w28 | 16 | 0.136726 | 9.639 |
| w29 | 3 | 0.095585 | 8.442 |
| w30 | 18 | 0.076068 | 7.046 |
| w31 | 18 | -0.08561 | -13.111 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 5 | -0.095082 | -9.741 |
| w26 | 16 | 0.096059 | 10.222 |
| w27 | 0 | None | 0.0 |
| w28 | 17 | 0.020255 | -5.977 |
| w29 | 0 | None | 0.0 |
| w30 | 26 | 0.067504 | -11.522 |
| w31 | 16 | -0.067204 | -18.307 |
| w32 | 8 | 0.016496 | -0.87 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 4 | 0.082708 | 11.896 |
| w7 | 2 | 0.043452 | 1.768 |
| w8 | 12 | -0.037524 | -11.273 |
| w9 | 16 | 0.042805 | -12.297 |
| w10 | 6 | 0.013874 | 0.185 |
| w11 | 0 | None | 0.0 |
| w12 | 30 | -0.057337 | -11.973 |
| w13 | 8 | 0.094388 | 20.599 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | 0.141397 | 23.353 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.170491 | 12.141 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.107375 | 2.519 |
| w21 | 16 | 0.076114 | 0.184 |
| w22 | 8 | 0.039219 | 2.956 |
| w23 | 10 | 0.026979 | -5.734 |
| w24 | 1 | -0.07375 | 0.044 |
| w25 | 11 | -0.016391 | -4.928 |
| w26 | 7 | 0.200301 | 17.219 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.125429 | 8.506 |
| w29 | 13 | 0.038296 | 10.4 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.003815 | 0.009 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 21 | 0.188741 | 22.421 |
| w8 | 12 | 0.223929 | 17.402 |
| w9 | 24 | 0.059077 | -9.031 |
| w10 | 2 | 0.087438 | 1.186 |
| w11 | 4 | -0.002641 | 0.662 |
| w12 | 16 | 0.040071 | -4.121 |
| w13 | 6 | 0.089151 | 22.481 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.49283 | 9.107 |
| w18 | 15 | -0.047632 | -10.238 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.197693 | 17.901 |
| w21 | 7 | 0.021937 | 2.032 |
| w22 | 8 | 0.312431 | 10.827 |
| w23 | 6 | 0.026605 | 10.425 |
| w24 | 10 | 0.065648 | 4.71 |
| w25 | 12 | 0.143343 | 32.032 |
| w26 | 4 | -0.049128 | -0.475 |
| w27 | 5 | 0.11204 | 9.051 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.014909 | 0.092 |
| w30 | 3 | 0.028988 | 1.951 |
| w31 | 4 | 0.125008 | 10.791 |
| w32 | 12 | -0.010805 | 21.049 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.050983 | 4.034 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | 0.032839 | 0.211 |
| w20 | 12 | -0.089387 | -13.826 |
| w21 | 16 | 0.028507 | -3.934 |
| w22 | 0 | None | 0.0 |
| w23 | 20 | 0.051859 | -2.5 |
| w24 | 7 | -0.072963 | -1.071 |
| w25 | 6 | 0.203608 | -1.609 |
| w26 | 14 | 0.063683 | 2.338 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.11932 | 16.568 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.085261 | 0.63 |
| w31 | 13 | 0.065349 | -2.946 |
| w32 | 5 | 0.073045 | 33.925 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.118434 | -20.275 |
| w19 | 10 | -0.033098 | -5.906 |
| w20 | 10 | -0.04548 | -5.844 |
| w21 | 8 | -0.03635 | -11.942 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.059044 | 8.399 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.087146 | 16.881 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.056611 | 1.217 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | 0.175829 | 1.057 |
| w31 | 19 | 0.132458 | 8.92 |
| w32 | 7 | 0.00362 | 4.116 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 17 | 0.124492 | -0.61 |
| w21 | 2 | 0.302688 | 10.817 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.080192 | 8.184 |
| w27 | 5 | 0.035451 | 2.117 |
| w28 | 12 | -0.028046 | -7.473 |
| w29 | 2 | 0.178464 | 2.593 |
| w30 | 27 | 0.107491 | -3.264 |
| w31 | 24 | -0.053229 | -13.308 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.056995 | 3.036 |
| w24 | 7 | 0.000624 | 15.564 |
| w25 | 4 | -0.03653 | -3.21 |
| w26 | 16 | -0.00782 | 3.299 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.07109 | -0.922 |
| w29 | 9 | 0.069986 | 7.527 |
| w30 | 2 | 0.082323 | -0.725 |
| w31 | 10 | 0.047103 | 1.518 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 19 | 0.034002 | -5.524 |
| w29 | 4 | 0.006138 | 10.635 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.040628 | -7.972 |
| w32 | 2 | -0.000888 | 3.306 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | -0.03132 | -0.466 |
| w18 | 14 | 0.043045 | -3.451 |
| w19 | 13 | -0.108065 | -17.539 |
| w20 | 10 | -0.091037 | -15.346 |
| w21 | 12 | 0.036947 | -2.912 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.056671 | 2.34 |
| w24 | 16 | -0.022713 | 26.306 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.040689 | -14.538 |
| w27 | 6 | 0.007192 | 0.921 |
| w28 | 5 | 0.026597 | -2.336 |
| w29 | 8 | 0.096298 | 7.514 |
| w30 | 22 | 0.040037 | 40.846 |
| w31 | 15 | -0.007381 | -11.147 |
| w32 | 14 | 0.179911 | 26.973 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 10 | -0.010514 | -3.469 |
| w20 | 12 | 0.036402 | -3.734 |
| w21 | 8 | 0.01202 | -5.113 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.137613 | 3.44 |
| w24 | 12 | -0.048719 | 0.297 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.077136 | 1.134 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.102018 | -0.602 |
| w29 | 5 | 0.013949 | 12.57 |
| w30 | 22 | -0.000393 | -21.503 |
| w31 | 13 | 0.145846 | 7.561 |
| w32 | 9 | 0.020013 | -3.184 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 18 | 0.033323 | -6.078 |
| w29 | 4 | 0.097415 | 4.574 |
| w30 | 8 | 0.328073 | 22.756 |
| w31 | 14 | 0.000637 | 1.514 |
| w32 | 1 | -0.059173 | -2.031 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | 0.00317 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.006243 | 0.987 |
| w19 | 23 | 0.131268 | 15.092 |
| w20 | 14 | 0.115513 | -7.766 |
| w21 | 8 | 0.012271 | 10.312 |
| w22 | 6 | 0.047286 | 3.566 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.000982 | -3.65 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | -0.005246 | -2.641 |
| w29 | 5 | 0.062131 | 1.007 |
| w30 | 9 | 0.06989 | -0.75 |
| w31 | 24 | 0.028529 | -7.614 |
| w32 | 6 | 0.130571 | 8.051 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.112697 | 3.813 |
| w29 | 6 | 0.008435 | -2.121 |
| w30 | 14 | 0.112368 | 0.114 |
| w31 | 2 | -0.003646 | -1.383 |
| w32 | 8 | 0.041971 | 6.887 |

