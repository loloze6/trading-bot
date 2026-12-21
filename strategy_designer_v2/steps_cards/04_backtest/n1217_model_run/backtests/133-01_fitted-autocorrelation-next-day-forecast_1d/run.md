# Backtest of 133-01_fitted-autocorrelation-next-day-forecast_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/133-01_fitted-autocorrelation-next-day-forecast_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 210 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 88 | -0.028588 | -16.819 |
| w8 | 93 | -0.00437 | -10.203 |
| w9 | 102 | -0.076116 | -21.313 |
| w10 | 109 | 0.217853 | 44.289 |
| w11 | 106 | -0.133021 | -31.47 |
| w12 | 89 | 0.010539 | -10.66 |
| w13 | 108 | 0.077213 | -1.796 |
| w14 | 108 | 0.044561 | 1.708 |
| w15 | 98 | -0.105038 | -35.187 |
| w16 | 87 | -0.221945 | -56.2 |
| w17 | 96 | 0.038862 | -0.303 |
| w18 | 104 | -0.055858 | -20.822 |
| w19 | 87 | -0.085813 | -27.666 |
| w21 | 56 | 0.059997 | -22.763 |
| w22 | 109 | 0.259134 | 130.932 |
| w23 | 97 | 0.112068 | 68.511 |
| w24 | 96 | -0.018417 | -10.413 |
| w25 | 108 | 0.053243 | 11.436 |
| w26 | 84 | -0.018654 | -15.331 |
| w27 | 93 | 0.271553 | 134.085 |
| w28 | 107 | 0.01934 | -0.374 |
| w29 | 104 | 0.054377 | 5.897 |
| w30 | 82 | -0.15509 | -34.131 |
| w31 | 99 | -0.066954 | -16.948 |
| w32 | 104 | 0.103321 | 18.275 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 109 | 0.041879 | 1.572 |
| w14 | 100 | -0.113953 | -44.821 |
| w15 | 110 | 0.014863 | -6.196 |
| w16 | 101 | -0.04392 | -24.232 |
| w17 | 101 | 0.105948 | 15.102 |
| w18 | 102 | 0.021307 | -14.656 |
| w19 | 94 | 0.024439 | -9.811 |
| w20 | 105 | 0.059229 | 0.472 |
| w21 | 108 | -0.054153 | -21.433 |
| w22 | 113 | 0.173084 | 33.965 |
| w23 | 100 | -0.04736 | -29.946 |
| w24 | 93 | 0.118288 | 23.965 |
| w25 | 100 | -0.052643 | -24.66 |
| w26 | 98 | -0.098908 | -36.315 |
| w27 | 93 | 0.062823 | 11.901 |
| w28 | 97 | -0.031784 | -19.025 |
| w29 | 107 | 0.118121 | 10.895 |
| w30 | 89 | -0.108653 | -39.021 |
| w31 | 96 | -0.129007 | -36.296 |
| w32 | 97 | -0.181231 | -58.502 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 99 | -0.044094 | -22.129 |
| w7 | 99 | -0.082223 | -26.201 |
| w8 | 94 | -0.013362 | -12.049 |
| w9 | 94 | -0.113714 | -33.937 |
| w10 | 113 | 0.098789 | 3.179 |
| w11 | 110 | 0.043206 | -4.21 |
| w12 | 91 | 0.143152 | 39.492 |
| w13 | 95 | -0.115888 | -33.198 |
| w14 | 99 | 0.087872 | 12.413 |
| w15 | 91 | -0.025246 | -14.966 |
| w16 | 101 | -0.144656 | -40.203 |
| w17 | 98 | 0.085278 | 3.258 |
| w18 | 89 | -0.257937 | -50.821 |
| w19 | 87 | -0.018425 | -13.539 |
| w20 | 111 | 0.043667 | 1.345 |
| w21 | 92 | -0.144822 | -33.326 |
| w22 | 104 | 0.029021 | -6.177 |
| w23 | 99 | 0.003805 | -7.79 |
| w24 | 103 | 0.081941 | 11.403 |
| w25 | 80 | -0.189596 | -39.509 |
| w26 | 95 | -0.024453 | -17.951 |
| w27 | 99 | 0.059718 | 21.319 |
| w28 | 91 | -0.199286 | -40.407 |
| w29 | 88 | 0.064872 | 7.458 |
| w30 | 96 | -0.043229 | -29.149 |
| w31 | 94 | 0.012952 | -3.924 |
| w32 | 101 | -0.00865 | -8.258 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 104 | 0.110946 | 20.33 |
| w23 | 90 | 0.011503 | -11.335 |
| w24 | 93 | 0.103147 | -9.54 |
| w25 | 91 | -0.031889 | -15.784 |
| w26 | 90 | -0.052373 | -20.459 |
| w27 | 95 | -0.059268 | -21.387 |
| w28 | 96 | -0.005438 | -11.21 |
| w29 | 95 | 0.091582 | 17.063 |
| w30 | 84 | -0.105798 | -23.629 |
| w31 | 104 | -0.119243 | -40.682 |
| w32 | 93 | 0.006013 | -6.535 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 103 | -0.022917 | -20.802 |
| w19 | 92 | -0.079908 | -20.879 |
| w20 | 87 | -0.070926 | -21.146 |
| w21 | 81 | -0.133442 | -41.554 |
| w22 | 88 | -0.094546 | -43.706 |
| w23 | 106 | -0.046479 | -25.884 |
| w24 | 109 | 0.00615 | -14.769 |
| w25 | 104 | -0.068038 | -24.941 |
| w26 | 101 | 0.075827 | 2.374 |
| w27 | 85 | 0.055215 | 2.977 |
| w28 | 105 | 0.003953 | -12.7 |
| w29 | 104 | -0.055331 | -23.294 |
| w30 | 80 | -0.11274 | -42.804 |
| w31 | 102 | -0.147336 | -39.076 |
| w32 | 81 | -0.050932 | -34.285 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 92 | -0.227899 | -71.351 |
| w16 | 49 | -0.163898 | -96.683 |
| w17 | 87 | -0.048726 | -2.369 |
| w18 | 106 | -0.052999 | -23.384 |
| w19 | 100 | 0.014293 | -7.592 |
| w20 | 107 | 0.184998 | 41.891 |
| w21 | 95 | 0.099826 | 24.742 |
| w22 | 105 | 0.068273 | 13.14 |
| w23 | 99 | 0.050981 | 0.391 |
| w24 | 97 | 0.030839 | -7.031 |
| w25 | 102 | -0.105645 | -33.044 |
| w26 | 83 | -0.189187 | -33.886 |
| w27 | 97 | 0.234915 | 105.591 |
| w28 | 95 | -0.057183 | -18.354 |
| w29 | 79 | 0.001381 | 1.209 |
| w30 | 86 | -0.13181 | -27.244 |
| w31 | 106 | -0.042798 | -18.935 |
| w32 | 95 | 0.122393 | 25.575 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 107 | -0.031244 | -16.04 |
| w17 | 104 | 0.181467 | 26.388 |
| w18 | 104 | -0.013232 | -14.047 |
| w19 | 101 | -0.009798 | -12.392 |
| w20 | 104 | 0.283246 | 86.092 |
| w21 | 106 | -0.034811 | -28.664 |
| w22 | 105 | 0.057166 | -8.081 |
| w23 | 86 | -0.123619 | -38.815 |
| w24 | 89 | 0.031699 | -11.285 |
| w25 | 97 | -0.049549 | -31.122 |
| w26 | 103 | -0.036579 | -23.075 |
| w27 | 89 | 0.037851 | 64.766 |
| w28 | 104 | -0.023359 | -9.202 |
| w29 | 105 | 0.113976 | 5.317 |
| w30 | 100 | 0.001114 | -17.138 |
| w31 | 110 | -0.022895 | -19.384 |
| w32 | 101 | 0.048926 | -9.865 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 93 | 0.064795 | 4.374 |
| w24 | 106 | -0.017613 | 11.831 |
| w25 | 89 | 0.131865 | 28.655 |
| w26 | 102 | 0.095513 | 9.37 |
| w27 | 107 | -0.112154 | -24.989 |
| w28 | 94 | -0.128347 | -34.204 |
| w29 | 101 | -0.104456 | -32.962 |
| w30 | 89 | 0.041698 | -3.797 |
| w31 | 100 | -0.041824 | -14.903 |
| w32 | 104 | -0.062671 | -22.933 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 55 | 0.188147 | 18.67 |
| w2 | 79 | -0.063133 | -19.897 |
| w3 | 114 | 0.090373 | 13.64 |
| w4 | 99 | -0.044522 | -44.536 |
| w5 | 98 | -0.096723 | -25.445 |
| w6 | 106 | -0.067968 | -34.878 |
| w7 | 101 | -0.007881 | -2.595 |
| w8 | 109 | 0.048284 | 1.929 |
| w9 | 107 | 0.027907 | -7.816 |
| w10 | 97 | 0.015882 | -4.462 |
| w11 | 101 | -0.144099 | -35.152 |
| w12 | 96 | -0.054331 | -19.114 |
| w13 | 101 | 0.110254 | 28.53 |
| w14 | 112 | 0.239509 | 82.504 |
| w15 | 102 | -0.114212 | -30.908 |
| w16 | 102 | -0.092078 | -27.651 |
| w17 | 101 | 0.11021 | 23.577 |
| w18 | 94 | -0.087277 | -28.24 |
| w19 | 106 | -0.02284 | -17.071 |
| w20 | 100 | 0.18613 | 51.488 |
| w21 | 101 | -0.044097 | -22.277 |
| w22 | 109 | -0.243596 | -53.348 |
| w23 | 100 | -0.066447 | -22.147 |
| w24 | 96 | -0.048558 | -23.559 |
| w25 | 94 | 0.050204 | -14.617 |
| w26 | 102 | -0.051949 | -27.009 |
| w27 | 107 | -0.055637 | -30.787 |
| w28 | 94 | 0.016148 | -4.804 |
| w29 | 100 | -0.050148 | -26.551 |
| w30 | 106 | 0.025082 | 0.571 |
| w31 | 105 | -0.079638 | -26.106 |
| w32 | 99 | -0.080857 | -34.784 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 104 | -0.14656 | -49.866 |
| w19 | 99 | 0.072577 | 13.347 |
| w20 | 104 | -0.0165 | -12.272 |
| w21 | 90 | -0.041711 | -24.375 |
| w22 | 107 | 0.059399 | -6.365 |
| w23 | 99 | -0.013935 | -12.827 |
| w24 | 79 | -0.006731 | 2.522 |
| w25 | 86 | -0.0549 | -20.543 |
| w26 | 106 | 0.041393 | -1.247 |
| w27 | 104 | 0.016776 | 2.833 |
| w28 | 88 | 0.105947 | 19.249 |
| w29 | 85 | 0.072123 | 5.588 |
| w30 | 93 | -0.157876 | -39.02 |
| w31 | 100 | -0.055261 | -21.908 |
| w32 | 98 | -0.056042 | -24.219 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 99 | -0.100997 | -28.7 |
| w12 | 96 | -0.03975 | -17.009 |
| w13 | 108 | 0.099513 | 18.789 |
| w14 | 113 | 0.141351 | 32.354 |
| w15 | 97 | -0.078163 | -27.741 |
| w16 | 90 | -0.08528 | -23.922 |
| w17 | 97 | 0.087019 | 14.938 |
| w18 | 98 | 0.025651 | -3.171 |
| w19 | 89 | -0.158453 | -33.537 |
| w20 | 96 | 0.083903 | 8.784 |
| w21 | 110 | -0.108736 | -37.28 |
| w22 | 95 | 0.05706 | -0.723 |
| w23 | 101 | -0.069226 | -31.482 |
| w24 | 94 | 0.001583 | 11.113 |
| w25 | 97 | -0.04247 | -22.088 |
| w26 | 102 | -0.185321 | -46.937 |
| w27 | 97 | 0.144754 | 53.53 |
| w28 | 106 | 0.097171 | 28.895 |
| w29 | 90 | 0.028809 | -1.552 |
| w30 | 101 | -0.123795 | -29.094 |
| w31 | 105 | 0.004215 | -8.383 |
| w32 | 99 | 0.163927 | 28.549 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 99 | 0.041807 | -7.13 |
| w2 | 87 | -0.031928 | -23.125 |
| w3 | 90 | -0.186523 | -43.341 |
| w4 | 82 | -0.165544 | -41.564 |
| w5 | 109 | -0.078316 | -38.111 |
| w6 | 104 | 0.073261 | 18.468 |
| w7 | 103 | 0.010995 | 0.051 |
| w8 | 99 | -0.058357 | -15.83 |
| w9 | 109 | -0.015024 | -22.087 |
| w10 | 101 | 0.093984 | 4.089 |
| w11 | 103 | -0.079078 | -19.88 |
| w12 | 100 | -0.028849 | -9.667 |
| w13 | 112 | 0.141497 | 38.156 |
| w14 | 103 | 0.084149 | 12.754 |
| w15 | 100 | -0.124372 | -37.153 |
| w16 | 99 | -0.004111 | -3.744 |
| w17 | 92 | 0.129225 | 30.17 |
| w18 | 95 | -0.103563 | -25.322 |
| w19 | 87 | -0.026308 | -16.771 |
| w20 | 97 | -0.010077 | -12.441 |
| w21 | 94 | -0.102198 | -22.458 |
| w22 | 101 | 0.113228 | 28.926 |
| w23 | 97 | 0.141029 | 26.436 |
| w24 | 97 | 0.009649 | -0.702 |
| w25 | 107 | 0.000743 | -9.756 |
| w26 | 100 | 0.014837 | -9.617 |
| w27 | 98 | 0.029153 | 5.081 |
| w28 | 100 | -0.005949 | -19.489 |
| w29 | 109 | -0.059635 | -16.577 |
| w30 | 99 | -0.060504 | -20.566 |
| w31 | 102 | 0.008156 | -2.687 |
| w32 | 89 | -0.073357 | -29.301 |


