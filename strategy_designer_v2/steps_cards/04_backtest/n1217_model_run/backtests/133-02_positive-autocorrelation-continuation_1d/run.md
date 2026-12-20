# Backtest of 133-02_positive-autocorrelation-continuation_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/133-02_positive-autocorrelation-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 210 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 35 | -0.009149 | -4.367 |
| w8 | 17 | -0.198757 | -11.06 |
| w9 | 67 | -0.007832 | -5.933 |
| w10 | 0 | None | 0.0 |
| w11 | 49 | -0.099437 | -12.771 |
| w12 | 29 | 0.007513 | -1.589 |
| w13 | 16 | -0.072426 | -4.236 |
| w14 | 1 | -0.043738 | -0.222 |
| w15 | 29 | -0.122889 | -12.736 |
| w16 | 76 | -0.111701 | -30.6 |
| w17 | 31 | -0.08355 | -10.88 |
| w18 | 3 | -0.179929 | -0.702 |
| w19 | 42 | -0.047046 | -10.366 |
| w21 | 1 | -0.346715 | -13.003 |
| w22 | 2 | -0.038424 | -0.872 |
| w23 | 3 | 0.00276 | 0.12 |
| w24 | 40 | -0.07204 | -14.136 |
| w25 | 0 | None | 0.0 |
| w26 | 38 | -0.039324 | -6.047 |
| w27 | 86 | 0.274189 | 136.34 |
| w28 | 52 | -0.065462 | -9.111 |
| w29 | 39 | 0.059555 | 10.545 |
| w30 | 34 | -0.131125 | -16.381 |
| w31 | 25 | 0.027741 | 9.168 |
| w32 | 88 | 0.163006 | 51.11 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 15 | 0.032083 | 5.458 |
| w14 | 28 | -0.129998 | -23.777 |
| w15 | 8 | -0.186108 | -8.614 |
| w16 | 0 | None | 0.0 |
| w17 | 29 | -0.086227 | -14.069 |
| w18 | 11 | -0.105487 | -11.227 |
| w19 | 16 | -0.263349 | -11.455 |
| w20 | 10 | 0.017515 | 0.531 |
| w21 | 62 | -0.062097 | -19.623 |
| w22 | 13 | 0.088998 | 11.55 |
| w23 | 4 | -0.165121 | -4.24 |
| w24 | 58 | 0.037876 | 5.088 |
| w25 | 4 | -0.0824 | -3.426 |
| w26 | 47 | -0.100682 | -20.3 |
| w27 | 89 | 0.068404 | 12.195 |
| w28 | 48 | 0.031501 | -2.046 |
| w29 | 106 | 0.117025 | 10.613 |
| w30 | 19 | -0.113581 | -8.69 |
| w31 | 30 | -0.03378 | -8.294 |
| w32 | 49 | -0.160173 | -46.123 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 19 | -0.142768 | -14.859 |
| w7 | 24 | -0.19133 | -13.933 |
| w8 | 20 | -0.118079 | -10.458 |
| w9 | 40 | -0.124124 | -22.599 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 41 | 0.080458 | 14.583 |
| w13 | 15 | -0.114422 | -11.13 |
| w14 | 2 | -0.070995 | -0.446 |
| w15 | 2 | -0.085033 | -3.216 |
| w16 | 14 | -0.095162 | -8.376 |
| w17 | 18 | -0.228754 | -29.9 |
| w18 | 34 | -0.14142 | -18.247 |
| w19 | 58 | 0.04004 | 4.124 |
| w20 | 14 | 0.011814 | 0.79 |
| w21 | 48 | -0.24306 | -26.296 |
| w22 | 19 | -0.049414 | -8.32 |
| w23 | 15 | -0.002931 | -2.25 |
| w24 | 39 | 0.021925 | -2.282 |
| w25 | 33 | -0.131606 | -10.366 |
| w26 | 58 | 0.004722 | -7.393 |
| w27 | 84 | 0.070398 | 24.856 |
| w28 | 53 | -0.114813 | -22.034 |
| w29 | 74 | 0.091271 | 16.057 |
| w30 | 92 | -0.021755 | -20.771 |
| w31 | 77 | 0.044657 | 5.285 |
| w32 | 85 | -0.004842 | -6.74 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 22 | -0.053525 | -5.584 |
| w24 | 45 | -0.008415 | -14.403 |
| w25 | 51 | 0.021244 | -1.124 |
| w26 | 19 | -0.099826 | -6.359 |
| w27 | 35 | -0.000512 | -2.864 |
| w28 | 50 | -0.038803 | -14.787 |
| w29 | 64 | 0.140165 | 36.308 |
| w30 | 55 | -0.115193 | -18.397 |
| w31 | 10 | -0.117237 | -11.938 |
| w32 | 44 | 0.06578 | 7.944 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | -0.202278 | -10.634 |
| w19 | 28 | -0.120129 | -14.262 |
| w20 | 54 | -0.064534 | -15.439 |
| w21 | 13 | -0.379031 | -19.84 |
| w22 | 33 | -0.104969 | -39.429 |
| w23 | 60 | -0.005137 | -7.595 |
| w24 | 55 | -0.050113 | -13.472 |
| w25 | 13 | -0.164007 | -15.245 |
| w26 | 8 | -0.003181 | -0.729 |
| w27 | 78 | 0.04868 | 2.001 |
| w28 | 52 | 0.010935 | -6.132 |
| w29 | 82 | -0.048399 | -20.278 |
| w30 | 19 | -0.140885 | -17.325 |
| w31 | 7 | -0.36096 | -17.489 |
| w32 | 44 | -0.017916 | -11.355 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | -0.31767 | -34.117 |
| w16 | 34 | -0.186028 | -91.945 |
| w17 | 35 | -0.122847 | -8.999 |
| w18 | 2 | -0.436429 | -15.553 |
| w19 | 28 | -0.070497 | -13.898 |
| w20 | 0 | None | 0.0 |
| w21 | 41 | 0.191618 | 45.824 |
| w22 | 3 | -0.013756 | -0.743 |
| w23 | 3 | -0.162911 | -10.233 |
| w24 | 30 | -0.024216 | -2.626 |
| w25 | 6 | -0.004073 | 1.049 |
| w26 | 53 | -0.08227 | -11.15 |
| w27 | 77 | 0.260441 | 125.322 |
| w28 | 46 | -0.067344 | -10.976 |
| w29 | 39 | 0.086033 | 25.659 |
| w30 | 44 | -0.097791 | -13.752 |
| w31 | 28 | -0.000208 | -1.264 |
| w32 | 83 | 0.132409 | 32.218 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 22 | -0.006382 | -4.23 |
| w18 | 8 | -0.14378 | -9.678 |
| w19 | 49 | -0.069069 | -10.387 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.347639 | -16.052 |
| w22 | 0 | -0.001806 | 0.0 |
| w23 | 27 | -0.18965 | -18.105 |
| w24 | 2 | 0.043529 | 1.221 |
| w25 | 8 | 0.074149 | 1.379 |
| w26 | 75 | 0.023887 | -6.864 |
| w27 | 62 | 0.074024 | 81.772 |
| w28 | 17 | -0.041856 | -4.584 |
| w29 | 0 | 0.093583 | 0.0 |
| w30 | 1 | -0.046157 | -0.222 |
| w31 | 9 | -0.086737 | -5.94 |
| w32 | 59 | 0.126565 | 7.597 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 39 | 0.084364 | 9.684 |
| w24 | 64 | 0.008252 | 27.013 |
| w25 | 5 | -0.032495 | -0.949 |
| w26 | 36 | 0.113792 | 12.185 |
| w27 | 75 | -0.087936 | -17.314 |
| w28 | 63 | -0.120515 | -27.324 |
| w29 | 66 | -0.013089 | -9.655 |
| w30 | 67 | 0.105927 | 19.927 |
| w31 | 20 | -0.044298 | -6.417 |
| w32 | 82 | -0.029309 | -10.723 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | -0.118722 | -1.034 |
| w2 | 48 | -0.006747 | -5.077 |
| w3 | 0 | None | 0.0 |
| w4 | 1 | -0.073464 | -2.281 |
| w5 | 40 | -0.111883 | -21.425 |
| w6 | 20 | -0.043402 | -8.838 |
| w7 | 35 | -0.112768 | -11.355 |
| w8 | 0 | None | 0.0 |
| w9 | 3 | -0.144936 | -2.34 |
| w10 | 11 | -0.035356 | -6.038 |
| w11 | 52 | -0.066978 | -15.376 |
| w12 | 47 | -0.087621 | -16.801 |
| w13 | 1 | -0.355445 | -11.417 |
| w14 | 0 | None | 0.0 |
| w15 | 31 | -0.097297 | -12.124 |
| w16 | 77 | -0.059215 | -18.184 |
| w17 | 28 | -0.070122 | -14.457 |
| w18 | 69 | 0.000847 | -5.717 |
| w19 | 45 | -0.070776 | -15.447 |
| w20 | 0 | -0.096046 | 0.0 |
| w21 | 39 | -0.076953 | -16.087 |
| w22 | 85 | -0.192985 | -40.159 |
| w23 | 20 | -0.015234 | -2.229 |
| w24 | 44 | -0.062416 | -14.508 |
| w25 | 7 | -0.051805 | -13.067 |
| w26 | 4 | -0.240774 | -10.098 |
| w27 | 39 | -0.056847 | -20.825 |
| w28 | 69 | 0.039354 | 0.943 |
| w29 | 21 | -0.132146 | -14.231 |
| w30 | 46 | -0.031577 | -6.098 |
| w31 | 17 | -0.079529 | -11.932 |
| w32 | 60 | -0.01256 | -9.139 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 69 | -0.042674 | -15.107 |
| w19 | 83 | 0.073109 | 13.423 |
| w20 | 25 | -0.092164 | -4.876 |
| w21 | 1 | -0.335834 | -12.977 |
| w22 | 6 | -0.060256 | -3.979 |
| w23 | 5 | 0.051381 | 2.148 |
| w24 | 68 | -0.001122 | 4.373 |
| w25 | 11 | -0.162184 | -8.385 |
| w26 | 86 | 0.053922 | 5.063 |
| w27 | 51 | 0.024922 | 4.906 |
| w28 | 39 | -0.061319 | -14.557 |
| w29 | 45 | 0.046595 | 2.841 |
| w30 | 31 | -0.121439 | -13.332 |
| w31 | 29 | -0.068348 | -12.626 |
| w32 | 88 | -0.027792 | -17.351 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 210 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 10 | -0.223085 | -9.952 |
| w12 | 57 | -0.095771 | -18.371 |
| w13 | 1 | -0.242602 | -11.823 |
| w14 | 0 | None | 0.0 |
| w15 | 24 | -0.022667 | -4.371 |
| w16 | 21 | -0.063152 | -5.719 |
| w17 | 18 | -0.048723 | -10.911 |
| w18 | 29 | -0.099512 | -7.685 |
| w19 | 48 | -0.089387 | -19.958 |
| w20 | 0 | -0.09859 | 0.0 |
| w21 | 1 | -0.408205 | -16.754 |
| w22 | 31 | -0.056401 | -8.394 |
| w23 | 18 | -0.136071 | -13.516 |
| w24 | 73 | 0.012727 | 13.428 |
| w25 | 8 | -0.170513 | -6.325 |
| w26 | 26 | -0.140169 | -16.368 |
| w27 | 82 | 0.154251 | 60.932 |
| w28 | 55 | 0.097946 | 26.305 |
| w29 | 50 | 0.04604 | 5.319 |
| w30 | 72 | -0.048889 | -11.819 |
| w31 | 31 | -0.060048 | -10.6 |
| w32 | 70 | 0.266872 | 88.76 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | -0.109267 | -12.308 |
| w2 | 45 | 0.008936 | 3.323 |
| w3 | 21 | -0.178307 | -14.661 |
| w4 | 71 | -0.077096 | -17.548 |
| w5 | 15 | -0.091365 | -11.911 |
| w6 | 39 | 0.159589 | 43.741 |
| w7 | 36 | -0.018923 | -2.627 |
| w8 | 9 | -0.08281 | -3.064 |
| w9 | 55 | -0.058552 | -23.84 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.076497 | -2.962 |
| w12 | 93 | -0.023423 | -8.423 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | -0.14693 | -5.688 |
| w16 | 31 | 0.028135 | 2.561 |
| w17 | 4 | -0.23988 | -6.805 |
| w18 | 64 | -0.04301 | -12.796 |
| w19 | 50 | 0.018405 | -2.906 |
| w20 | 33 | -0.065178 | -10.479 |
| w21 | 10 | -0.285924 | -17.245 |
| w22 | 94 | 0.117793 | 34.521 |
| w23 | 15 | 0.067286 | 7.573 |
| w24 | 53 | -0.03207 | -5.671 |
| w25 | 6 | -0.175966 | -12.408 |
| w26 | 21 | 0.012918 | 0.514 |
| w27 | 67 | 0.069554 | 14.647 |
| w28 | 12 | -0.25839 | -18.429 |
| w29 | 45 | -0.062295 | -10.286 |
| w30 | 56 | -0.020494 | -6.128 |
| w31 | 18 | 0.024752 | 3.013 |
| w32 | 63 | 0.033883 | 0.488 |


## The regime (common/regime.md, A regime's measures)

29701 coin-days, 9880 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 471 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.1 % | 210 | 37.0 | 48.2 | 3312 | -0.102 % |
| choppy | 23.4 % | 283 | 21.0 | 24.5 | 2478 | -0.134 % |
| falling | 42.6 % | 221 | 47.0 | 57.2 | 4090 | -0.048 % |
| unknown | 0.0 % | 1 | 4.0 | 4.0 | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.0 % | 218 | 63.0 | 61.3 | 4444 | -0.043 % |
| agitated | 31.0 % | 177 | 41.0 | 52.0 | 2974 | -0.069 % |
| unknown | 24.1 % | 260 | 19.0 | 27.5 | 2462 | -0.190 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 950 | -0.166 % |
| rising agitated | 15.8 % | 115 | 28.0 | 40.8 | 1663 | -0.007 % |
| choppy calm | 11.0 % | 154 | 19.0 | 21.2 | 1151 | -0.088 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 649 | -0.113 % |
| falling calm | 23.5 % | 170 | 27.5 | 41.0 | 2343 | 0.028 % |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 662 | -0.184 % |
| unknown | 24.1 % | 260 | 19.0 | 27.5 | 2462 | -0.190 % |
