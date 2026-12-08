# Backtest of 114-01_month-end-volume-lifts-start_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-01_month-end-volume-lifts-start_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | -0.007602 | 0.0 |
| w9 | 0 | 0.006356 | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | -0.038259 | -0.513 |
| w13 | 0 | -0.016041 | 0.0 |
| w14 | 2 | 0.161748 | -0.45 |
| w15 | 1 | -0.175247 | -1.018 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | 0.017304 | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.038662 | -0.405 |
| w20 | 0 | -0.139932 | 0.0 |
| w21 | 1 | -0.057663 | -0.778 |
| w22 | 0 | 0.018858 | 0.0 |
| w23 | 3 | -0.070547 | -0.328 |
| w24 | 1 | None | -0.039 |
| w25 | 2 | 0.055616 | 16.071 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.063842 | -1.426 |
| w28 | 2 | -0.025534 | 0.444 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.084384 | 2.199 |
| w31 | 2 | -0.004338 | 0.546 |
| w32 | 1 | -0.054791 | -7.476 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | None | -0.015 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.069272 | -0.043 |
| w16 | 0 | -0.137919 | 0.0 |
| w17 | 1 | None | -0.04 |
| w18 | 2 | -0.044909 | -0.375 |
| w19 | 0 | 0.027155 | 0.0 |
| w20 | 0 | 0.015008 | 0.0 |
| w21 | 0 | -0.04302 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.120657 | 2.437 |
| w24 | 1 | -0.026436 | -0.927 |
| w25 | 2 | 0.086146 | 1.919 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.057398 | -1.793 |
| w29 | 0 | -0.042731 | 0.0 |
| w30 | 1 | None | -0.026 |
| w31 | 2 | -0.089 | 0.841 |
| w32 | 1 | -0.071817 | -2.123 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 2 | 0.034588 | 1.336 |
| w7 | 0 | None | 0.0 |
| w8 | 3 | -0.013562 | 1.045 |
| w9 | 0 | 0.050192 | 0.0 |
| w10 | 2 | 0.161977 | 4.187 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | -0.025974 | -0.259 |
| w13 | 4 | 0.010561 | 0.196 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.097621 | -0.837 |
| w16 | 2 | 0.009012 | 0.568 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | -0.054288 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.047862 | -1.383 |
| w23 | 5 | -0.016284 | 0.566 |
| w24 | 0 | -0.039534 | 0.0 |
| w25 | 0 | -0.076762 | 0.0 |
| w26 | 1 | None | -0.047 |
| w27 | 0 | 0.151337 | 0.0 |
| w28 | 2 | 0.065463 | 0.03 |
| w29 | 2 | 0.189883 | 1.623 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.234341 | -3.519 |
| w32 | 2 | -0.148149 | -0.461 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | None | -0.039 |
| w18 | 1 | -0.020644 | -0.03 |
| w19 | 2 | 0.102211 | 2.03 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.18972 | 1.164 |
| w24 | 2 | 0.190352 | 2.914 |
| w25 | 2 | 0.179333 | 3.052 |
| w26 | 0 | -0.019891 | 0.0 |
| w27 | 3 | -0.052769 | 1.864 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.07533 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.053695 | -1.24 |
| w32 | 0 | None | 0.0 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.045947 | 0.304 |
| w18 | 0 | -0.106239 | 0.0 |
| w19 | 3 | 0.082888 | 0.684 |
| w20 | 1 | -0.135553 | -2.638 |
| w21 | 1 | None | -0.024 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | None | -0.028 |
| w24 | 3 | 0.057223 | -0.531 |
| w25 | 2 | 0.020959 | 5.736 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.075604 | -0.446 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.006175 | 0.077 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.065684 | 0.142 |
| w32 | 1 | 0.052377 | -0.068 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | None | -0.007 |
| w16 | 1 | -0.029061 | 0.01 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | -0.046511 | 0.0 |
| w19 | 1 | 0.014544 | -0.015 |
| w20 | 0 | 0.005831 | 0.0 |
| w21 | 3 | 0.171275 | 0.146 |
| w22 | 1 | -0.055963 | -0.972 |
| w23 | 2 | 0.098341 | 0.949 |
| w24 | 4 | 0.015271 | -0.631 |
| w25 | 2 | 0.296936 | 7.203 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.039656 | -0.816 |
| w28 | 2 | 0.049361 | -0.3 |
| w29 | 2 | 0.043873 | 0.033 |
| w30 | 1 | None | -0.022 |
| w31 | 3 | -0.004096 | 0.389 |
| w32 | 2 | 0.014743 | 2.178 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.061967 | -1.855 |
| w22 | 0 | -0.098813 | 0.0 |
| w23 | 2 | 0.006583 | 0.278 |
| w24 | 4 | 0.13782 | 3.042 |
| w25 | 2 | 0.085 | 0.925 |
| w26 | 0 | 0.005968 | 0.0 |
| w27 | 0 | -0.001352 | 0.0 |
| w28 | 2 | -0.032129 | -1.014 |
| w29 | 0 | -0.103442 | 0.0 |
| w30 | 0 | -0.052979 | 0.0 |
| w31 | 4 | -0.051178 | -0.555 |
| w32 | 0 | -0.063372 | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 2 | 0.068142 | 0.544 |
| w3 | 2 | -0.044834 | -3.167 |
| w4 | 2 | 0.110022 | 5.156 |
| w5 | 1 | -0.067106 | -0.242 |
| w6 | 2 | 0.069608 | 1.353 |
| w7 | 0 | -0.05093 | 0.0 |
| w8 | 0 | 0.006857 | 0.0 |
| w9 | 0 | 0.078301 | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | 0.022974 | 0.0 |
| w12 | 1 | -0.065362 | -0.941 |
| w13 | 2 | 0.004158 | -0.279 |
| w14 | 2 | 0.278542 | 3.882 |
| w15 | 1 | -0.113573 | -0.018 |
| w16 | 0 | -0.143169 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.020843 | -2.315 |
| w19 | 2 | 0.048659 | -0.378 |
| w20 | 0 | -0.100661 | 0.0 |
| w21 | 1 | -0.024413 | -0.097 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.016666 | 0.415 |
| w24 | 2 | 0.132042 | -0.263 |
| w25 | 2 | 0.069709 | 0.951 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.003891 | 0.0 |
| w28 | 2 | -0.025672 | -0.441 |
| w29 | 2 | -0.00963 | 0.299 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.172147 | -2.804 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | -0.030029 | 0.0 |
| w12 | 1 | -0.04621 | -0.042 |
| w13 | 1 | None | -0.01 |
| w14 | 2 | 0.060609 | 2.653 |
| w15 | 0 | -0.162526 | 0.0 |
| w16 | 0 | -0.039392 | 0.0 |
| w17 | 0 | -0.014563 | 0.0 |
| w18 | 1 | None | -0.017 |
| w19 | 1 | None | -0.027 |
| w20 | 1 | -0.181583 | -1.592 |
| w21 | 0 | -0.018331 | 0.0 |
| w22 | 1 | -0.051567 | -0.373 |
| w23 | 3 | 0.057514 | 0.945 |
| w24 | 4 | 0.137278 | 4.602 |
| w25 | 2 | 0.215094 | 2.897 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.096793 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.052745 | -1.036 |
| w32 | 0 | -0.162735 | 0.0 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.124622 | -0.537 |
| w16 | 5 | -0.099377 | 1.129 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.047803 | -0.458 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | -0.035779 | 0.0 |
| w22 | 0 | 0.042903 | 0.0 |
| w23 | 2 | 0.061973 | 0.32 |
| w24 | 2 | 0.141401 | 0.021 |
| w25 | 0 | 0.029018 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.004361 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | 0.029551 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.051616 | -0.245 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.065232 | -0.791 |
| w19 | 3 | 0.058458 | 1.413 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | -0.004236 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.087239 | -1.002 |
| w24 | 4 | 0.156009 | 1.989 |
| w25 | 2 | 0.205328 | 1.278 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.031767 | -1.263 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | None | -0.046 |
| w31 | 2 | -0.042634 | -0.681 |
| w32 | 0 | 0.011609 | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 145 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.045213 | -0.465 |
| w23 | 2 | 0.0774 | 1.639 |
| w24 | 1 | -0.03447 | -3.151 |
| w25 | 2 | -0.002938 | -0.201 |
| w26 | 0 | -0.016568 | 0.0 |
| w27 | 1 | -0.022054 | -1.169 |
| w28 | 1 | -0.157763 | -2.058 |
| w29 | 2 | 0.035596 | 0.159 |
| w30 | 0 | -0.170898 | 0.0 |
| w31 | 5 | -0.030496 | -2.273 |
| w32 | 0 | -0.059776 | 0.0 |


## The regime (common/regime.md, A regime's measures)

28246 coin-days, 390 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 415 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 188 | 36.0 | 49.7 | 119 | 0.370 % |
| choppy | 21.3 % | 245 | 21.0 | 24.6 | 84 | 0.064 % |
| falling | 45.1 % | 210 | 60.5 | 60.7 | 187 | -0.062 % |
| unknown | 0.5 % | 4 | 30.0 | 32.5 | 0 | - |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.3 % | 200 | 58.5 | 61.2 | 210 | 0.034 % |
| agitated | 29.7 % | 162 | 45.5 | 51.7 | 76 | 0.285 % |
| unknown | 27.0 % | 241 | 19.0 | 31.7 | 104 | 0.087 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 30 | 0.237 % |
| rising agitated | 13.8 % | 99 | 31.0 | 39.5 | 48 | 0.552 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 51 | 0.034 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 0 | - |
| falling calm | 23.5 % | 156 | 30.0 | 42.5 | 129 | -0.013 % |
| falling agitated | 10.4 % | 85 | 32.0 | 34.7 | 28 | -0.175 % |
| unknown | 27.0 % | 241 | 19.0 | 31.7 | 104 | 0.087 % |
