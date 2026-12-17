# Backtest of 133-02_much-tested-high-gives-way_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-02_much-tested-high-gives-way_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 17 | -0.021092 | 20.14 |
| w2 | 3 | -0.047085 | -11.664 |
| w3 | 20 | -0.121144 | -27.819 |
| w4 | 27 | -0.115544 | -3.098 |
| w5 | 2 | 0.093578 | 15.656 |
| w6 | 4 | 0.058152 | 9.685 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | -0.098504 | -4.307 |
| w9 | 1 | 0.00985 | -7.853 |
| w10 | 9 | 0.230102 | 39.497 |
| w11 | 5 | 0.014219 | -17.476 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 13 | 0.033127 | 15.082 |
| w15 | 2 | 0.110988 | -2.264 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.0703 | 13.825 |
| w18 | 9 | 0.171004 | 13.359 |
| w19 | 8 | -0.044088 | -14.824 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | -0.001653 | -3.564 |
| w22 | 10 | 0.111918 | 14.11 |
| w23 | 11 | -0.116252 | -26.645 |
| w24 | 18 | 0.127241 | 23.323 |
| w25 | 17 | -0.108745 | -3.263 |
| w26 | 4 | -0.100429 | -19.788 |
| w27 | 10 | -0.0076 | 33.554 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.095549 | 12.876 |
| w30 | 3 | -0.128779 | -30.659 |
| w31 | 9 | 0.010937 | -8.156 |
| w32 | 12 | 0.001288 | -9.356 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.053035 | -13.142 |
| w17 | 6 | -0.042453 | -8.222 |
| w18 | 13 | -0.111071 | -11.308 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.101116 | -2.092 |
| w22 | 5 | 0.047404 | 11.405 |
| w23 | 1 | 0.093561 | -1.636 |
| w24 | 4 | 0.051671 | 26.872 |
| w25 | 6 | 0.145492 | 19.714 |
| w26 | 2 | 0.094364 | 18.706 |
| w27 | 18 | -0.056895 | 19.474 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.057461 | -12.086 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.024299 | -43.467 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | -0.054259 | 28.325 |
| w11 | 4 | -0.122874 | -9.948 |
| w12 | 10 | -0.071442 | -14.222 |
| w13 | 7 | -0.005338 | 11.044 |
| w14 | 16 | -0.049569 | 7.699 |
| w15 | 2 | 0.061904 | 6.917 |
| w16 | 6 | 0.062 | 39.008 |
| w17 | 11 | 0.080856 | 30.188 |
| w18 | 12 | -0.06947 | -18.829 |
| w19 | 1 | -0.073052 | -10.634 |
| w20 | 3 | -0.02169 | 1.244 |
| w21 | 15 | 0.031455 | 3.15 |
| w22 | 15 | -0.013607 | -5.733 |
| w23 | 18 | 0.011021 | -8.977 |
| w24 | 18 | -0.061069 | 12.216 |
| w25 | 8 | 0.025606 | -50.718 |
| w26 | 16 | 0.026651 | 14.199 |
| w27 | 23 | -0.041791 | 1.036 |
| w28 | 17 | -0.069219 | 21.508 |
| w29 | 5 | -0.055908 | -5.937 |
| w30 | 7 | -0.008771 | 13.278 |
| w31 | 5 | 0.018442 | -19.711 |
| w32 | 8 | 0.099193 | 24.966 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.391572 | -25.119 |
| w18 | 2 | 0.135397 | -1.348 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.074148 | -2.026 |
| w22 | 6 | 0.003796 | -14.138 |
| w23 | 2 | -0.076504 | -16.871 |
| w24 | 1 | 0.094776 | 3.924 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.06359 | -32.949 |
| w27 | 9 | -0.083294 | 18.102 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.02898 | -8.892 |
| w32 | 10 | 0.003245 | -1.18 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.02922 | -4.003 |
| w21 | 6 | 0.014224 | -6.833 |
| w22 | 12 | 0.036335 | 3.589 |
| w23 | 2 | -0.013229 | -3.571 |
| w24 | 4 | 0.11902 | 19.698 |
| w25 | 2 | 0.026332 | 7.09 |
| w26 | 1 | -0.111628 | -15.318 |
| w27 | 9 | -0.045719 | 16.554 |
| w28 | 1 | -0.262841 | -10.382 |
| w29 | 11 | -0.094723 | -16.294 |
| w30 | 10 | -0.041462 | -37.3 |
| w31 | 1 | -0.025077 | -5.824 |
| w32 | 9 | 0.036543 | -6.681 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | -0.030907 | 58.946 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.010189 | 74.3 |
| w22 | 10 | 0.098333 | -17.646 |
| w23 | 17 | 0.099887 | -9.907 |
| w24 | 5 | 0.053781 | 9.352 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.105928 | -14.241 |
| w27 | 6 | 0.0218 | 19.299 |
| w28 | 4 | -0.030014 | -12.641 |
| w29 | 7 | 0.026632 | 31.757 |
| w30 | 1 | -0.143234 | -27.855 |
| w31 | 7 | 0.005238 | 5.274 |
| w32 | 6 | -0.015738 | 6.964 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 4 | 0.058981 | 11.103 |
| w3 | 14 | 0.04941 | -1.291 |
| w4 | 2 | 0.049711 | 13.13 |
| w5 | 2 | 0.004311 | 4.987 |
| w6 | 3 | -0.064049 | -1.921 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.1175 | -4.066 |
| w11 | 2 | -0.007852 | -6.926 |
| w12 | 15 | 0.093668 | -7.514 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.029932 | 25.691 |
| w15 | 5 | -0.007507 | 2.494 |
| w16 | 2 | 0.045403 | 10.485 |
| w17 | 2 | 0.043357 | 4.08 |
| w18 | 6 | 0.000717 | -8.958 |
| w19 | 2 | -0.094458 | -8.347 |
| w20 | 2 | -0.10274 | -30.2 |
| w21 | 9 | -0.214847 | -9.209 |
| w22 | 24 | 0.139696 | 39.575 |
| w23 | 40 | -0.050913 | -13.525 |
| w24 | 14 | 0.05464 | 22.159 |
| w25 | 3 | 0.037182 | -7.091 |
| w26 | 7 | -0.028438 | -4.22 |
| w27 | 7 | -0.047704 | -3.166 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.101114 | 10.938 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | 0.072474 | -20.504 |
| w32 | 15 | -0.003371 | 15.072 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 180 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | -0.000577 | -3.271 |
| w11 | 3 | 0.307508 | 33.224 |
| w12 | 5 | -0.003154 | -3.096 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | -0.044819 | 26.732 |
| w15 | 9 | 0.078147 | -0.071 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.114886 | -14.932 |
| w19 | 6 | -0.014769 | -11.079 |
| w21 | 3 | -0.002053 | 21.716 |
| w22 | 9 | 0.018729 | -1.553 |
| w23 | 4 | 0.129625 | 66.294 |
| w24 | 23 | 0.06568 | 30.027 |
| w25 | 16 | -0.243124 | -1.616 |
| w26 | 5 | -0.115587 | 28.572 |
| w27 | 7 | -0.088544 | -8.461 |
| w28 | 1 | -0.051759 | -5.643 |
| w29 | 4 | -0.028083 | 18.674 |
| w30 | 2 | -0.048185 | -8.241 |
| w31 | 11 | -0.034859 | -19.842 |
| w32 | 3 | -0.028838 | -1.904 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | -0.008392 | -19.101 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | 0.015179 | 0.569 |
| w16 | 6 | 0.108867 | 64.857 |
| w17 | 5 | 0.050101 | 0.649 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.084171 | -16.086 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | -0.1323 | -8.143 |
| w22 | 9 | 0.066784 | 17.241 |
| w23 | 2 | -0.049066 | -6.881 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.087709 | 20.617 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.073287 | -5.074 |
| w28 | 2 | -0.076691 | -18.55 |
| w29 | 11 | -0.060186 | -19.473 |
| w30 | 4 | -0.016639 | -18.262 |
| w31 | 2 | 0.078786 | 9.174 |
| w32 | 6 | -0.022792 | 1.768 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | -0.108765 | -21.901 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.105937 | -21.037 |
| w22 | 1 | -0.051023 | -9.002 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.104462 | -11.496 |
| w25 | 3 | -0.025488 | 4.352 |
| w26 | 8 | 0.089672 | -8.46 |
| w27 | 8 | 0.093246 | 14.451 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.073638 | -2.157 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.03651 | 7.706 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.009119 | -9.008 |
| w23 | 3 | 0.000686 | -4.121 |
| w24 | 7 | -0.027479 | -10.722 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.099658 | 19.482 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.024026 | 15.286 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.07261 | 11.817 |
| w32 | 2 | 0.08076 | 12.886 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.004947 | 37.769 |
| w23 | 4 | -0.016117 | 8.45 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.030267 | 27.864 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.024799 | -3.565 |
| w28 | 4 | 0.134839 | 6.004 |
| w29 | 17 | 0.094719 | 4.054 |
| w30 | 3 | 0.09638 | -13.543 |
| w31 | 9 | -0.082716 | -18.967 |
| w32 | 10 | 0.038789 | 6.16 |


## The regime (common/regime.md, A regime's measures)

29336 coin-days, 4103 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 444 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 190 | 35.0 | 46.0 | 1118 | -0.078 % |
| choppy | 23.5 % | 268 | 22.0 | 25.7 | 1079 | 0.194 % |
| falling | 46.7 % | 226 | 61.0 | 60.6 | 1906 | 0.167 % |
| unknown | 0.1 % | 1 | 21.0 | 21.0 | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 215 | 63.0 | 60.9 | 2406 | 0.132 % |
| agitated | 30.2 % | 172 | 41.5 | 51.6 | 991 | 0.055 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 706 | 0.097 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 99 | 16.0 | 23.5 | 492 | -0.053 % |
| rising agitated | 13.6 % | 104 | 28.0 | 38.4 | 342 | 0.236 % |
| choppy calm | 10.9 % | 146 | 19.0 | 21.9 | 679 | 0.192 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 264 | 0.044 % |
| falling calm | 25.8 % | 170 | 31.0 | 44.5 | 1235 | 0.173 % |
| falling agitated | 10.6 % | 91 | 33.0 | 34.2 | 385 | -0.099 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 706 | 0.097 % |
