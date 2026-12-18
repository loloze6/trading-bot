# Backtest of 136-01_saturday-rise-repeats_1d

- Plan: `../../../../03_test_plan/v8coins_direction_run/plans/136-01_saturday-rise-repeats_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 156 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 14 | 0.047358 | 0.059 |
| w8 | 11 | 0.003095 | -0.943 |
| w9 | 5 | -0.036419 | -0.295 |
| w10 | 9 | -0.029923 | -0.925 |
| w11 | 6 | -0.005898 | -0.219 |
| w12 | 10 | 0.032838 | -0.136 |
| w13 | 10 | 0.033429 | 0.659 |
| w14 | 15 | 0.134961 | 6.188 |
| w15 | 7 | -0.079018 | -2.888 |
| w16 | 8 | -0.162216 | -3.372 |
| w17 | 12 | -0.019077 | -1.532 |
| w18 | 11 | -0.033421 | -1.884 |
| w19 | 13 | 0.005833 | -1.828 |
| w21 | 10 | 0.019942 | -0.103 |
| w22 | 11 | 0.019981 | -0.807 |
| w23 | 9 | 0.037501 | 0.382 |
| w24 | 6 | -0.017448 | -1.146 |
| w25 | 5 | -0.098577 | -1.528 |
| w26 | 11 | 0.111185 | 5.794 |
| w27 | 16 | 0.093962 | 11.465 |
| w28 | 8 | 0.023164 | 0.049 |
| w29 | 10 | 0.012781 | -0.203 |
| w30 | 5 | -0.024251 | -0.238 |
| w31 | 6 | -0.0597 | -0.802 |
| w32 | 15 | 0.02299 | -0.031 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 10 | -0.219612 | -7.316 |
| w16 | 14 | 0.000369 | 2.072 |
| w17 | 11 | 0.006965 | -0.46 |
| w18 | 15 | 0.037688 | -0.074 |
| w19 | 9 | -0.091556 | -2.528 |
| w20 | 6 | 0.004965 | 0.533 |
| w21 | 16 | -0.028177 | -2.663 |
| w22 | 7 | 0.000655 | -0.184 |
| w23 | 16 | 0.056687 | 2.758 |
| w24 | 18 | 0.049699 | 2.609 |
| w25 | 11 | 0.029888 | 0.526 |
| w26 | 14 | 0.012653 | -0.14 |
| w27 | 11 | -0.037702 | -1.136 |
| w28 | 12 | 0.020324 | -0.033 |
| w29 | 16 | 0.007519 | 0.487 |
| w30 | 15 | 0.094094 | 2.447 |
| w31 | 17 | 0.083386 | 3.969 |
| w32 | 18 | 0.167568 | 5.657 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 156 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 15 | -0.061234 | -0.194 |
| w7 | 9 | -0.033805 | -0.951 |
| w8 | 9 | 0.02392 | -0.656 |
| w9 | 3 | 0.00026 | 0.364 |
| w10 | 12 | -0.018467 | -0.867 |
| w11 | 14 | 0.070762 | 2.29 |
| w12 | 6 | -0.055769 | -0.857 |
| w13 | 13 | 0.061901 | 0.304 |
| w14 | 17 | 0.042112 | 3.025 |
| w15 | 12 | 0.065392 | 2.784 |
| w16 | 16 | 0.062986 | 8.844 |
| w17 | 13 | -0.112936 | -4.577 |
| w18 | 6 | -0.030254 | -0.006 |
| w19 | 11 | -0.023162 | -2.056 |
| w20 | 10 | 0.036986 | 1.576 |
| w21 | 5 | -0.019041 | -0.311 |
| w22 | 15 | 0.116211 | 4.392 |
| w23 | 12 | 0.055412 | 0.103 |
| w24 | 8 | -0.112109 | -3.325 |
| w25 | 5 | -0.069508 | -1.208 |
| w26 | 10 | 0.003161 | -0.811 |
| w27 | 7 | -0.072872 | -0.925 |
| w28 | 12 | -0.05122 | -2.965 |
| w29 | 12 | 0.0284 | -0.533 |
| w30 | 13 | 0.209652 | 11.895 |
| w31 | 11 | 0.013001 | 0.609 |
| w32 | 9 | -0.062116 | -0.633 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 156 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.035765 | 0.498 |
| w18 | 10 | -0.033023 | -1.634 |
| w19 | 12 | -0.068214 | -3.276 |
| w20 | 13 | 0.066314 | 1.293 |
| w21 | 15 | 0.028317 | 0.656 |
| w22 | 5 | 0.035038 | -0.23 |
| w23 | 9 | 0.014767 | 0.983 |
| w24 | 10 | 0.017211 | 0.518 |
| w25 | 4 | -0.160419 | -2.106 |
| w26 | 10 | 0.008055 | -0.273 |
| w27 | 16 | 0.075577 | 0.392 |
| w28 | 8 | -0.077183 | -2.48 |
| w29 | 3 | -0.098727 | -1.14 |
| w30 | 4 | -0.008254 | -0.019 |
| w31 | 8 | -0.051349 | -2.76 |
| w32 | 3 | -0.116666 | -2.265 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 156 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.056325 | -2.532 |
| w19 | 5 | -0.0747 | -2.266 |
| w20 | 11 | 0.031188 | -0.204 |
| w21 | 4 | -0.011543 | -0.216 |
| w22 | 11 | 0.011053 | 1.398 |
| w23 | 4 | -0.076119 | -0.644 |
| w24 | 16 | -0.012137 | 1.757 |
| w25 | 14 | 0.01339 | 1.265 |
| w26 | 4 | -0.049209 | -1.161 |
| w27 | 5 | -0.054762 | -1.021 |
| w28 | 10 | 0.030831 | 0.741 |
| w29 | 6 | -0.051618 | -0.007 |
| w30 | 13 | -0.000702 | -1.686 |
| w31 | 11 | -0.006257 | -1.848 |
| w32 | 10 | -0.015738 | -1.509 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 156 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | -0.188511 | -16.777 |
| w16 | 13 | -0.071599 | -1.214 |
| w17 | 10 | 0.015871 | -0.841 |
| w18 | 6 | -0.076245 | -0.576 |
| w19 | 10 | -0.068417 | -1.551 |
| w20 | 8 | 0.008228 | 0.116 |
| w21 | 10 | 0.107467 | -0.038 |
| w22 | 9 | 0.008024 | 0.478 |
| w23 | 7 | -0.038584 | -1.742 |
| w24 | 12 | -0.074035 | -1.452 |
| w25 | 4 | -0.100381 | -1.031 |
| w26 | 13 | 0.064673 | 1.814 |
| w27 | 16 | 0.020327 | 6.408 |
| w28 | 5 | -0.042084 | -0.835 |
| w29 | 2 | -0.203562 | -2.952 |
| w30 | 2 | -0.047817 | -0.525 |
| w31 | 3 | -0.112547 | -0.162 |
| w32 | 7 | -0.019262 | -0.632 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.019901 | -0.221 |
| w18 | 8 | 0.0235 | 2.619 |
| w19 | 10 | -0.153154 | -4.961 |
| w20 | 9 | -0.038015 | -1.46 |
| w21 | 12 | 0.081798 | 0.228 |
| w22 | 14 | -0.085281 | -6.116 |
| w23 | 10 | 0.043697 | -0.747 |
| w24 | 18 | 0.212346 | 15.938 |
| w25 | 13 | -0.112238 | -4.303 |
| w26 | 10 | 0.044273 | -0.437 |
| w27 | 7 | 0.052552 | 3.332 |
| w28 | 13 | -0.010004 | -0.928 |
| w29 | 7 | -0.039209 | -1.591 |
| w30 | 7 | -0.003454 | -0.458 |
| w31 | 10 | -0.005078 | -1.572 |
| w32 | 14 | 0.02074 | -0.516 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 156 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.028241 | 0.818 |
| w22 | 8 | 0.050913 | 0.42 |
| w23 | 9 | 0.014926 | -0.729 |
| w24 | 10 | 0.123233 | 7.549 |
| w25 | 13 | -0.07869 | -3.42 |
| w26 | 9 | -0.083865 | -2.487 |
| w27 | 4 | -0.138423 | -1.028 |
| w28 | 9 | 0.013664 | -0.476 |
| w29 | 11 | 0.054367 | 0.738 |
| w30 | 5 | 0.017723 | -0.354 |
| w31 | 3 | -0.049505 | -1.063 |
| w32 | 12 | -0.00311 | -0.904 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 156 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | -0.113543 | -2.642 |
| w16 | 14 | 0.052524 | 3.965 |
| w17 | 8 | 0.052425 | 0.682 |
| w18 | 1 | -0.062119 | -0.141 |
| w19 | 5 | -0.071699 | -0.346 |
| w20 | 1 | -0.021185 | -0.145 |
| w21 | 2 | -0.101754 | -0.86 |
| w22 | 14 | -0.000951 | -1.783 |
| w23 | 8 | -0.017339 | -2.164 |
| w24 | 16 | 0.092739 | 7.775 |
| w25 | 9 | -0.105277 | -3.361 |
| w26 | 6 | -0.065796 | -2.322 |
| w27 | 5 | -0.057502 | -0.58 |
| w28 | 7 | -0.061825 | -1.613 |
| w29 | 3 | -0.070053 | -1.308 |
| w30 | 8 | -0.039465 | -0.64 |
| w31 | 6 | 0.006092 | 0.124 |
| w32 | 5 | -0.053785 | -1.86 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.111715 | -2.526 |
| w23 | 10 | -0.051955 | -1.858 |
| w24 | 16 | 0.134338 | 6.686 |
| w25 | 12 | -0.094013 | -3.791 |
| w26 | 2 | -0.077203 | -1.07 |
| w27 | 9 | -0.031583 | -0.074 |
| w28 | 9 | 0.016446 | 0.889 |
| w29 | 6 | -0.047836 | -0.064 |
| w30 | 6 | 0.030684 | 0.239 |
| w31 | 8 | -0.074073 | -2.143 |
| w32 | 3 | -0.118183 | -1.867 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | 0.049305 | 1.568 |
| w2 | 7 | -0.110066 | -2.283 |
| w3 | 13 | -0.028968 | 0.123 |
| w4 | 12 | -0.080456 | -1.819 |
| w5 | 9 | -0.033342 | 0.922 |
| w6 | 12 | 0.051617 | 6.239 |
| w7 | 15 | 0.140493 | 4.528 |
| w8 | 11 | -0.04125 | -1.846 |
| w9 | 10 | -0.010233 | -0.677 |
| w10 | 14 | 0.060086 | 4.956 |
| w11 | 10 | 0.031301 | 0.11 |
| w12 | 5 | -0.125383 | -1.563 |
| w13 | 7 | -0.015733 | -0.775 |
| w14 | 16 | 0.165668 | 10.63 |
| w15 | 15 | 0.005084 | -0.073 |
| w16 | 13 | 0.022166 | 1.779 |
| w17 | 10 | 0.060051 | 0.73 |
| w18 | 3 | -0.072898 | -0.24 |
| w19 | 8 | -0.00444 | -0.791 |
| w20 | 9 | -0.004523 | -1.122 |
| w21 | 6 | -0.05502 | -0.75 |
| w22 | 5 | -0.027624 | -0.655 |
| w23 | 6 | -0.040955 | -0.293 |
| w24 | 17 | 0.045522 | 1.005 |
| w25 | 8 | -0.072074 | -0.646 |
| w26 | 13 | 0.094914 | 2.979 |
| w27 | 13 | 0.02377 | 2.81 |
| w28 | 9 | -0.065336 | -1.387 |
| w29 | 3 | -0.096176 | -0.079 |
| w30 | 8 | 0.091306 | 1.857 |
| w31 | 11 | -0.046551 | -1.842 |
| w32 | 15 | 0.013474 | -0.662 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 156 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 8 | 0.039513 | -0.044 |
| w12 | 12 | 0.014925 | -0.951 |
| w13 | 10 | 0.047581 | 0.784 |
| w14 | 15 | 0.181969 | 7.826 |
| w15 | 10 | -0.099095 | -2.997 |
| w16 | 16 | 0.10612 | 9.797 |
| w17 | 11 | 0.005031 | -0.921 |
| w18 | 8 | 0.012257 | -0.853 |
| w19 | 10 | -0.085253 | -3.303 |
| w20 | 11 | 0.085908 | 3.357 |
| w21 | 10 | 0.122279 | 2.445 |
| w22 | 7 | -0.003606 | -1.054 |
| w23 | 5 | -0.038627 | -1.181 |
| w24 | 12 | 0.030818 | 2.449 |
| w25 | 11 | -0.130039 | -4.153 |
| w26 | 11 | 0.036271 | 0.248 |
| w27 | 10 | -0.055774 | -0.472 |
| w28 | 5 | -0.009723 | -0.369 |
| w29 | 5 | -0.061547 | -0.51 |
| w30 | 7 | -0.025223 | 0.179 |
| w31 | 4 | -0.025974 | 0.446 |
| w32 | 14 | -0.023993 | -1.282 |


## The regime (common/regime.md, A regime's measures)

27998 coin-days, 2194 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 427 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.2 % | 187 | 34.0 | 45.3 | 785 | 0.102 % |
| choppy | 23.6 % | 256 | 22.0 | 25.8 | 515 | 0.034 % |
| falling | 45.8 % | 210 | 61.0 | 61.1 | 885 | -0.028 % |
| unknown | 0.3 % | 4 | 20.5 | 21.0 | 9 | -1.112 % |

**Agitation**: false changes 24 of 366 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.3 % | 203 | 65.0 | 62.5 | 932 | 0.049 % |
| agitated | 29.0 % | 159 | 41.0 | 51.1 | 676 | 0.016 % |
| unknown | 25.7 % | 234 | 19.0 | 30.7 | 586 | 0.010 % |

**Regime**: false changes 61 of 675 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.4 % | 94 | 19.0 | 25.0 | 202 | 0.234 % |
| rising agitated | 13.6 % | 100 | 28.0 | 38.0 | 353 | 0.016 % |
| choppy calm | 10.9 % | 144 | 19.0 | 21.1 | 230 | 0.071 % |
| choppy agitated | 6.4 % | 93 | 19.0 | 19.2 | 143 | 0.025 % |
| falling calm | 26.0 % | 161 | 31.0 | 45.3 | 500 | -0.037 % |
| falling agitated | 9.1 % | 79 | 32.0 | 32.1 | 180 | 0.009 % |
| unknown | 25.7 % | 234 | 19.0 | 30.7 | 586 | 0.010 % |