## The regime (common/regime.md, A regime's measures)

29701 coin-days, 29187 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 471 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.1 % | 210 | 37.0 | 48.2 | 9947 | -0.078 % |
| choppy | 23.4 % | 283 | 21.0 | 24.5 | 6788 | -0.073 % |
| falling | 42.6 % | 221 | 47.0 | 57.2 | 12451 | -0.083 % |
| unknown | 0.0 % | 1 | 4.0 | 4.0 | 1 | -0.099 % |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.0 % | 218 | 63.0 | 61.3 | 13058 | -0.080 % |
| agitated | 31.0 % | 177 | 41.0 | 52.0 | 9078 | -0.051 % |
| unknown | 24.1 % | 260 | 19.0 | 27.5 | 7051 | -0.114 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 3037 | -0.130 % |
| rising agitated | 15.8 % | 115 | 28.0 | 40.8 | 4625 | -0.030 % |
| choppy calm | 11.0 % | 154 | 19.0 | 21.2 | 3160 | -0.071 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 1942 | -0.022 % |
| falling calm | 23.5 % | 170 | 27.5 | 41.0 | 6861 | -0.062 % |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 2511 | -0.113 % |
| unknown | 24.1 % | 260 | 19.0 | 27.5 | 7051 | -0.114 % |
