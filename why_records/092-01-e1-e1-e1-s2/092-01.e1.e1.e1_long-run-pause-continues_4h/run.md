# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 19 | -0.019539 | 38.122 |
| w6 | 12 | -0.003296 | 15.352 |
| w7 | 5 | 0.000401 | -4.094 |
| w8 | 12 | -0.01143 | -2.535 |
| w9 | 18 | 0.027206 | 17.228 |
| w10 | 10 | 0.060291 | 5.673 |
| w11 | 19 | -0.022495 | 36.684 |
| w12 | 15 | 0.050201 | -10.457 |
| w13 | 21 | 0.022472 | 51.451 |
| w14 | 19 | -0.074758 | 4.502 |
| w15 | 19 | 0.039648 | 5.381 |
| w16 | 21 | 0.091381 | 20.889 |
| w17 | 11 | 0.004808 | -0.761 |
| w18 | 16 | 0.053404 | 28.338 |
| w19 | 8 | 0.00566 | 14.506 |
| w20 | 15 | -0.026901 | 6.987 |
| w21 | 13 | -0.007111 | -10.964 |
| w22 | 16 | 0.004545 | -3.157 |
| w23 | 12 | -0.061762 | -12.946 |
| w24 | 22 | -0.009856 | 5.582 |
| w25 | 13 | 0.007131 | -14.327 |
| w26 | 12 | 0.068079 | 37.559 |
| w27 | 15 | 0.007835 | 20.431 |
| w28 | 11 | -0.026651 | 0.635 |
| w29 | 14 | 0.032754 | 10.661 |
| w30 | 20 | 0.008811 | 79.636 |
| w31 | 12 | 0.035965 | 20.125 |
| w32 | 19 | 0.028163 | 19.629 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 19 | 0.048615 | 4.957 |
| w6 | 17 | -0.037723 | 6.749 |
| w7 | 2 | -0.04116 | -0.851 |
| w8 | 15 | 0.011113 | -7.586 |
| w9 | 14 | 0.066465 | 12.805 |
| w10 | 16 | -0.033077 | -8.749 |
| w11 | 18 | 0.010257 | 2.714 |
| w12 | 10 | 0.03838 | -6.769 |
| w13 | 21 | 0.03862 | 20.369 |
| w14 | 17 | 0.001269 | 2.681 |
| w15 | 21 | -0.030115 | 8.524 |
| w16 | 19 | 0.040386 | 26.985 |
| w17 | 16 | -0.037828 | -4.856 |
| w18 | 15 | -0.023134 | -16.092 |
| w19 | 25 | 0.015947 | 31.572 |
| w20 | 14 | 0.025945 | 1.363 |
| w21 | 22 | -0.001777 | -7.844 |
| w22 | 17 | 0.001061 | 2.312 |
| w23 | 18 | -0.007312 | -7.303 |
| w24 | 18 | -0.088448 | 5.728 |
| w25 | 19 | 0.011391 | -8.484 |
| w26 | 21 | -0.039568 | 4.65 |
| w27 | 20 | -0.052187 | -6.153 |
| w28 | 17 | 0.019656 | 17.143 |
| w29 | 10 | 0.041831 | -8.879 |
| w30 | 27 | -0.00611 | 14.725 |
| w31 | 17 | 0.055821 | 18.498 |
| w32 | 13 | -0.040714 | 2.947 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 20 | 0.020482 | -1.534 |
| w17 | 18 | -0.016344 | 7.246 |
| w18 | 14 | 0.033484 | 0.952 |
| w19 | 10 | 0.066199 | -3.468 |
| w20 | 11 | -0.021246 | 7.966 |
| w21 | 4 | 0.009139 | -1.535 |
| w22 | 4 | 0.005518 | 6.44 |
| w23 | 14 | -0.001951 | -19.534 |
| w24 | 7 | -0.001717 | 3.854 |
| w25 | 5 | -0.062071 | -7.586 |
| w26 | 6 | -0.006117 | 6.922 |
| w27 | 11 | -0.017582 | 35.545 |
| w28 | 9 | -0.019529 | -1.289 |
| w29 | 19 | -0.003395 | 21.522 |
| w30 | 12 | 0.021439 | -9.21 |
| w31 | 19 | 0.049263 | -3.485 |
| w32 | 11 | 0.019476 | 17.149 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | 0.075748 | -9.575 |
| w18 | 16 | 0.007075 | 10.736 |
| w19 | 15 | 0.01099 | -6.14 |
| w20 | 8 | 0.001762 | 0.888 |
| w21 | 14 | 0.006012 | 5.023 |
| w22 | 16 | 0.007593 | 23.342 |
| w23 | 18 | 0.015501 | 23.681 |
| w24 | 21 | -0.010941 | 1.665 |
| w25 | 18 | 0.08608 | -9.93 |
| w26 | 13 | -0.010466 | -3.842 |
| w27 | 19 | -0.004206 | 17.419 |
| w28 | 6 | -0.028457 | 4.981 |
| w29 | 22 | -0.001435 | 4.07 |
| w30 | 11 | 0.000724 | -20.547 |
| w31 | 14 | -0.045946 | 3.637 |
| w32 | 15 | 0.096108 | 12.583 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | 0.020031 | -2.084 |
| w20 | 10 | -0.020909 | -10.581 |
| w21 | 6 | -0.061448 | 4.772 |
| w22 | 16 | -0.002573 | 7.221 |
| w23 | 5 | -0.018679 | -3.793 |
| w24 | 14 | 0.011232 | 20.92 |
| w25 | 12 | 0.004555 | -5.537 |
| w26 | 15 | -0.01873 | 11.856 |
| w27 | 12 | -0.022732 | -1.572 |
| w28 | 19 | 0.062246 | 5.913 |
| w29 | 19 | 0.011289 | 5.874 |
| w30 | 18 | -0.005266 | -4.28 |
| w31 | 6 | -0.01326 | 5.549 |
| w32 | 23 | -0.020434 | 15.264 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.057945 | 1.393 |
| w22 | 12 | 0.001063 | 7.892 |
| w23 | 8 | 0.00967 | -4.202 |
| w24 | 16 | -0.002882 | 15.363 |
| w25 | 9 | 0.011281 | -7.451 |
| w26 | 16 | 0.013292 | -13.421 |
| w27 | 14 | -0.043327 | -0.84 |
| w28 | 10 | 0.018297 | 3.355 |
| w29 | 19 | 0.065806 | 54.834 |
| w30 | 13 | -0.039465 | -4.429 |
| w31 | 7 | -0.05169 | 6.233 |
| w32 | 6 | 0.067229 | 1.532 |

- ONDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 16 | -0.028513 | 7.985 |
| w28 | 13 | -0.025936 | -12.202 |
| w29 | 20 | 0.024715 | 21.328 |
| w30 | 11 | -0.010267 | 2.82 |
| w31 | 12 | 0.0001 | -3.293 |
| w32 | 10 | -0.100918 | -7.833 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | 0.023188 | -13.076 |
| w18 | 10 | 0.010373 | 8.366 |
| w19 | 13 | 0.043513 | 7.905 |
| w20 | 17 | -0.031955 | 14.761 |
| w21 | 8 | 0.046064 | -7.463 |
| w22 | 15 | -0.004233 | 31.685 |
| w23 | 10 | 0.000639 | 12.871 |
| w24 | 26 | 0.010639 | 12.902 |
| w25 | 15 | 0.039655 | 10.72 |
| w26 | 16 | -0.022095 | -7.824 |
| w27 | 21 | 0.085432 | -5.143 |
| w28 | 13 | 0.059124 | 7.178 |
| w29 | 23 | 0.022836 | -20.616 |
| w30 | 13 | 0.07694 | -26.353 |
| w31 | 9 | -0.036672 | -9.354 |
| w32 | 16 | 0.03818 | -7.461 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.00246 | 4.977 |
| w18 | 12 | 0.005134 | -7.945 |
| w19 | 14 | -0.059966 | -1.362 |
| w20 | 20 | -0.06739 | -5.622 |
| w21 | 11 | -0.042991 | -7.89 |
| w22 | 14 | -0.024871 | -0.402 |
| w23 | 15 | -0.015899 | -8.244 |
| w24 | 12 | 0.014555 | 14.348 |
| w25 | 25 | -0.005628 | 9.21 |
| w26 | 13 | -0.028008 | -4.379 |
| w27 | 14 | -0.002704 | 14.213 |
| w28 | 14 | -0.008751 | -3.527 |
| w29 | 26 | 0.034812 | -13.202 |
| w30 | 12 | -0.017167 | -6.216 |
| w31 | 26 | -0.025791 | -4.991 |
| w32 | 8 | 0.035568 | 14.777 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 18 | 0.035982 | 11.739 |
| w29 | 21 | 0.006878 | -3.516 |
| w30 | 13 | 0.03749 | 14.86 |
| w31 | 19 | -0.01976 | 3.133 |
| w32 | 16 | 0.037936 | 15.783 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 13 | -0.023243 | 33.378 |
| w15 | 14 | 0.065332 | 14.391 |
| w16 | 16 | -0.040257 | 50.451 |
| w17 | 14 | 0.004112 | 10.196 |
| w18 | 8 | 0.020821 | -0.207 |
| w19 | 12 | -0.007621 | 9.857 |
| w20 | 14 | 0.035814 | 13.614 |
| w21 | 6 | 0.007226 | 54.68 |
| w22 | 13 | 0.027587 | 22.431 |
| w23 | 8 | 0.038481 | -0.959 |
| w24 | 19 | 0.019463 | -7.533 |
| w25 | 16 | -0.045845 | 43.563 |
| w26 | 16 | 0.032718 | -5.598 |
| w27 | 23 | -0.011404 | 13.821 |
| w28 | 23 | 0.013887 | -5.041 |
| w29 | 13 | 0.059198 | 21.565 |
| w30 | 17 | 0.029327 | -8.597 |
| w31 | 18 | 0.002707 | 10.859 |
| w32 | 10 | 0.03199 | -8.91 |

- PEPEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | 0.043619 | 13.718 |
| w25 | 30 | -0.035392 | 12.072 |
| w26 | 12 | -0.03898 | -5.729 |
| w27 | 23 | -0.015613 | 32.364 |
| w28 | 17 | -0.007983 | 6.363 |
| w29 | 18 | 0.109558 | 35.376 |
| w30 | 13 | -0.014065 | -6.288 |
| w31 | 13 | -0.041971 | 0.067 |
| w32 | 8 | 0.016767 | 30.712 |

