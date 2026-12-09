# Backtest of 114-02.b1.b1.b1_month-end-volume-more-coins_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.b1.b1.b1_month-end-volume-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.007963 | -2.172 |
| w9 | 6 | 0.015244 | 0.942 |
| w10 | 5 | -0.003517 | 6.641 |
| w11 | 6 | 0.018246 | -0.838 |
| w12 | 6 | -0.04967 | -2.687 |
| w13 | 5 | 0.018937 | 1.224 |
| w14 | 4 | 0.150472 | -5.661 |
| w15 | 4 | -0.156803 | -12.723 |
| w16 | 3 | 0.055979 | 0.426 |
| w17 | 4 | -0.031366 | -0.853 |
| w18 | 5 | 0.057171 | 0.986 |
| w19 | 6 | -0.0417 | -3.763 |
| w20 | 4 | -0.141842 | -4.279 |
| w21 | 5 | -0.067246 | 1.042 |
| w22 | 4 | 0.073956 | -6.63 |
| w23 | 4 | -0.064832 | -3.88 |
| w24 | 3 | 0.097052 | -0.689 |
| w25 | 3 | 0.004283 | 65.651 |
| w26 | 3 | -0.031798 | -14.353 |
| w27 | 4 | -0.056758 | -5.687 |
| w28 | 2 | -0.025082 | 1.452 |
| w29 | 3 | -0.147932 | -0.391 |
| w30 | 6 | -0.031848 | 1.569 |
| w31 | 3 | -0.015831 | 6.226 |
| w32 | 3 | -0.047328 | -30.427 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | -0.030577 | 1.359 |
| w14 | 4 | 0.066158 | 6.951 |
| w15 | 5 | -0.087049 | -2.447 |
| w16 | 3 | 0.145971 | 2.857 |
| w17 | 4 | -0.034526 | 0.527 |
| w18 | 5 | 0.032871 | -0.003 |
| w19 | 5 | 0.027337 | 1.173 |
| w20 | 5 | 0.053546 | 3.85 |
| w21 | 4 | -0.056309 | 0.972 |
| w22 | 5 | 0.267975 | 3.936 |
| w23 | 4 | 0.132955 | 1.449 |
| w24 | 4 | 0.02185 | -0.429 |
| w25 | 3 | 0.055211 | 8.246 |
| w26 | 6 | 0.029434 | -17.844 |
| w27 | 4 | -0.06595 | 0.26 |
| w28 | 5 | -0.061129 | -7.858 |
| w29 | 6 | -0.087946 | -0.395 |
| w30 | 3 | 0.027806 | -0.157 |
| w31 | 4 | -0.119822 | 1.609 |
| w32 | 7 | -0.064683 | -9.209 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 3 | 0.029461 | 8.801 |
| w7 | 2 | -0.114741 | -1.464 |
| w8 | 7 | 0.049983 | 0.373 |
| w9 | 4 | 0.050322 | 0.181 |
| w10 | 1 | 0.162322 | 17.091 |
| w11 | 2 | 0.019511 | -0.011 |
| w12 | 6 | -0.021463 | 0.685 |
| w13 | 4 | 0.01532 | 4.947 |
| w14 | 7 | 0.168433 | 4.338 |
| w15 | 6 | -0.128017 | -6.551 |
| w16 | 5 | 0.022598 | 3.731 |
| w17 | 2 | -0.039019 | 0.109 |
| w18 | 7 | -0.018523 | -11.115 |
| w19 | 5 | 0.077711 | -0.338 |
| w20 | 5 | 0.030591 | 0.034 |
| w21 | 5 | 0.02077 | 0.647 |
| w22 | 7 | 0.04461 | -5.55 |
| w23 | 7 | -0.023888 | -2.808 |
| w24 | 7 | 0.023994 | -2.208 |
| w25 | 6 | -0.015277 | 2.775 |
| w26 | 7 | -0.012833 | 0.295 |
| w27 | 6 | -0.120668 | 4.817 |
| w28 | 6 | 0.046782 | 1.22 |
| w29 | 4 | 0.144044 | -5.998 |
| w30 | 2 | 0.096743 | 4.203 |
| w31 | 4 | -0.229853 | -13.333 |
| w32 | 7 | -0.127584 | 2.944 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.014207 | 0.829 |
| w18 | 4 | 0.004885 | -4.352 |
| w19 | 7 | 0.125288 | 6.593 |
| w20 | 6 | -0.071816 | -4.216 |
| w21 | 2 | -0.055012 | -0.083 |
| w22 | 2 | 0.071765 | -0.618 |
| w23 | 4 | 0.189649 | 12.21 |
| w24 | 6 | 0.204812 | 19.661 |
| w25 | 1 | 0.170425 | 30.513 |
| w26 | 4 | -0.001431 | -11.013 |
| w27 | 4 | -0.057064 | 20.027 |
| w28 | 5 | 0.067968 | -1.723 |
| w29 | 5 | -0.113127 | -1.756 |
| w30 | 2 | 0.01282 | -2.262 |
| w31 | 6 | -0.063784 | -6.062 |
| w32 | 3 | 0.164464 | 1.981 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.013958 | 4.897 |
| w18 | 5 | 0.245238 | 4.705 |
| w19 | 5 | 0.047006 | -1.907 |
| w20 | 2 | -0.139545 | -10.085 |
| w21 | 5 | -0.019196 | 3.216 |
| w22 | 2 | 0.156013 | 0.651 |
| w23 | 3 | 0.10204 | 14.693 |
| w24 | 5 | 0.067758 | -2.108 |
| w25 | 2 | 0.017766 | 18.49 |
| w26 | 4 | -0.046504 | -5.845 |
| w27 | 5 | -0.090406 | -0.233 |
| w28 | 2 | 0.002987 | -0.931 |
| w29 | 5 | -0.084053 | -2.306 |
| w30 | 0 | 0.114059 | 0.0 |
| w31 | 5 | -0.072549 | 1.249 |
| w32 | 7 | 0.060019 | -5.404 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.052 | -5.116 |
| w16 | 2 | -0.029024 | 3.254 |
| w17 | 2 | 0.009623 | -0.31 |
| w18 | 5 | -0.031542 | -4.936 |
| w19 | 7 | 0.039775 | 4.47 |
| w20 | 6 | -0.003913 | 0.622 |
| w21 | 4 | 0.12733 | 2.501 |
| w22 | 6 | -0.017231 | -0.18 |
| w23 | 4 | 0.099985 | 3.653 |
| w24 | 4 | 0.024421 | 4.792 |
| w25 | 3 | 0.230348 | 48.541 |
| w26 | 2 | -0.050642 | -8.118 |
| w27 | 3 | -0.093641 | -4.521 |
| w28 | 5 | 0.077801 | -0.362 |
| w29 | 5 | -0.045751 | -2.262 |
| w30 | 1 | 0.094295 | -0.089 |
| w31 | 5 | -0.035492 | 2.88 |
| w32 | 4 | 0.013089 | 12.507 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.071865 | 1.893 |
| w22 | 2 | 0.110079 | 1.605 |
| w23 | 7 | 0.016921 | -0.465 |
| w24 | 2 | 0.135685 | 30.698 |
| w25 | 3 | 0.070124 | 2.557 |
| w26 | 4 | -0.009318 | -23.523 |
| w27 | 4 | -0.055729 | -0.007 |
| w28 | 3 | -0.029181 | -8.943 |
| w29 | 5 | -0.108629 | -1.244 |
| w30 | 3 | 0.04938 | 0.044 |
| w31 | 6 | -0.045037 | -1.57 |
| w32 | 5 | 0.03166 | -2.457 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 3 | -0.07592 | -2.229 |
| w3 | 5 | -0.04469 | -18.516 |
| w4 | 5 | 0.107897 | 17.448 |
| w5 | 3 | -0.121752 | 1.459 |
| w6 | 2 | 0.065468 | 6.25 |
| w7 | 4 | -0.096466 | -8.176 |
| w8 | 6 | 0.001087 | 0.979 |
| w9 | 3 | 0.045678 | -3.295 |
| w10 | 3 | -0.001276 | -1.35 |
| w11 | 5 | -0.007333 | -5.37 |
| w12 | 6 | -0.057728 | -3.171 |
| w13 | 5 | 0.012861 | 2.992 |
| w14 | 6 | 0.308974 | 18.489 |
| w15 | 5 | -0.111089 | -8.205 |
| w16 | 5 | 0.146265 | 3.433 |
| w17 | 6 | -0.069893 | 0.721 |
| w18 | 7 | 0.140313 | -0.215 |
| w19 | 7 | 0.097857 | -5.242 |
| w20 | 5 | -0.086817 | -2.288 |
| w21 | 5 | -0.018943 | 5.11 |
| w22 | 6 | 0.127547 | 0.801 |
| w23 | 5 | -0.020664 | 0.25 |
| w24 | 5 | 0.144895 | -0.781 |
| w25 | 3 | 0.037411 | 8.805 |
| w26 | 5 | -0.00211 | -18.91 |
| w27 | 3 | -0.020965 | 0.831 |
| w28 | 6 | -0.032187 | -10.622 |
| w29 | 4 | -0.04934 | 2.554 |
| w30 | 3 | 0.082071 | 1.931 |
| w31 | 6 | -0.136875 | -10.036 |
| w32 | 6 | 0.054871 | 10.634 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 4 | 0.026989 | -2.999 |
| w12 | 7 | -0.049601 | -7.889 |
| w13 | 3 | 0.046772 | 0.886 |
| w14 | 4 | 0.223975 | 19.007 |
| w15 | 4 | -0.126612 | -10.939 |
| w16 | 1 | -0.021546 | -5.141 |
| w17 | 5 | -0.025362 | -0.442 |
| w18 | 7 | 0.087659 | -2.328 |
| w19 | 7 | 0.072635 | 0.239 |
| w20 | 4 | -0.18347 | -6.219 |
| w21 | 5 | -0.026641 | 3.078 |
| w22 | 7 | -0.022878 | -3.113 |
| w23 | 2 | 0.056369 | 2.075 |
| w24 | 2 | 0.14767 | 27.771 |
| w25 | 2 | 0.203551 | 16.706 |
| w26 | 4 | 0.072546 | -7.555 |
| w27 | 5 | 0.04281 | -1.643 |
| w28 | 5 | 0.047799 | 28.408 |
| w29 | 5 | -0.121777 | -1.16 |
| w30 | 1 | -0.016238 | -0.131 |
| w31 | 5 | -0.024302 | -2.005 |
| w32 | 3 | 0.062603 | -9.681 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.124838 | -9.186 |
| w16 | 6 | -0.059007 | 22.486 |
| w17 | 3 | -0.019708 | 0.914 |
| w18 | 3 | 0.010625 | 0.134 |
| w19 | 5 | 0.055367 | -9.272 |
| w20 | 1 | -0.019016 | -0.03 |
| w21 | 5 | -0.046114 | 1.888 |
| w22 | 5 | 0.057092 | 0.719 |
| w23 | 6 | 0.065068 | 0.467 |
| w24 | 5 | 0.138166 | 1.221 |
| w25 | 4 | 0.023606 | -1.202 |
| w26 | 6 | 0.055293 | 0.919 |
| w27 | 3 | 6.3e-05 | 61.141 |
| w28 | 4 | -0.020693 | 0.343 |
| w29 | 3 | -0.019002 | 1.489 |
| w30 | 4 | 0.115533 | 1.806 |
| w31 | 6 | -0.045137 | 0.802 |
| w32 | 6 | -0.160131 | -7.118 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.053468 | 0.548 |
| w19 | 4 | 0.063496 | -0.81 |
| w20 | 1 | -0.094743 | -0.596 |
| w21 | 5 | -0.018597 | 2.882 |
| w22 | 0 | 0.050007 | 0.0 |
| w23 | 7 | -0.06036 | 7.461 |
| w24 | 3 | 0.160937 | 11.752 |
| w25 | 3 | 0.194625 | 5.858 |
| w26 | 5 | -0.021197 | -8.787 |
| w27 | 5 | -0.112129 | -11.241 |
| w28 | 5 | -0.009161 | -4.508 |
| w29 | 6 | -0.080012 | -1.01 |
| w30 | 3 | 0.153733 | 0.825 |
| w31 | 6 | -0.045579 | -4.353 |
| w32 | 6 | -0.086162 | -10.985 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.042378 | -0.009 |
| w23 | 5 | 0.10132 | 2.943 |
| w24 | 4 | -0.001541 | -3.113 |
| w25 | 4 | -0.024257 | -6.084 |
| w26 | 3 | -0.038669 | -6.382 |
| w27 | 5 | -0.051983 | -5.851 |
| w28 | 3 | -0.158067 | -13.544 |
| w29 | 5 | -0.017027 | 3.458 |
| w30 | 5 | 0.126936 | 0.074 |
| w31 | 6 | -0.030496 | -6.643 |
| w32 | 3 | 0.005448 | 3.332 |


## The regime (common/regime.md, A regime's measures)

28126 coin-days, 1988 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 412 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 188 | 36.0 | 49.7 | 560 | 0.462 % |
| choppy | 21.3 % | 243 | 21.0 | 24.7 | 432 | 0.213 % |
| falling | 45.2 % | 209 | 61.0 | 60.9 | 996 | -0.099 % |
| unknown | 0.2 % | 3 | 21.0 | 21.3 | 0 | - |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 200 | 58.5 | 61.2 | 1035 | 0.013 % |
| agitated | 29.8 % | 162 | 45.5 | 51.7 | 493 | 0.337 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 460 | 0.157 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 207 | 0.144 % |
| rising agitated | 13.9 % | 99 | 31.0 | 39.5 | 213 | 0.879 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 238 | 0.063 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 75 | 0.133 % |
| falling calm | 23.6 % | 156 | 30.0 | 42.5 | 590 | -0.053 % |
| falling agitated | 10.5 % | 85 | 32.0 | 34.7 | 205 | -0.151 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 460 | 0.157 % |
