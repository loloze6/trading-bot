# Backtest of 114-02.g1_quiet-pause-in-decline-resumes_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-02.g1_quiet-pause-in-decline-resumes_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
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
| w7 | 6 | -0.098308 | -12.423 |
| w8 | 39 | -0.16851 | -5.211 |
| w9 | 39 | -0.060023 | 70.078 |
| w10 | 34 | 0.073462 | -21.015 |
| w11 | 0 | None | 0.0 |
| w12 | 19 | -0.006783 | -6.221 |
| w13 | 21 | -0.133145 | -31.794 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 24 | -0.062371 | -9.041 |
| w18 | 0 | None | 0.0 |
| w19 | 38 | -0.05801 | 3.461 |
| w20 | 43 | -0.060023 | 50.71 |
| w21 | 52 | -0.039144 | 0.021 |
| w22 | 6 | -0.058938 | -14.643 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.053239 | -12.715 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.046015 | -2.198 |
| w28 | 4 | -0.15505 | -14.072 |
| w29 | 0 | None | 0.0 |
| w30 | 19 | -0.10157 | -4.642 |
| w31 | 39 | -0.174025 | 0.835 |
| w32 | 52 | 0.122 | -9.953 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 15 | -0.080819 | -15.812 |
| w18 | 0 | None | 0.0 |
| w19 | 40 | -0.164713 | -3.328 |
| w20 | 39 | 0.125908 | 30.38 |
| w21 | 50 | -0.00318 | 19.069 |
| w22 | 13 | -0.193204 | -23.02 |
| w23 | 40 | -0.095008 | 0.903 |
| w24 | 27 | 0.129985 | -14.254 |
| w25 | 0 | None | 0.0 |
| w26 | 34 | 0.038919 | 14.489 |
| w27 | 30 | 0.045682 | -20.83 |
| w28 | 26 | -0.002589 | 5.544 |
| w29 | 42 | -0.03774 | -15.077 |
| w30 | 23 | 0.126701 | 21.203 |
| w31 | 46 | -0.092042 | 2.55 |
| w32 | 53 | -0.235522 | -5.294 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 12 | -0.142374 | -16.312 |
| w8 | 25 | 0.027656 | 19.494 |
| w9 | 38 | 0.005566 | 41.387 |
| w10 | 45 | 0.124175 | -7.378 |
| w11 | 10 | 0.04287 | 1.805 |
| w12 | 44 | 0.02103 | 25.084 |
| w13 | 10 | -0.183015 | -36.268 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.052613 | -10.727 |
| w18 | 12 | -0.069228 | -16.591 |
| w19 | 15 | -0.170423 | -19.222 |
| w20 | 45 | 0.105632 | 22.638 |
| w21 | 41 | 0.017647 | 20.439 |
| w22 | 46 | 0.047748 | -5.462 |
| w23 | 42 | -0.126163 | 10.05 |
| w24 | 25 | -0.090526 | -22.757 |
| w25 | 9 | 0.002332 | -0.434 |
| w26 | 18 | -0.054108 | -18.688 |
| w27 | 0 | None | 0.0 |
| w28 | 30 | -0.070364 | -11.52 |
| w29 | 9 | -0.169734 | -15.221 |
| w30 | 0 | None | 0.0 |
| w31 | 15 | -0.229278 | -21.92 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 41 | -0.027488 | 3.594 |
| w21 | 33 | -0.185918 | -32.416 |
| w22 | 2 | -0.003418 | -11.005 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 49 | -0.002889 | 1.179 |
| w27 | 25 | -0.01758 | -16.647 |
| w28 | 29 | 0.037711 | 10.99 |
| w29 | 27 | -0.028039 | -22.217 |
| w30 | 25 | 0.100592 | 28.22 |
| w31 | 46 | -0.178541 | -4.382 |
| w32 | 5 | -0.10921 | -20.19 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | 0.022745 | 3.277 |
| w19 | 46 | -0.086178 | 7.847 |
| w20 | 44 | 0.075375 | 19.195 |
| w21 | 47 | -0.125859 | 0.004 |
| w22 | 9 | -0.095925 | -22.026 |
| w23 | 12 | -0.072073 | 4.038 |
| w24 | 23 | 0.123819 | -14.916 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | 0.027429 | 8.0 |
| w27 | 27 | 0.043057 | -11.168 |
| w28 | 22 | -0.030864 | 13.991 |
| w29 | 41 | 0.047728 | -11.266 |
| w30 | 33 | 0.086673 | 31.477 |
| w31 | 43 | -0.05916 | 16.932 |
| w32 | 45 | -0.107103 | -9.804 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | 0.005679 | -15.401 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 29 | -0.046995 | -0.125 |
| w19 | 43 | -0.062861 | -4.517 |
| w20 | 43 | 0.031358 | 35.677 |
| w21 | 20 | -0.029724 | -30.115 |
| w22 | 5 | -0.073825 | -12.202 |
| w23 | 35 | -0.209657 | -18.965 |
| w24 | 17 | 0.095479 | -6.517 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.156647 | -22.775 |
| w27 | 20 | 0.014992 | -22.692 |
| w28 | 16 | -0.091846 | -6.113 |
| w29 | 28 | 0.002473 | -24.297 |
| w30 | 17 | 0.149386 | 30.884 |
| w31 | 42 | -0.127138 | -5.511 |
| w32 | 39 | -0.027396 | 7.521 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 40 | -0.018374 | 10.585 |
| w13 | 24 | -0.142097 | -36.933 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.123096 | -8.569 |
| w19 | 43 | -0.047391 | 16.84 |
| w20 | 45 | 0.033732 | 18.837 |
| w21 | 45 | 0.03439 | 35.108 |
| w22 | 15 | -0.216744 | -32.051 |
| w23 | 17 | -0.162132 | -10.326 |
| w24 | 29 | 0.146575 | -30.289 |
| w25 | 0 | None | 0.0 |
| w26 | 41 | -0.066477 | 2.75 |
| w27 | 26 | 0.153886 | -21.581 |
| w28 | 8 | -0.043047 | -3.155 |
| w29 | 21 | -0.084374 | -23.966 |
| w30 | 21 | 0.097073 | 34.531 |
| w31 | 44 | -0.145772 | 3.349 |
| w32 | 43 | -0.219247 | -6.542 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 26 | 0.016246 | 21.104 |
| w9 | 40 | -0.056321 | -8.76 |
| w10 | 37 | -0.129165 | -45.659 |
| w11 | 0 | None | 0.0 |
| w12 | 26 | 0.071322 | 5.26 |
| w13 | 19 | -0.108568 | -32.186 |
| w14 | 30 | -0.008172 | -10.654 |
| w15 | 10 | -0.037158 | -7.697 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.029327 | -11.987 |
| w18 | 31 | -0.173164 | -16.447 |
| w19 | 42 | 0.031161 | 11.633 |
| w20 | 45 | 0.060356 | 39.008 |
| w21 | 44 | -0.039787 | -5.997 |
| w22 | 6 | -0.167387 | -12.724 |
| w23 | 12 | -0.052244 | -55.939 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.041199 | 5.586 |
| w27 | 29 | 0.010191 | -24.322 |
| w28 | 19 | -0.081813 | -10.759 |
| w29 | 3 | -0.11353 | -7.155 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.018593 | 3.75 |
| w32 | 42 | -0.085111 | 20.779 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.063041 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 23 | -0.065869 | -26.275 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.108919 | -4.884 |
| w8 | 31 | -0.054831 | 26.171 |
| w9 | 40 | -0.132644 | 25.345 |
| w10 | 18 | -0.030777 | -16.824 |
| w11 | 0 | None | 0.0 |
| w12 | 45 | 0.034817 | 17.593 |
| w13 | 23 | -0.13034 | -30.028 |
| w14 | 38 | 0.086644 | -17.03 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 23 | -0.04986 | -9.336 |
| w18 | 14 | -0.104135 | -10.052 |
| w19 | 45 | -0.040068 | 11.428 |
| w20 | 39 | 0.06308 | 41.67 |
| w21 | 26 | -0.004023 | -4.916 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.021153 | 2.167 |
| w24 | 41 | -0.057054 | -21.23 |
| w25 | 8 | 0.002019 | -2.628 |
| w26 | 23 | 0.052614 | 15.927 |
| w27 | 18 | 0.021727 | -13.165 |
| w28 | 15 | 0.013545 | -0.191 |
| w29 | 20 | -0.06044 | -27.278 |
| w30 | 9 | 0.001545 | 1.795 |
| w31 | 40 | -0.220697 | 11.762 |
| w32 | 50 | -0.082284 | -4.938 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.174511 | -19.674 |
| w8 | 38 | -0.110971 | -1.373 |
| w9 | 47 | -0.067549 | 37.308 |
| w10 | 28 | -0.004389 | -18.722 |
| w11 | 0 | None | 0.0 |
| w12 | 33 | 0.004504 | 16.802 |
| w13 | 11 | -0.180175 | -33.518 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.026866 | -6.687 |
| w18 | 17 | -0.196233 | -21.529 |
| w19 | 26 | -0.120993 | -18.642 |
| w20 | 22 | -0.127053 | -10.208 |
| w21 | 37 | -0.073576 | -14.141 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.27018 | -27.657 |
| w24 | 18 | -0.059936 | -13.801 |
| w25 | 25 | -0.049833 | -8.793 |
| w26 | 12 | -0.057057 | -23.512 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 15 | -0.109556 | -16.179 |
| w32 | 19 | 0.00972 | -11.703 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 47 | 0.005188 | 16.19 |
| w22 | 9 | -0.230853 | -32.487 |
| w23 | 35 | -0.097006 | 1.167 |
| w24 | 27 | 0.184347 | -18.672 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | -0.059029 | -3.806 |
| w27 | 28 | -0.013458 | -19.652 |
| w28 | 25 | -0.066847 | 2.462 |
| w29 | 28 | 0.037203 | -13.701 |
| w30 | 20 | 0.045672 | 13.978 |
| w31 | 50 | -0.105145 | 11.775 |
| w32 | 45 | -0.090954 | 3.82 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.044004 | -12.575 |
| w18 | 0 | None | 0.0 |
| w19 | 40 | -0.080582 | -5.481 |
| w20 | 8 | -0.127987 | -9.874 |
| w21 | 43 | -0.123161 | -3.474 |
| w22 | 4 | -0.005087 | -10.076 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.042428 | 2.775 |
| w31 | 22 | -0.172146 | -28.309 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31043 coin-days, 13790 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 462 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.6 % | 217 | 35.0 | 49.5 | 0 | - |
| choppy | 22.8 % | 282 | 21.5 | 25.0 | 672 | -0.124 % |
| falling | 42.6 % | 218 | 57.5 | 60.7 | 13118 | -0.046 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 439 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 229 | 61.0 | 60.6 | 7516 | -0.050 % |
| agitated | 31.5 % | 190 | 43.0 | 51.5 | 3105 | -0.095 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 3169 | -0.004 % |

**Regime**: false changes 76 of 783 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.0 % | 116 | 20.0 | 29.4 | 0 | - |
| rising agitated | 15.3 % | 121 | 28.0 | 39.3 | 0 | - |
| choppy calm | 10.5 % | 156 | 19.0 | 21.0 | 387 | -0.123 % |
| choppy agitated | 6.7 % | 109 | 19.0 | 19.1 | 174 | 0.004 % |
| falling calm | 23.2 % | 163 | 28.0 | 44.2 | 7129 | -0.046 % |
| falling agitated | 9.5 % | 98 | 28.5 | 30.2 | 2931 | -0.101 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 3169 | -0.004 % |
