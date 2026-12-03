# Backtest of 060-02.d2.d1_volume-dry-up-short-only_1d

- Plan: `../../../../../03_test_plan/night8_fallingcalm_run/plans/060-02.d2.d1_volume-dry-up-short-only_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 4 | 0.000142 | 0.474 |
| w3 | 6 | -0.163628 | -7.9 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 6 | 0.080549 | 3.665 |
| w9 | 10 | -0.052173 | 4.123 |
| w10 | 3 | 0.091861 | 1.783 |
| w11 | 2 | 0.052017 | 3.943 |
| w12 | 13 | -0.04533 | -4.125 |
| w13 | 4 | -0.02186 | -11.249 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.034784 | -2.784 |
| w17 | 12 | 0.000592 | 1.594 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | 0.159798 | 20.78 |
| w20 | 8 | 0.00407 | 11.256 |
| w21 | 8 | 0.018238 | -2.891 |
| w22 | 2 | -0.000928 | -6.218 |
| w23 | 5 | -0.001579 | 0.239 |
| w24 | 2 | 0.091081 | -0.921 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.155939 | -7.84 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.088128 | -3.551 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.037642 | 0.932 |
| w31 | 8 | -0.07261 | -3.06 |
| w32 | 10 | -0.011483 | -0.042 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | 0.018397 | -0.752 |
| w2 | 6 | 0.04783 | 6.673 |
| w3 | 2 | -0.060632 | -2.604 |
| w4 | 2 | -0.012904 | -4.445 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | 0.01802 | -4.296 |
| w7 | 16 | 0.044709 | -1.028 |
| w8 | 17 | 0.14272 | 34.61 |
| w9 | 7 | 0.087318 | 31.419 |
| w10 | 2 | -0.01446 | -0.465 |
| w11 | 4 | 0.049294 | 8.381 |
| w12 | 25 | 0.057426 | 8.973 |
| w13 | 3 | -0.036147 | -15.919 |
| w14 | 7 | -0.003017 | -2.969 |
| w15 | 7 | -0.064415 | -15.038 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.013051 | 4.402 |
| w18 | 4 | -0.019046 | 0.035 |
| w19 | 18 | -0.044131 | -1.872 |
| w20 | 12 | -0.135374 | -7.901 |
| w21 | 6 | -0.064563 | -5.586 |
| w22 | 4 | -0.104658 | -6.679 |
| w23 | 4 | -0.017128 | -1.335 |
| w24 | 10 | -0.0231 | -1.326 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.014064 | 0.55 |
| w27 | 6 | -0.038548 | -8.01 |
| w28 | 6 | 0.050883 | 8.339 |
| w29 | 2 | -0.257981 | -7.98 |
| w30 | 10 | -0.05824 | -6.199 |
| w31 | 15 | -0.102095 | -1.889 |
| w32 | 3 | 0.072185 | 0.313 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 12 | 0.058384 | 20.301 |
| w8 | 11 | -0.019915 | 17.256 |
| w9 | 1 | 0.057909 | 1.066 |
| w10 | 11 | -0.016754 | 2.916 |
| w11 | 14 | 0.063629 | 12.068 |
| w12 | 17 | 0.141553 | 8.75 |
| w13 | 5 | 0.00478 | -8.116 |
| w14 | 4 | -0.076584 | -2.544 |
| w15 | 6 | 0.006601 | -2.904 |
| w16 | 2 | -0.384519 | -2.667 |
| w17 | 12 | 0.059119 | 11.877 |
| w18 | 7 | -0.126608 | -4.245 |
| w19 | 12 | 0.108415 | 24.752 |
| w21 | 6 | 0.037776 | 5.34 |
| w22 | 4 | -0.03277 | -2.589 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.061915 | -5.442 |
| w25 | 10 | -0.094157 | -6.259 |
| w26 | 13 | 0.007725 | -0.621 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.000528 | -1.067 |
| w29 | 1 | 0.035987 | -1.559 |
| w30 | 15 | -0.005245 | 17.712 |
| w31 | 15 | -0.081327 | -26.135 |
| w32 | 14 | -0.092029 | -11.882 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 23 | 0.025837 | 11.06 |
| w9 | 11 | -0.100406 | -10.029 |
| w10 | 5 | 0.045771 | 1.462 |
| w11 | 14 | 0.070839 | 4.906 |
| w12 | 15 | -0.081757 | -13.72 |
| w13 | 10 | -0.059754 | -4.593 |
| w14 | 10 | -0.108519 | -7.373 |
| w15 | 8 | -0.106459 | -9.537 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.019424 | 3.912 |
| w18 | 12 | -0.066267 | -9.345 |
| w19 | 20 | 0.09567 | 28.734 |
| w20 | 7 | 0.134363 | 10.725 |
| w21 | 15 | -0.118676 | -7.125 |
| w22 | 13 | -0.062325 | -9.898 |
| w23 | 4 | -0.02778 | -5.765 |
| w24 | 4 | 1.3e-05 | -0.549 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.03333 | -6.201 |
| w27 | 7 | -0.124637 | -11.755 |
| w28 | 13 | -0.133992 | -2.067 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.069772 | -1.663 |
| w31 | 18 | -0.083708 | -11.748 |
| w32 | 4 | -0.007121 | 3.64 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 8 | 0.037559 | -2.844 |
| w3 | 2 | -0.023657 | -0.279 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | 0.008095 | -4.196 |
| w6 | 7 | -0.041645 | -7.314 |
| w7 | 9 | 0.176311 | 21.236 |
| w8 | 14 | 0.152898 | 51.75 |
| w9 | 8 | -0.010163 | 9.269 |
| w10 | 0 | 0.001888 | 0.0 |
| w11 | 10 | 0.034028 | 6.491 |
| w12 | 11 | 0.068863 | 12.983 |
| w13 | 2 | -0.013083 | -1.653 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.085339 | -12.488 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.02821 | -4.13 |
| w18 | 0 | None | 0.0 |
| w19 | 13 | 0.180013 | 28.608 |
| w20 | 2 | -0.088467 | 2.741 |
| w21 | 15 | -0.038172 | -2.823 |
| w22 | 2 | -0.062606 | -4.937 |
| w23 | 7 | -0.035126 | 0.578 |
| w24 | 5 | 0.014122 | 0.25 |
| w25 | 1 | None | -0.034 |
| w26 | 11 | -0.029296 | -2.253 |
| w27 | 7 | 0.063435 | -3.484 |
| w28 | 15 | 0.072924 | 8.429 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | 0.004694 | 8.131 |
| w31 | 12 | -0.16904 | -15.278 |
| w32 | 3 | 0.213183 | 1.345 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 5 | 0.039012 | 14.005 |
| w12 | 14 | -0.09295 | -6.744 |
| w13 | 8 | -0.02693 | -18.723 |
| w14 | 0 | None | 0.0 |
| w15 | 16 | -0.034644 | -13.881 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.075569 | 1.99 |
| w18 | 4 | -0.015706 | 4.892 |
| w19 | 22 | -0.06839 | -4.921 |
| w20 | 14 | -0.094386 | -8.455 |
| w21 | 17 | 0.061879 | 22.93 |
| w22 | 2 | -0.079421 | -7.025 |
| w23 | 12 | -0.023841 | 9.155 |
| w24 | 9 | 0.091092 | 1.661 |
| w25 | 5 | -0.051257 | -1.589 |
| w26 | 36 | 0.016234 | 5.828 |
| w27 | 9 | 0.001982 | -20.252 |
| w28 | 12 | -0.114688 | -13.516 |
| w29 | 5 | -0.066813 | -16.257 |
| w30 | 13 | 0.0759 | 10.614 |
| w31 | 18 | -0.000438 | 7.909 |
| w32 | 7 | -0.154188 | -2.421 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.015856 | -0.659 |
| w14 | 3 | 0.0916 | 2.137 |
| w15 | 8 | 0.000158 | 0.018 |
| w16 | 2 | -0.134104 | -4.235 |
| w17 | 5 | 0.012989 | 1.21 |
| w18 | 7 | 0.001099 | 3.365 |
| w19 | 14 | 0.020605 | 2.358 |
| w20 | 13 | 0.118352 | 19.822 |
| w21 | 9 | 0.044127 | 10.218 |
| w22 | 4 | -0.050412 | -6.828 |
| w23 | 24 | 0.073672 | 35.847 |
| w24 | 13 | 0.038761 | -0.436 |
| w25 | 8 | -0.17954 | -19.975 |
| w26 | 28 | -0.003699 | 10.864 |
| w27 | 4 | 0.016504 | -3.237 |
| w28 | 13 | 0.009465 | 2.975 |
| w29 | 5 | -0.058943 | -5.787 |
| w30 | 22 | 0.033642 | 24.056 |
| w31 | 6 | -0.047617 | -13.735 |
| w32 | 12 | 0.037228 | 8.417 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 18 | -0.043294 | -7.569 |
| w16 | 0 | 0.010803 | 0.0 |
| w17 | 15 | -0.000761 | 2.204 |
| w18 | 3 | -0.041593 | -1.843 |
| w19 | 20 | 0.013627 | 11.659 |
| w20 | 16 | -0.089139 | -7.394 |
| w21 | 11 | -0.047621 | -29.651 |
| w22 | 14 | -0.202089 | -9.985 |
| w23 | 15 | 0.027166 | 15.439 |
| w24 | 11 | 0.057545 | -24.989 |
| w25 | 9 | -0.150336 | -12.067 |
| w26 | 14 | 0.014441 | 6.287 |
| w27 | 4 | -0.014488 | -4.757 |
| w28 | 14 | -0.086083 | -7.475 |
| w29 | 3 | -0.131896 | -3.541 |
| w30 | 18 | 0.01817 | 8.05 |
| w31 | 13 | 0.00078 | -0.073 |
| w32 | 12 | -0.151416 | -13.282 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.013383 | 0.656 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.010317 | 2.289 |
| w18 | 8 | 0.008529 | 5.698 |
| w19 | 18 | 0.069586 | 9.126 |
| w20 | 10 | -0.113338 | -6.411 |
| w21 | 18 | -0.13969 | -9.628 |
| w22 | 4 | 0.035402 | 1.025 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.026465 | -5.01 |
| w26 | 2 | -0.058957 | -3.859 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.077252 | -10.831 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.028115 | 3.908 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.071567 | -3.035 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | 0.043286 | 0.761 |
| w18 | 6 | -0.003651 | -0.219 |
| w19 | 29 | -0.00822 | -0.117 |
| w20 | 13 | -0.13718 | -9.577 |
| w21 | 14 | -0.061628 | 5.241 |
| w22 | 10 | -0.002364 | -5.604 |
| w23 | 20 | -0.032668 | 10.31 |
| w24 | 4 | 0.073065 | 1.31 |
| w25 | 6 | -0.072599 | -3.545 |
| w26 | 17 | -0.136743 | -6.513 |
| w27 | 9 | -0.003306 | -20.862 |
| w28 | 13 | 0.058002 | 14.91 |
| w29 | 10 | -0.001344 | -9.47 |
| w30 | 11 | -0.031139 | 6.173 |
| w31 | 14 | 0.004363 | 11.191 |
| w32 | 16 | -0.144277 | -17.452 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 17 | -0.036419 | 2.944 |
| w22 | 9 | -0.088814 | -5.829 |
| w23 | 26 | -0.004349 | 18.345 |
| w24 | 7 | 0.135406 | 9.855 |
| w25 | 10 | -0.127659 | -2.447 |
| w26 | 18 | -0.004323 | 9.105 |
| w27 | 5 | -0.062714 | -6.874 |
| w28 | 19 | 0.086536 | 17.792 |
| w29 | 1 | -0.050223 | -7.296 |
| w30 | 12 | 0.068254 | 15.77 |
| w31 | 20 | -0.162133 | -16.239 |
| w32 | 3 | -0.061183 | -1.14 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.075604 | -13.499 |
| w23 | 21 | -0.05159 | 3.416 |
| w24 | 11 | 0.00746 | -10.75 |
| w25 | 2 | -0.034355 | -7.025 |
| w26 | 13 | -0.081475 | -6.446 |
| w27 | 2 | -0.015557 | -3.572 |
| w28 | 18 | 0.095118 | 10.817 |
| w29 | 5 | -0.116895 | -8.786 |
| w30 | 7 | -0.023347 | -0.723 |
| w31 | 2 | -0.13928 | 2.083 |
| w32 | 5 | 0.059847 | -9.682 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 7 | 0.01451 | 8.559 |
| w26 | 13 | 0.080629 | 20.559 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.005343 | -21.438 |
| w29 | 3 | -0.128001 | -14.394 |
| w30 | 1 | -0.008733 | 0.407 |
| w31 | 9 | -0.046575 | -4.435 |
| w32 | 11 | -0.029027 | -3.628 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 9 | -0.081826 | -16.613 |
| w6 | 4 | -0.026448 | -1.219 |
| w7 | 16 | 0.161101 | 40.53 |
| w8 | 14 | -0.083744 | -0.612 |
| w9 | 14 | -0.050957 | 0.944 |
| w10 | 6 | 0.023931 | 2.261 |
| w11 | 7 | 0.101053 | 29.899 |
| w12 | 7 | -0.151439 | -6.817 |
| w13 | 2 | -0.027164 | -0.11 |
| w14 | 2 | 0.001309 | -0.751 |
| w15 | 6 | -0.127728 | -4.447 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.009163 | 3.872 |
| w18 | 1 | None | -0.01 |
| w19 | 9 | 0.062831 | 3.937 |
| w20 | 11 | -0.031183 | 0.436 |
| w21 | 13 | 0.052943 | 29.862 |
| w22 | 6 | -0.093153 | -12.477 |
| w23 | 16 | -0.071158 | 3.385 |
| w24 | 8 | 0.022535 | -0.334 |
| w25 | 8 | -0.13549 | -15.882 |
| w26 | 14 | -0.011468 | -11.304 |
| w27 | 7 | -0.046023 | -14.954 |
| w28 | 7 | 0.103976 | 5.058 |
| w29 | 4 | 0.026632 | 1.158 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.022588 | -9.802 |
| w32 | 2 | 0.024309 | 2.93 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | 0.020528 | -4.536 |
| w7 | 9 | 0.071409 | 6.3 |
| w8 | 21 | 0.11031 | 47.071 |
| w9 | 6 | 0.080781 | 14.003 |
| w10 | 7 | -0.006025 | 1.466 |
| w11 | 3 | 0.050714 | 7.0 |
| w12 | 18 | -0.19301 | -8.049 |
| w13 | 4 | 0.030767 | -2.059 |
| w14 | 2 | -0.137924 | 0.585 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | -0.025199 | -3.069 |
| w18 | 2 | -0.051178 | -0.763 |
| w19 | 11 | -0.083684 | -12.589 |
| w20 | 14 | 0.107787 | 13.552 |
| w21 | 9 | -0.084279 | -9.981 |
| w22 | 0 | -0.041797 | 0.0 |
| w23 | 8 | -0.175946 | -5.178 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.005421 | -0.131 |
| w26 | 4 | -0.208402 | -1.661 |
| w27 | 4 | -0.039474 | -8.666 |
| w28 | 4 | -0.147562 | -12.769 |
| w29 | 4 | 0.017333 | 0.888 |
| w30 | 2 | 0.017932 | -0.968 |
| w31 | 14 | -0.048457 | -0.219 |
| w32 | 4 | -0.053449 | -6.161 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.022683 | 2.418 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | 0.00164 | 13.736 |
| w20 | 7 | -0.112406 | -13.547 |
| w21 | 20 | -0.097389 | -10.971 |
| w22 | 8 | 0.016629 | -5.728 |
| w23 | 19 | 0.191452 | 20.521 |
| w24 | 6 | 0.032256 | -1.457 |
| w25 | 14 | -0.09317 | -9.35 |
| w26 | 17 | -0.129029 | -10.186 |
| w27 | 8 | 0.055642 | -3.03 |
| w28 | 10 | 0.111629 | 8.477 |
| w29 | 11 | 0.025582 | -3.171 |
| w30 | 17 | -0.037095 | -2.392 |
| w31 | 18 | -0.041733 | -1.317 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.081265 | -7.112 |
| w19 | 6 | -0.023 | 1.851 |
| w20 | 7 | -0.096118 | 1.495 |
| w21 | 18 | -0.045078 | 3.484 |
| w22 | 12 | -0.011431 | -13.68 |
| w23 | 14 | 0.085615 | 11.724 |
| w24 | 3 | 0.054184 | -1.296 |
| w25 | 6 | -0.052149 | -5.218 |
| w26 | 11 | -0.138847 | -17.491 |
| w27 | 0 | None | 0.0 |
| w28 | 20 | 0.095849 | 7.621 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.098719 | 8.602 |
| w31 | 24 | 0.073688 | 20.797 |
| w32 | 5 | 0.096206 | 5.252 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 14 | 0.06964 | 15.283 |
| w21 | 7 | 0.074349 | 11.667 |
| w22 | 2 | -0.005493 | -3.811 |
| w23 | 5 | -0.068717 | -5.612 |
| w24 | 5 | 0.065451 | -12.586 |
| w25 | 5 | -0.039141 | -1.325 |
| w26 | 9 | -0.013965 | -1.092 |
| w27 | 4 | -0.068213 | -3.607 |
| w28 | 13 | 0.001374 | 1.096 |
| w29 | 4 | -0.230265 | -22.66 |
| w30 | 14 | -0.044889 | 4.775 |
| w31 | 9 | -0.023941 | -8.09 |
| w32 | 5 | 0.017734 | 0.286 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.070636 | 4.637 |
| w23 | 17 | 0.002486 | 5.693 |
| w24 | 10 | -0.003664 | -21.836 |
| w25 | 7 | -0.113913 | -3.143 |
| w26 | 16 | -0.038925 | -8.756 |
| w27 | 8 | 0.070881 | 1.233 |
| w28 | 13 | 0.013556 | 2.334 |
| w29 | 2 | -0.044321 | -0.849 |
| w30 | 18 | 0.05186 | 14.269 |
| w31 | 11 | 0.024938 | 9.743 |
| w32 | 5 | -0.008016 | -1.978 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 11 | -0.146314 | -9.162 |
| w29 | 7 | -0.08189 | -10.97 |
| w30 | 38 | 0.041184 | 39.767 |
| w31 | 9 | -0.217411 | -13.127 |
| w32 | 4 | -0.115745 | -7.236 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | -0.085398 | -1.943 |
| w18 | 15 | -0.022156 | 7.284 |
| w19 | 18 | 0.063554 | 18.853 |
| w20 | 13 | -0.043874 | -7.286 |
| w21 | 14 | 0.169666 | 27.583 |
| w22 | 1 | 0.052714 | 3.126 |
| w23 | 20 | 0.072411 | 14.834 |
| w24 | 2 | 0.024848 | -0.898 |
| w25 | 3 | 0.002966 | 2.622 |
| w26 | 24 | -0.095251 | -1.004 |
| w27 | 3 | -0.076186 | -2.12 |
| w28 | 12 | 0.033171 | 12.739 |
| w29 | 7 | -0.189791 | -13.571 |
| w30 | 7 | -0.001445 | 2.483 |
| w31 | 5 | -0.085173 | 0.052 |
| w32 | 10 | 0.006552 | 4.677 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.105787 | -16.007 |
| w19 | 12 | 0.102164 | 12.92 |
| w20 | 10 | 0.098586 | 23.757 |
| w21 | 16 | -0.073766 | -1.334 |
| w22 | 6 | 0.007416 | -2.76 |
| w23 | 20 | 0.035287 | 3.857 |
| w24 | 6 | 0.066417 | 3.437 |
| w25 | 1 | None | -0.065 |
| w26 | 22 | -0.021628 | 2.109 |
| w27 | 2 | -0.027981 | -7.099 |
| w28 | 17 | 0.053819 | 18.056 |
| w29 | 5 | -0.106427 | -11.594 |
| w30 | 13 | -0.15587 | -8.809 |
| w31 | 24 | 0.106911 | 17.169 |
| w32 | 10 | 0.014933 | 14.0 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 13 | -0.015954 | 0.801 |
| w29 | 6 | 0.019738 | -1.078 |
| w30 | 17 | 0.049486 | 10.266 |
| w31 | 0 | 0.098734 | 0.0 |
| w32 | 19 | -0.082152 | -8.255 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | 0.04198 | -5.489 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.02929 | 6.36 |
| w18 | 12 | -0.047894 | -2.376 |
| w19 | 6 | 0.006662 | 3.059 |
| w20 | 17 | 0.032933 | 5.363 |
| w21 | 9 | -0.068064 | -12.969 |
| w22 | 6 | -0.155445 | -18.261 |
| w23 | 5 | 0.026908 | 17.63 |
| w24 | 6 | -0.005672 | -4.165 |
| w25 | 2 | -0.012028 | -1.888 |
| w26 | 17 | 0.032181 | 14.595 |
| w27 | 7 | -0.070792 | -5.599 |
| w28 | 26 | -0.043082 | -4.468 |
| w29 | 5 | -0.172039 | -16.008 |
| w30 | 16 | 0.038465 | 17.169 |
| w31 | 9 | -0.103289 | -8.973 |
| w32 | 30 | -0.059456 | -24.621 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 9 | 0.031475 | -5.745 |
| w26 | 13 | 0.009434 | -6.881 |
| w27 | 6 | 0.016501 | -0.399 |
| w28 | 16 | -0.023521 | 0.786 |
| w29 | 0 | None | 0.0 |
| w30 | 24 | 0.101628 | 12.669 |
| w31 | 12 | -0.078452 | -7.591 |
| w32 | 11 | -0.005146 | -19.306 |

