# Backtest of 133-01.c1.c1.g1.b1_broad-move-carries-more-coins_1d

- Plan: `../../../../03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.g1.b1_broad-move-carries-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.044261 | 0.802 |
| w11 | 87 | -0.009656 | 3.666 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | -0.014154 | 1.222 |
| w14 | 13 | -0.077746 | -7.617 |
| w15 | 20 | 0.032009 | -20.302 |
| w16 | 85 | 0.13478 | 76.63 |
| w17 | 17 | -0.031217 | 6.824 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 50 | 0.068987 | 16.052 |
| w23 | 29 | 0.040755 | -11.264 |
| w24 | 96 | -0.099893 | -27.927 |
| w25 | 73 | 0.073187 | 23.129 |
| w26 | 40 | 0.000722 | 2.738 |
| w27 | 25 | 0.080158 | 13.63 |
| w28 | 26 | -0.060066 | -15.227 |
| w29 | 45 | -0.129233 | -27.052 |
| w30 | 48 | -0.044155 | -25.052 |
| w31 | 20 | -0.091078 | -18.004 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 15 | 0.013053 | -12.838 |
| w16 | 77 | 0.110771 | 18.795 |
| w17 | 17 | -0.056011 | -4.681 |
| w18 | 60 | -0.080355 | -14.113 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 28 | 0.029752 | -13.739 |
| w25 | 81 | 0.08427 | -12.331 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.02633 | 2.552 |
| w28 | 39 | -0.019202 | -1.963 |
| w29 | 6 | -0.083309 | -10.478 |
| w30 | 16 | 0.004353 | -3.562 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 77 | 0.069119 | 48.057 |
| w7 | 54 | -0.039311 | -12.837 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 75 | -0.04042 | 11.577 |
| w12 | 0 | None | 0.0 |
| w13 | 17 | 0.017822 | 3.507 |
| w14 | 60 | -0.131651 | 3.674 |
| w15 | 88 | -0.159269 | -37.194 |
| w16 | 84 | -0.04207 | 1.741 |
| w17 | 22 | 0.082674 | 9.435 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.043457 | 2.456 |
| w20 | 1 | 0.098493 | -4.08 |
| w21 | 0 | None | 0.0 |
| w22 | 42 | -0.149731 | -26.381 |
| w23 | 20 | -0.066986 | -2.316 |
| w24 | 35 | -0.203439 | -33.244 |
| w25 | 3 | -0.089168 | -6.806 |
| w26 | 54 | 0.060289 | -11.581 |
| w27 | 29 | 0.086333 | 8.159 |
| w28 | 87 | 0.029567 | 12.442 |
| w29 | 74 | -0.038677 | -9.426 |
| w30 | 48 | 0.013987 | -22.845 |
| w31 | 23 | 0.136277 | 8.011 |
| w32 | 4 | -0.175575 | -10.765 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.010453 | 3.19 |
| w23 | 0 | None | 0.0 |
| w24 | 38 | -0.260267 | -28.925 |
| w25 | 83 | 0.038011 | -30.65 |
| w26 | 0 | None | 0.0 |
| w27 | 87 | -0.053411 | -13.795 |
| w28 | 41 | -0.042776 | -0.986 |
| w29 | 48 | 0.019222 | -19.137 |
| w30 | 28 | -0.028005 | -6.576 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | 0.099082 | 8.159 |
| w23 | 4 | -0.064256 | -2.223 |
| w24 | 30 | -0.091455 | -8.576 |
| w25 | 77 | 0.117275 | -8.728 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.000841 | -0.709 |
| w28 | 22 | 0.015698 | 2.033 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 32 | 0.068567 | 9.427 |
| w16 | 81 | -0.088268 | -97.662 |
| w17 | 66 | -0.149812 | -18.034 |
| w18 | 7 | -0.04202 | -4.784 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.004963 | 2.076 |
| w22 | 27 | -0.113619 | 6.414 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | -0.072753 | -9.722 |
| w25 | 90 | 0.138431 | 47.269 |
| w26 | 35 | -0.091187 | -6.11 |
| w27 | 38 | 0.177398 | 71.311 |
| w28 | 41 | 0.053024 | 8.112 |
| w29 | 4 | -0.051331 | 0.981 |
| w30 | 28 | 0.053636 | 0.668 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 64 | -0.125536 | -16.393 |
| w23 | 7 | 0.111638 | 23.238 |
| w24 | 28 | -0.077255 | -21.385 |
| w25 | 62 | -0.117572 | -36.399 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.053859 | 4.265 |
| w28 | 42 | -0.009707 | -0.409 |
| w29 | 3 | -0.013826 | 1.639 |
| w30 | 28 | -0.008525 | -6.66 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 52 | 0.070612 | 25.97 |
| w7 | 30 | -0.063131 | -3.569 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 33 | 0.054024 | 15.634 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | -0.020534 | -3.988 |
| w14 | 61 | -0.158623 | -4.701 |
| w15 | 25 | 0.009195 | -27.215 |
| w16 | 70 | 0.106787 | 58.816 |
| w17 | 17 | -0.02298 | 3.231 |
| w18 | 29 | -0.12801 | 0.61 |
| w19 | 9 | 0.014445 | -0.812 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.022781 | 8.888 |
| w25 | 5 | 0.201254 | 2.322 |
| w26 | 22 | 0.045735 | 8.696 |
| w27 | 56 | -0.047296 | -28.64 |
| w28 | 23 | -0.026809 | -2.539 |
| w29 | 3 | -0.004193 | -6.531 |
| w30 | 77 | -0.041518 | -4.702 |
| w31 | 21 | 0.089797 | 4.936 |
| w32 | 41 | 0.233908 | 64.378 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | -0.089878 | -1.353 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 49 | 0.003499 | 5.01 |
| w23 | 27 | 0.027761 | -3.113 |
| w24 | 30 | -0.166655 | -23.651 |
| w25 | 86 | 0.077127 | 0.952 |
| w26 | 28 | -0.072557 | -5.538 |
| w27 | 19 | -0.05225 | -1.826 |
| w28 | 18 | 0.041871 | 6.793 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.042853 | 0.0 |
| w2 | 45 | 0.125435 | 22.561 |
| w3 | 0 | None | 0.0 |
| w4 | 11 | -0.020497 | 1.75 |
| w5 | 84 | 0.007075 | 24.477 |
| w6 | 81 | 0.085821 | 35.372 |
| w7 | 63 | -0.095149 | -10.757 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 29 | 0.048629 | 13.385 |
| w11 | 77 | -0.120884 | -9.636 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.032546 | 4.762 |
| w14 | 11 | -0.004782 | 2.008 |
| w15 | 34 | -0.052058 | -29.773 |
| w16 | 84 | 0.001922 | 11.777 |
| w17 | 15 | 0.041043 | 34.966 |
| w18 | 12 | -0.00396 | 7.893 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | 3.7e-05 | -2.377 |
| w22 | 78 | 0.029509 | 23.586 |
| w23 | 13 | 0.056479 | 9.213 |
| w24 | 0 | None | 0.0 |
| w25 | 36 | 0.135713 | 25.532 |
| w26 | 27 | -0.078536 | -2.953 |
| w27 | 25 | 0.090775 | 25.886 |
| w28 | 52 | -0.011327 | -14.769 |
| w29 | 20 | -0.188854 | -27.322 |
| w30 | 28 | 0.060763 | 5.442 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 83 | 0.064702 | 39.974 |
| w17 | 42 | -0.111723 | -13.042 |
| w18 | 54 | -0.131765 | -25.7 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.229591 | 19.081 |
| w21 | 0 | None | 0.0 |
| w22 | 31 | 0.05138 | 8.622 |
| w23 | 84 | -0.104321 | -27.175 |
| w24 | 89 | -0.106817 | -22.464 |
| w25 | 82 | 0.0868 | 10.51 |
| w26 | 33 | -0.076462 | -16.399 |
| w27 | 87 | 0.075956 | 117.381 |
| w28 | 82 | 0.012481 | 19.076 |
| w29 | 96 | -0.059227 | -7.222 |
| w30 | 39 | -0.017886 | -17.898 |
| w31 | 22 | -0.034693 | -2.375 |
| w32 | 92 | 0.171241 | 5.097 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 89 | -0.138742 | -13.033 |
| w2 | 77 | 0.108548 | 36.866 |
| w3 | 82 | -0.07954 | -25.846 |
| w4 | 79 | 0.020853 | -14.234 |
| w5 | 83 | 0.008384 | 37.703 |
| w6 | 81 | -0.003331 | 18.619 |
| w7 | 33 | 0.048538 | 0.066 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.011871 | -1.207 |
| w11 | 93 | -0.014385 | 21.441 |
| w12 | 18 | 0.215236 | 28.012 |
| w13 | 9 | -0.016501 | 6.318 |
| w14 | 66 | -0.148005 | -5.732 |
| w15 | 89 | -0.135584 | -39.101 |
| w16 | 85 | -0.055102 | -6.538 |
| w17 | 12 | 0.04855 | 12.837 |
| w18 | 38 | -0.151289 | -7.335 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 67 | -0.012452 | 5.812 |
| w23 | 75 | 0.009604 | 25.692 |
| w24 | 45 | -0.214176 | -16.656 |
| w25 | 89 | 0.004206 | -2.808 |
| w26 | 47 | -0.020538 | 2.768 |
| w27 | 43 | 0.041201 | 31.154 |
| w28 | 54 | 0.031621 | 29.087 |
| w29 | 87 | -0.128833 | -28.978 |
| w30 | 35 | 0.050587 | -10.802 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

30674 coin-days, 10308 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 71 of 468 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.6 % | 211 | 35.0 | 48.9 | 10175 | 0.038 % |
| choppy | 23.3 % | 284 | 22.0 | 25.2 | 133 | -0.351 % |
| falling | 43.1 % | 225 | 48.0 | 58.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 432 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.4 % | 227 | 60.0 | 60.0 | 3147 | -0.068 % |
| agitated | 31.7 % | 186 | 44.5 | 52.3 | 4517 | 0.101 % |
| unknown | 23.9 % | 271 | 19.0 | 27.1 | 2644 | 0.038 % |

**Regime**: false changes 75 of 773 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.3 % | 110 | 19.5 | 28.7 | 3099 | -0.060 % |
| rising agitated | 14.8 % | 118 | 26.5 | 38.3 | 4473 | 0.112 % |
| choppy calm | 10.5 % | 153 | 19.0 | 21.1 | 48 | -0.559 % |
| choppy agitated | 6.8 % | 111 | 19.0 | 18.7 | 44 | -0.967 % |
| falling calm | 23.6 % | 164 | 30.0 | 44.1 | 0 | - |
| falling agitated | 10.2 % | 98 | 30.5 | 31.8 | 0 | - |
| unknown | 23.9 % | 271 | 19.0 | 27.1 | 2644 | 0.038 % |
