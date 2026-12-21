# Backtest of 133-03.b2_small-trade-sell-off-rebounds_1d

- Plan: `../../../../03_test_plan/n1217_tradesize_run/plans/133-03.b2_small-trade-sell-off-rebounds_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 12 | -0.021498 | -3.99 |
| w8 | 18 | 0.086617 | -5.734 |
| w9 | 10 | -0.022638 | -10.517 |
| w10 | 13 | 0.061203 | 9.727 |
| w11 | 15 | 0.063915 | -3.208 |
| w12 | 13 | 0.08806 | 10.328 |
| w13 | 10 | 0.049115 | 5.585 |
| w14 | 16 | 0.073241 | 11.049 |
| w15 | 15 | -0.080006 | -2.943 |
| w16 | 11 | -0.119703 | -6.498 |
| w17 | 13 | 0.245416 | 26.131 |
| w18 | 23 | 0.051901 | 2.587 |
| w19 | 23 | 0.067743 | 11.295 |
| w20 | 9 | 0.015465 | -13.003 |
| w21 | 12 | 0.007133 | -1.004 |
| w22 | 8 | 0.044163 | 7.891 |
| w23 | 15 | 0.327128 | 99.796 |
| w24 | 19 | -0.114537 | -12.226 |
| w25 | 14 | 0.015868 | -1.534 |
| w26 | 8 | -0.17138 | -19.198 |
| w27 | 13 | -0.068127 | -17.517 |
| w28 | 4 | 0.065312 | 4.011 |
| w29 | 9 | 0.151584 | 9.784 |
| w30 | 14 | 0.118333 | 1.106 |
| w31 | 9 | 0.284735 | 18.004 |
| w32 | 12 | -0.001169 | -11.531 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 14 | -0.030143 | 6.459 |
| w17 | 19 | 0.119117 | 5.461 |
| w18 | 19 | 0.106225 | 10.458 |
| w19 | 15 | 0.03303 | 0.069 |
| w20 | 17 | 0.105288 | 24.992 |
| w21 | 16 | 0.016624 | -3.593 |
| w22 | 16 | 0.053974 | -0.658 |
| w23 | 13 | 0.128816 | 6.603 |
| w24 | 12 | -0.005264 | -0.934 |
| w25 | 13 | 0.11274 | 4.111 |
| w26 | 13 | -0.107433 | -12.737 |
| w27 | 19 | 0.101188 | 7.993 |
| w28 | 9 | -0.01128 | -15.116 |
| w29 | 20 | -0.069568 | 1.823 |
| w30 | 15 | -0.084432 | -11.337 |
| w31 | 22 | 0.008786 | -6.217 |
| w32 | 13 | 0.043075 | -0.985 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 24 | 0.021109 | 0.149 |
| w6 | 8 | -0.047407 | 19.805 |
| w7 | 16 | 0.076326 | -3.313 |
| w8 | 8 | -0.118901 | -7.572 |
| w9 | 15 | -0.046269 | -25.109 |
| w10 | 16 | 0.038225 | 0.555 |
| w11 | 11 | -0.088501 | 3.442 |
| w12 | 18 | -0.07823 | -7.284 |
| w13 | 6 | -0.054824 | -7.226 |
| w14 | 13 | 0.022618 | 23.332 |
| w15 | 19 | 0.06858 | 3.458 |
| w16 | 6 | 0.072699 | 7.57 |
| w17 | 17 | 0.304684 | 35.299 |
| w18 | 9 | 0.210708 | 21.844 |
| w19 | 15 | 0.002421 | -6.147 |
| w20 | 9 | -0.003247 | 0.23 |
| w21 | 18 | 0.073936 | 0.775 |
| w22 | 8 | -0.004833 | -1.502 |
| w23 | 12 | 0.003547 | -7.762 |
| w24 | 9 | 0.053799 | 2.26 |
| w25 | 21 | 0.257092 | 27.701 |
| w26 | 7 | 0.038126 | 27.136 |
| w27 | 22 | -0.003111 | 11.298 |
| w28 | 19 | 0.108958 | 14.432 |
| w29 | 17 | 0.023315 | 7.019 |
| w30 | 13 | -0.064392 | 32.193 |
| w31 | 6 | -0.138809 | -13.889 |
| w32 | 15 | 0.058362 | 7.471 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | -0.081947 | -7.53 |
| w22 | 12 | 0.192964 | 9.287 |
| w23 | 13 | 0.031653 | -3.912 |
| w24 | 13 | 0.189156 | 15.037 |
| w25 | 12 | 0.150607 | 12.041 |
| w26 | 11 | 0.050789 | -0.987 |
| w27 | 15 | 0.056267 | 6.054 |
| w28 | 3 | 0.175786 | 10.249 |
| w29 | 11 | -0.05714 | -1.137 |
| w30 | 11 | 0.033001 | -2.466 |
| w31 | 8 | -0.038847 | -10.933 |
| w32 | 9 | -0.011441 | 0.547 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.068913 | -20.484 |
| w18 | 10 | -0.006671 | 2.028 |
| w19 | 26 | 0.052735 | -11.27 |
| w20 | 11 | 0.074663 | -4.631 |
| w21 | 15 | 0.168475 | -0.605 |
| w22 | 13 | 0.18421 | 26.696 |
| w23 | 7 | -0.120097 | -17.69 |
| w24 | 15 | 0.080253 | 42.585 |
| w25 | 11 | 0.077978 | 9.575 |
| w26 | 13 | 0.059643 | -10.022 |
| w27 | 4 | -0.027484 | 2.549 |
| w28 | 12 | 0.003624 | -6.788 |
| w29 | 16 | 0.109743 | 20.252 |
| w30 | 19 | 0.047305 | -10.631 |
| w31 | 11 | -0.00114 | -0.11 |
| w32 | 24 | -0.079524 | -17.534 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 4 | -0.175023 | -2.703 |
| w15 | 10 | -0.106369 | 0.002 |
| w16 | 10 | 0.038932 | 53.906 |
| w17 | 5 | 0.047796 | 4.555 |
| w18 | 8 | -0.017239 | 9.592 |
| w19 | 9 | 0.018408 | -1.024 |
| w20 | 13 | 0.126551 | 0.495 |
| w21 | 8 | 0.024616 | 15.084 |
| w22 | 15 | 0.273017 | 22.582 |
| w23 | 7 | 0.023297 | -2.513 |
| w24 | 6 | 0.064315 | 20.282 |
| w25 | 9 | 0.005613 | 0.458 |
| w26 | 14 | -0.105323 | -7.009 |
| w27 | 12 | 0.053902 | 9.828 |
| w28 | 6 | 0.082267 | -1.628 |
| w29 | 9 | -0.168933 | -4.511 |
| w30 | 15 | 0.152254 | 5.207 |
| w31 | 17 | -0.029303 | -13.182 |
| w32 | 4 | -0.08118 | -6.571 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | -0.027265 | 5.083 |
| w16 | 18 | 0.021876 | 22.68 |
| w17 | 11 | 0.058466 | 19.522 |
| w18 | 9 | 0.006659 | 3.674 |
| w19 | 9 | -0.011041 | -17.216 |
| w20 | 11 | 0.287894 | 11.696 |
| w21 | 18 | 0.123679 | 0.633 |
| w22 | 10 | 0.004819 | -14.199 |
| w23 | 15 | -0.099771 | -13.484 |
| w24 | 12 | -0.052834 | -3.748 |
| w25 | 11 | 0.088716 | 13.285 |
| w26 | 9 | -0.106213 | -17.505 |
| w27 | 6 | -0.016708 | -1.735 |
| w28 | 12 | -0.07973 | -9.851 |
| w29 | 12 | 0.009276 | 4.578 |
| w30 | 11 | -0.022196 | -1.319 |
| w31 | 22 | 0.0166 | 6.752 |
| w32 | 13 | 0.023357 | 2.826 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | 0.138517 | 12.278 |
| w21 | 8 | 0.067658 | 14.202 |
| w22 | 30 | 0.101741 | 33.652 |
| w23 | 15 | -0.024642 | -12.543 |
| w24 | 19 | 0.042202 | 25.663 |
| w25 | 16 | 0.069981 | -4.006 |
| w26 | 10 | -0.015746 | -9.979 |
| w27 | 23 | 0.022207 | 1.76 |
| w28 | 11 | 0.121348 | 14.001 |
| w29 | 4 | 0.048076 | 8.703 |
| w30 | 5 | -0.173916 | -16.451 |
| w31 | 13 | -0.126275 | -10.67 |
| w32 | 15 | -0.028151 | -10.582 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 17 | -0.016301 | 4.711 |
| w7 | 12 | 0.023157 | -1.749 |
| w8 | 7 | -0.13422 | -19.618 |
| w9 | 13 | -0.032038 | -8.192 |
| w10 | 10 | 0.179063 | 9.03 |
| w11 | 12 | -0.013184 | 1.568 |
| w12 | 8 | -0.124109 | -14.657 |
| w13 | 13 | -0.060374 | -1.022 |
| w14 | 13 | 0.082854 | 6.178 |
| w15 | 12 | -0.076751 | -2.267 |
| w16 | 16 | 0.09818 | 60.895 |
| w17 | 9 | 0.08837 | 21.125 |
| w18 | 9 | 0.058336 | 1.345 |
| w19 | 15 | 0.014527 | -6.515 |
| w21 | 15 | 0.244232 | 42.873 |
| w22 | 16 | 0.132633 | 2.156 |
| w23 | 19 | 0.011765 | 2.718 |
| w24 | 12 | -0.006279 | -7.8 |
| w25 | 11 | 0.120708 | 4.523 |
| w26 | 9 | 0.106923 | 19.005 |
| w27 | 9 | 0.083044 | 38.888 |
| w28 | 10 | 0.090688 | 32.642 |
| w29 | 14 | 0.19161 | 42.146 |
| w30 | 13 | 0.010448 | -0.721 |
| w31 | 15 | 0.166898 | 19.763 |
| w32 | 17 | 0.038945 | 9.709 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 13 | -0.116908 | -9.959 |
| w17 | 11 | -0.022657 | 10.563 |
| w18 | 13 | 0.081364 | 27.771 |
| w19 | 7 | -0.063103 | -11.303 |
| w20 | 6 | 0.163202 | 15.615 |
| w21 | 15 | -0.011595 | -3.827 |
| w22 | 10 | 0.091577 | 9.168 |
| w23 | 15 | 0.144489 | 11.371 |
| w24 | 11 | 0.339928 | 57.065 |
| w25 | 16 | 0.180566 | 8.245 |
| w26 | 7 | 0.012139 | -19.305 |
| w27 | 15 | 0.046956 | 0.574 |
| w28 | 8 | 0.122917 | 10.353 |
| w29 | 15 | -0.036763 | -1.406 |
| w30 | 14 | -0.069133 | -10.292 |
| w31 | 10 | 0.000752 | -5.671 |
| w32 | 14 | -0.082368 | -13.792 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 21 | 0.021305 | 2.915 |
| w23 | 12 | 0.036779 | -19.87 |
| w24 | 15 | 0.257049 | 26.378 |
| w25 | 29 | 0.168973 | 40.373 |
| w26 | 11 | 0.181372 | 13.072 |
| w27 | 18 | 0.049906 | 17.552 |
| w28 | 15 | 0.103953 | 2.533 |
| w29 | 11 | -0.112926 | -4.965 |
| w30 | 8 | 0.06733 | 18.75 |
| w31 | 15 | -0.010011 | -24.54 |
| w32 | 7 | -0.10048 | -10.609 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 17 | 0.052818 | 4.12 |
| w18 | 3 | -0.223567 | -14.927 |
| w19 | 17 | -0.047995 | -1.317 |
| w20 | 8 | 0.050493 | 6.334 |
| w21 | 9 | -0.040194 | -2.941 |
| w22 | 26 | 0.009321 | 11.725 |
| w23 | 10 | -0.076705 | -5.941 |
| w24 | 9 | -0.057189 | 14.654 |
| w25 | 8 | -0.063894 | -11.551 |
| w26 | 6 | -0.114635 | -9.343 |
| w27 | 16 | -0.119863 | -17.602 |
| w28 | 3 | -0.088953 | -8.108 |
| w29 | 13 | 0.018165 | 5.322 |
| w30 | 11 | 0.011138 | 15.105 |
| w31 | 12 | 0.062029 | -10.056 |
| w32 | 12 | 0.249087 | 27.572 |


## The regime (common/regime.md, A regime's measures)

26662 coin-days, 3506 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 411 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 26.9 % | 180 | 29.0 | 39.8 | 896 | 0.235 % |
| choppy | 22.7 % | 238 | 22.0 | 25.4 | 806 | 0.739 % |
| falling | 47.3 % | 200 | 61.0 | 63.1 | 1687 | 0.155 % |
| unknown | 3.2 % | 12 | 84.0 | 70.7 | 117 | -0.283 % |

**Agitation**: false changes 24 of 339 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.5 % | 188 | 54.5 | 60.3 | 1567 | 0.195 % |
| agitated | 27.2 % | 145 | 41.0 | 50.0 | 782 | 0.313 % |
| unknown | 30.3 % | 225 | 19.0 | 35.9 | 1157 | 0.417 % |

**Regime**: false changes 56 of 610 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.5 % | 82 | 18.0 | 24.4 | 254 | -0.128 % |
| rising agitated | 11.1 % | 90 | 26.0 | 33.0 | 340 | 0.522 % |
| choppy calm | 9.7 % | 121 | 19.0 | 21.5 | 384 | 0.715 % |
| choppy agitated | 6.1 % | 86 | 19.0 | 19.0 | 151 | 0.242 % |
| falling calm | 25.3 % | 146 | 31.0 | 46.2 | 929 | 0.068 % |
| falling agitated | 9.9 % | 79 | 31.0 | 33.5 | 291 | 0.104 % |
| unknown | 30.3 % | 225 | 19.0 | 35.9 | 1157 | 0.417 % |
