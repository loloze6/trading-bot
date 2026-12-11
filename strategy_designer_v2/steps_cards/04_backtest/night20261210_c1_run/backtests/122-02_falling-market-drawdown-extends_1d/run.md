# Backtest of 122-02_falling-market-drawdown-extends_1d

- Plan: `../../../../03_test_plan/night20261210_c1_run/plans/122-02_falling-market-drawdown-extends_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | -0.209813 | -18.296 |
| w8 | 13 | -0.108426 | 12.314 |
| w9 | 14 | -0.129406 | -41.478 |
| w10 | 15 | -0.068699 | 2.485 |
| w11 | 11 | -0.038771 | -37.056 |
| w12 | 26 | 0.033644 | 17.583 |
| w13 | 16 | -0.124688 | -36.918 |
| w14 | 13 | 0.01816 | -18.727 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.041291 | -9.16 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | 0.003298 | 11.208 |
| w21 | 0 | -0.174303 | 0.0 |
| w22 | 15 | -0.188497 | -54.101 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.097803 | -20.379 |
| w26 | 19 | -0.030683 | -29.88 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.027083 | -20.627 |
| w30 | 6 | -0.006629 | 9.113 |
| w31 | 17 | -0.042898 | 10.606 |
| w32 | 26 | 0.109144 | 15.673 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 18 | -0.155537 | -1.391 |
| w13 | 11 | -0.105506 | -38.58 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.133153 | -9.782 |
| w19 | 14 | -0.030193 | 16.387 |
| w20 | 15 | -0.022017 | 18.777 |
| w21 | 16 | -0.133865 | 24.948 |
| w22 | 8 | -0.227779 | -40.653 |
| w23 | 7 | -0.13486 | -10.855 |
| w24 | 9 | 0.155753 | -7.705 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.175147 | -6.743 |
| w27 | 27 | 0.047757 | -62.712 |
| w28 | 2 | -0.038053 | -2.663 |
| w29 | 18 | -0.029138 | -17.388 |
| w30 | 9 | 0.06341 | 45.749 |
| w31 | 14 | -0.13743 | 6.105 |
| w32 | 24 | 0.094996 | 29.569 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.107855 | -13.792 |
| w8 | 17 | -0.074467 | 4.398 |
| w9 | 23 | -0.060181 | 32.544 |
| w10 | 13 | 0.113438 | 4.646 |
| w11 | 9 | -0.036681 | -22.955 |
| w12 | 13 | -0.208344 | 10.341 |
| w13 | 10 | -0.108232 | -44.115 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.013567 | -1.392 |
| w18 | 8 | -0.073508 | -17.342 |
| w19 | 10 | -0.151111 | -25.797 |
| w20 | 12 | 0.001761 | 17.018 |
| w21 | 15 | -0.156429 | 10.339 |
| w22 | 24 | -0.01959 | -1.513 |
| w23 | 24 | -0.066892 | 14.174 |
| w24 | 14 | -0.067622 | -14.576 |
| w25 | 7 | -0.019275 | -0.876 |
| w26 | 14 | -0.135053 | -50.641 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.120008 | -4.462 |
| w29 | 7 | -0.079721 | -9.67 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.12778 | -10.358 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 15 | 0.070602 | 30.811 |
| w21 | 12 | -0.153983 | -2.912 |
| w22 | 6 | 0.001604 | -13.449 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | -0.068058 | -4.654 |
| w27 | 22 | -0.165177 | -37.374 |
| w28 | 6 | -0.041644 | 13.538 |
| w29 | 20 | -0.045293 | -17.137 |
| w30 | 5 | 0.012569 | 28.905 |
| w31 | 17 | -0.036803 | 2.723 |
| w32 | 0 | -0.125406 | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 12 | -0.116718 | 7.094 |
| w19 | 12 | 0.071132 | 35.441 |
| w20 | 15 | 0.135939 | 45.349 |
| w21 | 19 | -0.059526 | 19.974 |
| w22 | 6 | -0.100854 | -27.758 |
| w23 | 15 | -0.040838 | 7.412 |
| w24 | 16 | 0.100931 | -18.877 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | -0.146011 | -0.88 |
| w27 | 22 | -0.051712 | -29.405 |
| w28 | 7 | -0.066942 | 2.569 |
| w29 | 31 | -0.139737 | -8.608 |
| w30 | 16 | -0.152788 | -17.111 |
| w31 | 13 | -0.137649 | 3.957 |
| w32 | 17 | 0.017459 | 13.271 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.013287 | -4.989 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.07171 | 3.504 |
| w19 | 16 | -0.14763 | 1.163 |
| w20 | 20 | 0.041155 | 33.24 |
| w21 | 11 | 0.021953 | -11.727 |
| w22 | 6 | -0.070587 | -14.345 |
| w23 | 13 | -0.038037 | 1.101 |
| w24 | 13 | 0.10107 | -2.174 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.167976 | -18.083 |
| w27 | 10 | 0.031946 | -22.536 |
| w28 | 7 | -0.076053 | -2.475 |
| w29 | 16 | -0.002972 | -11.38 |
| w30 | 7 | 0.050669 | 26.228 |
| w31 | 19 | -0.058326 | -1.453 |
| w32 | 22 | 0.123844 | 48.976 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.137789 | -10.265 |
| w8 | 20 | -0.088725 | 2.763 |
| w9 | 17 | -0.00695 | 74.178 |
| w10 | 9 | 0.059858 | -11.238 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | -0.133203 | -15.653 |
| w13 | 14 | -0.09212 | -28.465 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.022516 | -2.31 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.037181 | 3.382 |
| w20 | 20 | 0.017858 | 52.19 |
| w21 | 16 | -0.201904 | 0.392 |
| w22 | 5 | 0.004213 | -21.993 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.053404 | -11.879 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.040006 | -3.703 |
| w28 | 3 | -0.123784 | -6.021 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.1346 | -9.388 |
| w31 | 25 | -0.012141 | 13.766 |
| w32 | 26 | 0.181779 | 24.729 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | -0.082433 | 20.663 |
| w22 | 5 | -0.131183 | -25.711 |
| w23 | 19 | 0.015906 | 32.238 |
| w24 | 12 | 0.19485 | -0.468 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.049481 | -0.423 |
| w27 | 24 | -0.076347 | -45.119 |
| w28 | 7 | -0.065755 | 2.009 |
| w29 | 24 | -0.016036 | -10.869 |
| w30 | 6 | 0.060189 | 21.924 |
| w31 | 13 | -0.120059 | 2.289 |
| w32 | 22 | 0.097416 | 40.114 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.021307 | -4.412 |
| w18 | 0 | None | 0.0 |
| w19 | 12 | -0.008131 | 4.992 |
| w20 | 7 | -0.10773 | -6.774 |
| w21 | 27 | -0.187803 | -1.799 |
| w22 | 2 | 0.035118 | -9.025 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.030231 | 2.4 |
| w31 | 10 | -0.074816 | -15.433 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.025933 | 22.837 |
| w9 | 19 | 0.057481 | 23.675 |
| w10 | 6 | 0.093882 | 0.678 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.080827 | -10.772 |
| w13 | 12 | -0.060638 | -39.907 |
| w14 | 15 | -0.097596 | -18.939 |
| w15 | 4 | -0.033806 | -10.657 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.008969 | -4.731 |
| w18 | 15 | -0.202758 | -22.916 |
| w19 | 22 | 0.079433 | 19.061 |
| w20 | 18 | 0.069813 | 52.596 |
| w21 | 19 | -0.199628 | -3.879 |
| w22 | 5 | -0.139636 | -20.457 |
| w23 | 10 | 0.009585 | -57.705 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.041004 | 2.675 |
| w27 | 13 | -0.076309 | -30.383 |
| w28 | 9 | -0.209468 | -9.572 |
| w29 | 4 | -0.080772 | -2.406 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.049744 | -1.4 |
| w32 | 24 | 0.12442 | 86.417 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.078219 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 21 | -0.152645 | -40.587 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.095461 | -5.894 |
| w8 | 14 | -0.050292 | 22.713 |
| w9 | 20 | -0.044605 | 26.683 |
| w10 | 6 | -0.054229 | -7.043 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | -0.12552 | 9.02 |
| w13 | 14 | -0.096432 | -35.04 |
| w14 | 20 | -0.055945 | -18.884 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.058334 | -6.904 |
| w18 | 6 | -0.060731 | -10.451 |
| w19 | 16 | -0.022309 | 17.109 |
| w20 | 16 | 0.032991 | 35.334 |
| w21 | 12 | -0.023256 | -9.039 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.014751 | 4.925 |
| w24 | 17 | -0.05124 | -10.408 |
| w25 | 9 | -0.004855 | -4.5 |
| w26 | 19 | -0.047689 | -6.246 |
| w27 | 11 | -0.007512 | -12.473 |
| w28 | 6 | -0.011199 | -1.194 |
| w29 | 15 | -0.037258 | -16.202 |
| w30 | 3 | -0.020896 | 3.76 |
| w31 | 10 | -0.062652 | 16.511 |
| w32 | 23 | 0.099642 | 31.287 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 12 | 0.021592 | 24.992 |
| w4 | 3 | -0.159832 | -12.12 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.204106 | -22.753 |
| w8 | 14 | -0.036835 | 19.649 |
| w9 | 21 | -0.081244 | 7.19 |
| w10 | 16 | -0.142548 | -10.687 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | -0.000874 | 11.342 |
| w13 | 11 | -0.136318 | -38.34 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | -0.178998 | -17.162 |
| w20 | 22 | 0.110322 | 75.968 |
| w21 | 18 | -0.093267 | 5.608 |
| w22 | 4 | -0.061429 | -16.337 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.072875 | -6.776 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.007045 | 0.54 |
| w27 | 12 | -0.025322 | -22.066 |
| w28 | 9 | -0.018576 | 25.534 |
| w29 | 12 | -0.168172 | -39.617 |
| w30 | 5 | -0.0738 | -0.57 |
| w31 | 20 | -0.000269 | 16.941 |
| w32 | 22 | 0.135497 | 20.288 |


## The regime (common/regime.md, A regime's measures)

32623 coin-days, 14464 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 75 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 237 | 36.0 | 49.7 | 0 | - |
| choppy | 21.8 % | 293 | 20.0 | 24.3 | 1082 | -0.241 % |
| falling | 42.1 % | 230 | 48.5 | 59.7 | 13382 | -0.006 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 466 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 237 | 60.0 | 61.0 | 7679 | -0.019 % |
| agitated | 32.2 % | 204 | 41.5 | 51.4 | 3395 | -0.071 % |
| unknown | 23.5 % | 293 | 19.0 | 26.2 | 3390 | 0.014 % |

**Regime**: false changes 78 of 827 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.6 % | 130 | 22.0 | 31.6 | 0 | - |
| rising agitated | 15.3 % | 128 | 28.0 | 39.1 | 0 | - |
| choppy calm | 9.7 % | 158 | 19.0 | 20.1 | 691 | -0.296 % |
| choppy agitated | 6.8 % | 112 | 19.0 | 19.9 | 222 | -0.028 % |
| falling calm | 22.0 % | 167 | 27.0 | 42.9 | 6988 | 0.008 % |
| falling agitated | 10.0 % | 107 | 29.0 | 30.5 | 3173 | -0.074 % |
| unknown | 23.5 % | 293 | 19.0 | 26.2 | 3390 | 0.014 % |
