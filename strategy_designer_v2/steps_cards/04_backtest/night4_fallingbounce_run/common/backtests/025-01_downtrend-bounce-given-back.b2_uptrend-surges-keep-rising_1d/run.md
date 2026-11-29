# Backtest of 025-01_downtrend-bounce-given-back.b2_uptrend-surges-keep-rising_1d

- Plan: `../../../../../03_test_plan/night4_fallingbounce_run/plans/025-01_downtrend-bounce-given-back.b2_uptrend-surges-keep-rising_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 22 | -0.053053 | 0.017 |
| w2 | 22 | 0.191037 | 60.799 |
| w3 | 24 | 0.14267 | 50.933 |
| w4 | 36 | -0.068585 | -15.287 |
| w5 | 35 | 0.002465 | 70.171 |
| w6 | 40 | 0.059147 | 107.184 |
| w7 | 14 | -0.064441 | 1.008 |
| w8 | 2 | -0.007622 | -3.671 |
| w9 | 10 | 0.016452 | -13.479 |
| w10 | 25 | -0.030243 | 23.963 |
| w11 | 27 | -0.013464 | 72.022 |
| w12 | 5 | 0.054214 | -3.551 |
| w13 | 16 | -0.081824 | -18.092 |
| w14 | 22 | -0.082943 | 7.889 |
| w15 | 39 | -0.017349 | 131.938 |
| w16 | 36 | 0.073528 | 23.069 |
| w17 | 11 | -0.016477 | -12.025 |
| w18 | 29 | 0.055395 | 7.6 |
| w19 | 1 | -0.073633 | -2.726 |
| w20 | 2 | -0.179294 | -33.487 |
| w21 | 1 | -0.310228 | -2.04 |
| w22 | 32 | 0.036661 | 39.533 |
| w23 | 29 | -0.153125 | -31.311 |
| w24 | 21 | 0.001072 | 10.35 |
| w25 | 27 | 0.018481 | 46.029 |
| w26 | 17 | -0.05553 | -6.111 |
| w27 | 29 | 0.147667 | 45.84 |
| w28 | 16 | -0.137076 | -14.043 |
| w29 | 30 | -0.01925 | 17.436 |
| w30 | 11 | 0.094653 | 17.515 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.09997 | -14.681 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 16 | -0.094137 | -1.017 |
| w2 | 26 | -0.037183 | -23.8 |
| w3 | 20 | -0.099087 | -20.275 |
| w4 | 28 | -0.092254 | -15.833 |
| w5 | 33 | -0.04321 | 45.879 |
| w6 | 26 | 0.072835 | 120.582 |
| w7 | 14 | -0.174156 | -16.914 |
| w8 | 3 | 0.119938 | -0.483 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | -0.00767 | 10.46 |
| w11 | 27 | 0.069882 | 17.075 |
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.077847 | -19.651 |
| w14 | 20 | -0.037976 | 33.9 |
| w15 | 38 | 0.054477 | 50.353 |
| w16 | 35 | 0.010567 | 67.419 |
| w17 | 8 | -0.048702 | 0.615 |
| w18 | 25 | 0.043389 | -18.053 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 23 | 0.108964 | -15.36 |
| w22 | 31 | -0.08454 | -7.101 |
| w23 | 10 | -0.048109 | -26.6 |
| w24 | 15 | -0.111564 | -18.984 |
| w25 | 27 | -0.045474 | -13.503 |
| w26 | 8 | -0.022303 | 1.795 |
| w27 | 24 | -0.066806 | 36.669 |
| w28 | 18 | 0.058134 | -18.168 |
| w29 | 26 | 0.051327 | 1.78 |
| w30 | 12 | -0.215695 | -29.39 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.111131 | -9.292 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 182 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 13 | -0.041004 | -11.278 |
| w8 | 0 | -0.047406 | 0.0 |
| w9 | 11 | 0.074212 | -6.869 |
| w10 | 3 | -0.08626 | -4.205 |
| w11 | 19 | 0.090919 | 4.303 |
| w12 | 3 | -0.139569 | -7.335 |
| w13 | 8 | 0.08371 | -3.371 |
| w14 | 17 | 0.12789 | 41.381 |
| w15 | 20 | 0.133127 | 80.974 |
| w16 | 25 | 0.221986 | 105.966 |
| w17 | 18 | -0.067794 | -14.792 |
| w18 | 19 | -0.01245 | -4.339 |
| w19 | 4 | -0.06215 | -11.787 |
| w21 | 19 | -0.015816 | -6.044 |
| w22 | 17 | -0.256241 | 7.707 |
| w23 | 20 | -0.067602 | 8.171 |
| w24 | 20 | -0.028069 | -5.914 |
| w25 | 13 | -0.170723 | -39.358 |
| w26 | 14 | -0.008455 | 8.369 |
| w27 | 21 | 0.269736 | 157.494 |
| w28 | 18 | -0.076621 | -15.189 |
| w29 | 18 | 0.180127 | 47.442 |
| w30 | 11 | -0.018404 | 0.8 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.059512 | -17.015 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 11 | 0.103513 | -7.473 |
| w9 | 1 | -0.014692 | -11.914 |
| w10 | 14 | 0.118906 | 27.737 |
| w11 | 27 | -0.005414 | 0.023 |
| w12 | 0 | None | 0.0 |
| w13 | 19 | -0.123282 | 10.822 |
| w14 | 19 | -0.099485 | 14.378 |
| w15 | 19 | -0.158018 | -35.834 |
| w16 | 29 | 0.141272 | 71.257 |
| w17 | 9 | -0.069542 | -16.672 |
| w18 | 19 | 0.107932 | -13.499 |
| w19 | 2 | -0.035707 | -1.226 |
| w20 | 1 | -0.113363 | -26.816 |
| w21 | 6 | 0.050106 | -4.442 |
| w22 | 16 | 0.077883 | 21.197 |
| w23 | 16 | -0.049238 | 62.889 |
| w24 | 24 | -0.107353 | 1.695 |
| w25 | 21 | 0.112321 | 77.967 |
| w26 | 11 | 0.001129 | -15.303 |
| w27 | 13 | 0.058381 | 24.226 |
| w28 | 9 | -0.099005 | -16.77 |
| w29 | 35 | -0.241887 | -2.597 |
| w30 | 20 | -0.075219 | -27.791 |
| w31 | 16 | -0.040218 | -26.318 |
| w32 | 0 | -0.0628 | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 28 | 0.004013 | -2.521 |
| w3 | 8 | -0.083301 | -1.369 |
| w4 | 24 | 0.212708 | 270.089 |
| w5 | 30 | 0.065002 | 86.741 |
| w6 | 30 | 0.188427 | 100.799 |
| w7 | 20 | -0.043469 | -2.166 |
| w8 | 5 | -0.020377 | -0.141 |
| w9 | 0 | None | 0.0 |
| w10 | 14 | -0.17414 | 7.265 |
| w11 | 30 | -0.022186 | 29.379 |
| w12 | 0 | 0.015259 | 0.0 |
| w13 | 17 | -0.079887 | 4.895 |
| w14 | 24 | -0.013714 | 70.781 |
| w15 | 39 | 0.059938 | 5.328 |
| w16 | 35 | 0.051216 | 88.948 |
| w17 | 24 | -0.129167 | -21.273 |
| w18 | 27 | -0.009869 | 20.423 |
| w19 | 5 | -0.095303 | -5.641 |
| w20 | 4 | -0.07499 | -28.316 |
| w21 | 10 | -0.018793 | -5.956 |
| w22 | 35 | 0.135825 | 45.786 |
| w23 | 15 | -0.115511 | -17.409 |
| w24 | 18 | -0.134868 | -3.292 |
| w25 | 29 | -0.017884 | 30.869 |
| w26 | 14 | -0.008482 | 14.95 |
| w27 | 17 | 0.012197 | 21.754 |
| w28 | 10 | -0.014858 | -22.941 |
| w29 | 32 | 0.056913 | 54.548 |
| w30 | 10 | 0.038508 | -18.459 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.024751 | -6.14 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 19 | -0.018554 | 11.279 |
| w12 | 0 | None | 0.0 |
| w13 | 19 | 0.028374 | 4.156 |
| w14 | 26 | -0.042949 | 49.448 |
| w15 | 18 | 0.152102 | 35.201 |
| w16 | 35 | 0.086795 | 81.603 |
| w17 | 22 | 0.027278 | 82.905 |
| w18 | 12 | -0.007709 | -13.402 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.024178 | 0.977 |
| w21 | 2 | -0.14506 | -0.925 |
| w22 | 22 | -0.030966 | 16.311 |
| w23 | 9 | -0.044069 | -26.051 |
| w24 | 16 | 0.13086 | 100.101 |
| w25 | 27 | -0.023622 | 0.281 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.317313 | 86.919 |
| w28 | 13 | 0.066408 | 4.308 |
| w29 | 18 | 0.091047 | 48.936 |
| w30 | 10 | 0.042034 | -15.488 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.029699 | -4.703 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | 0.008525 | -10.165 |
| w14 | 19 | 0.202703 | 94.181 |
| w15 | 23 | 0.020911 | 28.732 |
| w16 | 29 | -0.047786 | 51.514 |
| w17 | 11 | 0.037941 | -3.092 |
| w18 | 18 | -0.007852 | 2.651 |
| w19 | 15 | -0.097552 | -5.532 |
| w20 | 9 | 0.106209 | -5.144 |
| w21 | 24 | 0.07104 | -37.248 |
| w22 | 21 | -0.064217 | -14.369 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.132189 | 3.827 |
| w25 | 24 | 0.004059 | 21.34 |
| w26 | 2 | -0.028712 | -7.399 |
| w27 | 15 | 0.053563 | 32.078 |
| w28 | 10 | -0.069527 | -28.913 |
| w29 | 20 | 0.115674 | -4.727 |
| w30 | 6 | -0.05109 | -21.027 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.038413 | -10.458 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | -0.027005 | -10.948 |
| w16 | 27 | 0.002317 | 103.841 |
| w17 | 9 | 0.06865 | -3.167 |
| w18 | 25 | -0.069554 | 6.934 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.051437 | -21.245 |
| w22 | 10 | -0.166536 | -21.432 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.035321 | 37.7 |
| w25 | 28 | 0.110203 | 16.186 |
| w26 | 3 | -0.030245 | -2.795 |
| w27 | 19 | 0.138942 | 153.71 |
| w28 | 12 | 0.134705 | -0.441 |
| w29 | 17 | 0.063907 | 32.484 |
| w30 | 10 | -0.00656 | -22.805 |
| w31 | 2 | 0.086768 | -3.066 |
| w32 | 14 | 0.056719 | -12.389 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 29 | -0.083533 | 100.853 |
| w17 | 15 | -0.025624 | -20.342 |
| w18 | 25 | -0.001053 | 2.08 |
| w19 | 2 | -0.168136 | -15.583 |
| w20 | 18 | -0.132454 | 4.376 |
| w21 | 1 | -0.103724 | -0.83 |
| w22 | 29 | -0.099411 | -3.872 |
| w23 | 27 | -0.013944 | -29.714 |
| w24 | 39 | -0.015791 | 44.72 |
| w25 | 25 | 0.082752 | 36.91 |
| w26 | 24 | 0.114942 | 59.95 |
| w27 | 23 | 0.211195 | 147.123 |
| w28 | 26 | -0.130202 | -10.937 |
| w29 | 42 | -0.141057 | 11.199 |
| w30 | 14 | -0.026123 | -10.179 |
| w31 | 26 | -0.104222 | -2.949 |
| w32 | 27 | 0.048222 | -0.401 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.052051 | 1.744 |
| w18 | 23 | -0.038048 | -15.359 |
| w19 | 0 | 0.053285 | 0.0 |
| w20 | 1 | -0.042132 | -2.66 |
| w21 | 0 | -0.090444 | 0.0 |
| w22 | 19 | -0.218951 | -13.467 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.013087 | 15.795 |
| w25 | 28 | 0.088372 | 16.581 |
| w26 | 3 | 0.113718 | 1.415 |
| w27 | 11 | 0.238151 | 36.311 |
| w28 | 12 | 0.007339 | -28.956 |
| w29 | 10 | 0.143649 | 2.835 |
| w30 | 7 | -0.006421 | -31.836 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.083844 | -6.737 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.05225 | -6.551 |
| w22 | 30 | -0.227573 | -12.096 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.143752 | 158.342 |
| w25 | 29 | 0.035408 | 5.284 |
| w26 | 5 | 0.055172 | -5.029 |
| w27 | 26 | 0.113985 | 28.317 |
| w28 | 11 | 0.068433 | -10.991 |
| w29 | 22 | -0.06 | -7.346 |
| w30 | 12 | 0.054362 | 0.543 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.031017 | -5.684 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 17 | -0.124351 | -9.537 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.020967 | 78.495 |
| w25 | 26 | -0.16453 | 45.294 |
| w26 | 10 | -0.024795 | -1.834 |
| w27 | 18 | -0.04039 | 34.671 |
| w28 | 8 | 0.019144 | -2.545 |
| w29 | 16 | -0.089814 | -25.452 |
| w30 | 14 | 0.140874 | 9.08 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | 0.119433 | 63.519 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 28 | 0.06395 | 16.414 |
| w26 | 1 | -0.083025 | -4.911 |
| w27 | 35 | 0.05452 | 80.611 |
| w28 | 15 | -0.02145 | -27.746 |
| w29 | 23 | 0.076829 | -3.589 |
| w30 | 12 | 0.049088 | -5.341 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.269722 | 28.848 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 25 | 0.108806 | 58.543 |
| w6 | 29 | -0.034834 | 44.795 |
| w7 | 14 | 0.0486 | -10.753 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.103764 | 35.291 |
| w11 | 26 | -0.040242 | 6.569 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | 0.050236 | 24.752 |
| w14 | 21 | 0.005895 | 24.576 |
| w15 | 18 | 0.066342 | -19.66 |
| w16 | 36 | 0.097898 | 90.352 |
| w17 | 11 | -0.15364 | -15.169 |
| w18 | 25 | 0.140511 | 0.383 |
| w19 | 11 | -0.02111 | -7.365 |
| w20 | 3 | -0.072559 | -15.104 |
| w21 | 2 | -0.145285 | -9.222 |
| w22 | 6 | -0.124982 | 1.004 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.12403 | -13.343 |
| w25 | 6 | -0.040237 | -1.931 |
| w26 | 18 | 0.111403 | 66.087 |
| w27 | 33 | 0.026235 | 71.983 |
| w28 | 5 | 0.053465 | -9.163 |
| w29 | 22 | 0.150585 | 13.877 |
| w30 | 33 | 0.1053 | 191.972 |
| w31 | 8 | -0.042105 | -17.759 |
| w32 | 26 | 0.036164 | 25.335 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 27 | -0.180324 | 34.473 |
| w7 | 17 | 0.037922 | -15.017 |
| w8 | 0 | -0.020816 | 0.0 |
| w9 | 3 | 0.035131 | -5.251 |
| w10 | 13 | 0.092265 | 36.643 |
| w11 | 28 | -0.075462 | 1.171 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | -0.090999 | -6.188 |
| w14 | 25 | -0.198932 | 12.041 |
| w15 | 37 | -0.16335 | 7.77 |
| w16 | 27 | -0.12542 | 57.961 |
| w17 | 17 | -0.030611 | -7.088 |
| w18 | 19 | -0.048732 | -12.18 |
| w19 | 7 | -0.099227 | -0.281 |
| w20 | 7 | -0.218438 | -32.497 |
| w21 | 12 | -0.056932 | -0.164 |
| w22 | 24 | -0.003635 | 6.475 |
| w23 | 18 | -0.099728 | -28.236 |
| w24 | 25 | 0.009825 | -9.239 |
| w25 | 5 | -0.092986 | -26.747 |
| w26 | 31 | 0.042693 | -6.216 |
| w27 | 20 | -0.124158 | 9.722 |
| w28 | 32 | 0.00497 | 27.692 |
| w29 | 25 | 0.038578 | -10.453 |
| w30 | 25 | -0.107565 | -15.68 |
| w31 | 4 | 0.236033 | 36.659 |
| w32 | 25 | -0.201825 | -9.484 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | -0.263864 | -28.576 |
| w18 | 33 | 0.087465 | 50.895 |
| w19 | 4 | -0.027422 | -9.17 |
| w20 | 2 | -0.016798 | -0.441 |
| w21 | 5 | -0.023487 | -3.242 |
| w22 | 19 | -0.108974 | 4.212 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.109172 | -11.482 |
| w25 | 17 | -0.088054 | 21.673 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.085936 | 105.02 |
| w28 | 8 | -0.081895 | -22.355 |
| w29 | 30 | 0.142272 | -4.703 |
| w30 | 7 | 0.020024 | -13.129 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | 0.076496 | 8.057 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | 0.008621 | -13.623 |
| w19 | 1 | -0.018736 | -7.588 |
| w20 | 4 | -0.160932 | -24.697 |
| w21 | 10 | -0.030426 | -8.826 |
| w22 | 26 | -0.112042 | 6.203 |
| w23 | 4 | -0.055353 | -0.853 |
| w24 | 28 | 0.006162 | 19.159 |
| w25 | 29 | 0.009932 | 2.106 |
| w26 | 25 | -0.035122 | 10.63 |
| w27 | 32 | 0.068926 | 85.528 |
| w28 | 9 | -0.0128 | -9.153 |
| w29 | 28 | 0.069599 | 8.734 |
| w30 | 5 | -0.053387 | -7.775 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.138359 | 36.956 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | 0.027429 | -19.026 |
| w21 | 18 | -0.045009 | -4.044 |
| w22 | 26 | -0.044022 | 69.942 |
| w23 | 29 | 0.044988 | -18.625 |
| w24 | 32 | 0.055623 | 181.368 |
| w25 | 21 | -0.050586 | -6.735 |
| w26 | 1 | -0.031906 | -1.771 |
| w27 | 20 | 0.126593 | 27.049 |
| w28 | 10 | 0.04102 | -19.63 |
| w29 | 31 | 0.080372 | -6.502 |
| w30 | 9 | 0.058552 | -4.031 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | -0.07671 | 44.648 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 30 | -0.014837 | 8.714 |
| w23 | 2 | -0.115383 | -20.236 |
| w24 | 13 | -0.155562 | -8.039 |
| w25 | 25 | 0.019963 | 19.892 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | -0.113481 | -4.865 |
| w28 | 16 | 0.088571 | -12.742 |
| w29 | 16 | 0.111987 | 8.146 |
| w30 | 13 | 0.094046 | -19.687 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.157428 | -9.171 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 9 | -0.050096 | -13.366 |
| w29 | 23 | -0.047822 | -8.515 |
| w30 | 14 | 0.071345 | -30.057 |
| w31 | 0 | None | 0.0 |
| w32 | 21 | 0.132832 | 58.569 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | -0.124017 | -21.671 |
| w18 | 17 | 0.095598 | -11.011 |
| w19 | 0 | -0.01927 | 0.0 |
| w20 | 0 | 0.017473 | 0.0 |
| w21 | 5 | 0.004443 | -4.193 |
| w22 | 21 | -0.03347 | 9.395 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.194619 | -1.427 |
| w25 | 24 | -0.010945 | 10.672 |
| w26 | 3 | -0.092975 | -5.777 |
| w27 | 17 | 0.117862 | 18.896 |
| w28 | 8 | 0.060283 | -27.437 |
| w29 | 7 | 0.079055 | 1.644 |
| w30 | 6 | -0.090494 | -29.604 |
| w31 | 0 | -0.135521 | 0.0 |
| w32 | 2 | -0.135087 | -6.15 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | 0.002453 | -9.988 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | -0.027274 | 0.0 |
| w21 | 5 | -0.231185 | -10.819 |
| w22 | 21 | -0.018164 | 49.677 |
| w23 | 0 | -0.097852 | 0.0 |
| w24 | 19 | -0.196139 | 14.098 |
| w25 | 24 | 0.03456 | 46.566 |
| w26 | 9 | -0.005958 | -1.036 |
| w27 | 17 | 0.086871 | 42.786 |
| w28 | 7 | -0.026092 | -26.113 |
| w29 | 12 | 0.001895 | -16.522 |
| w30 | 6 | -0.042038 | -15.561 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.033465 | -7.922 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.064567 | -10.531 |
| w30 | 8 | 0.029155 | -38.166 |
| w31 | 6 | 0.12805 | -10.977 |
| w32 | 12 | -0.030497 | -14.253 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.084029 | 17.968 |
| w16 | 19 | 0.061667 | 272.276 |
| w17 | 14 | 0.095207 | -1.64 |
| w18 | 11 | -0.031571 | 7.782 |
| w19 | 3 | -0.413411 | -27.065 |
| w20 | 1 | -0.125027 | -17.357 |
| w21 | 14 | 0.245167 | 76.231 |
| w22 | 21 | -0.040529 | 4.148 |
| w23 | 4 | -0.243162 | -12.728 |
| w24 | 17 | -0.156714 | 5.344 |
| w25 | 28 | 0.023944 | 74.433 |
| w26 | 8 | 0.025478 | 1.042 |
| w27 | 22 | 0.359995 | 115.872 |
| w28 | 11 | 0.031286 | -8.53 |
| w29 | 22 | 0.03931 | 2.103 |
| w30 | 14 | 0.134958 | -15.071 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.038728 | -6.746 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 27 | 0.190945 | 206.975 |
| w26 | 26 | 0.066549 | 6.708 |
| w27 | 21 | 0.167591 | 74.562 |
| w28 | 8 | -0.100951 | -18.172 |
| w29 | 22 | 0.072458 | 10.62 |
| w30 | 5 | 0.014865 | -16.053 |
| w31 | 0 | -0.037395 | 0.0 |
| w32 | 6 | -0.053884 | -14.323 |

