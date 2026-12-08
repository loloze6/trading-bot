# Backtest of 114-03.g1_aged-downtrend-keeps-sliding_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-03.g1_aged-downtrend-keeps-sliding_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | -0.114593 | 0.0 |
| w8 | 3 | -0.093243 | -1.428 |
| w9 | 8 | 0.012393 | 68.962 |
| w10 | 4 | -0.026914 | -41.76 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | -0.094797 | 0.078 |
| w13 | 4 | -0.140136 | -10.331 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.155947 | -7.219 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | -0.017139 | 1.714 |
| w20 | 10 | -0.11456 | 59.035 |
| w21 | 9 | None | 15.769 |
| w22 | 3 | -0.125421 | -31.258 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.032651 | -1.223 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.034599 | -1.611 |
| w28 | 2 | -0.160902 | -1.705 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.058517 | -0.379 |
| w31 | 12 | -0.076734 | 13.853 |
| w32 | 13 | 0.179578 | 17.336 |

- DOTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.078794 | -23.235 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.060172 | 18.741 |
| w27 | 10 | -0.012371 | -42.623 |
| w28 | 6 | -0.06371 | 1.449 |
| w29 | 12 | -0.059575 | -19.172 |
| w30 | 5 | 0.045796 | 12.322 |
| w31 | 8 | -0.025907 | 28.312 |
| w32 | 18 | None | 33.536 |

- ZECUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | -0.247474 | -34.33 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.103466 | -18.592 |
| w18 | 4 | -0.105916 | -11.38 |
| w19 | 8 | -0.201399 | -29.31 |
| w20 | 10 | -0.056951 | 10.8 |
| w21 | 5 | None | 44.97 |
| w22 | 8 | None | -8.268 |
| w23 | 14 | -0.046503 | 23.587 |
| w24 | 3 | -0.083559 | -25.819 |
| w25 | 0 | -0.111704 | 0.0 |
| w26 | 2 | -0.203617 | -0.614 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.099333 | -11.746 |
| w29 | 4 | -0.122965 | -17.235 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.219992 | -12.211 |
| w32 | 0 | None | 0.0 |

- INJUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 6 | -0.057794 | -26.625 |
| w28 | 5 | -0.062581 | 2.714 |
| w29 | 7 | -0.04033 | -25.179 |
| w30 | 5 | 0.034763 | 15.204 |
| w31 | 9 | -0.011627 | 3.88 |
| w32 | 3 | -0.124383 | -27.88 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.022899 | 6.807 |
| w27 | 8 | -0.045445 | -30.807 |
| w28 | 5 | -0.096664 | 0.807 |
| w29 | 10 | 0.013855 | -5.998 |
| w30 | 7 | -0.070853 | 4.064 |
| w31 | 8 | -0.004715 | 31.469 |
| w32 | 24 | None | 17.363 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.07972 | -1.349 |
| w23 | 3 | -0.204954 | -7.898 |
| w24 | 5 | -0.043005 | -13.849 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.137009 | -4.328 |
| w27 | 3 | 0.028967 | -16.874 |
| w28 | 3 | -0.074103 | -1.029 |
| w29 | 7 | -0.064378 | -27.99 |
| w30 | 6 | 0.060783 | 17.568 |
| w31 | 12 | 0.018319 | -3.05 |
| w32 | 23 | -0.084961 | 0.933 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.085375 | -0.76 |
| w19 | 8 | -0.003775 | 13.883 |
| w20 | 7 | -0.064233 | 27.976 |
| w21 | 12 | None | 51.817 |
| w22 | 5 | -0.206152 | -44.397 |
| w23 | 1 | -0.117917 | 0.001 |
| w24 | 3 | 0.086317 | -13.615 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.018226 | 17.563 |
| w27 | 10 | 0.114923 | -32.67 |
| w28 | 1 | -0.027592 | -0.539 |
| w29 | 7 | -0.15706 | -11.971 |
| w30 | 6 | 0.051529 | 21.186 |
| w31 | 9 | 0.105203 | 28.803 |
| w32 | 20 | -0.102455 | -4.302 |

- BCHUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.054543 | -4.404 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.079658 | -9.242 |
| w18 | 8 | -0.19959 | -9.889 |
| w19 | 16 | -0.114513 | 9.593 |
| w20 | 10 | None | 54.988 |
| w21 | 8 | None | 13.06 |
| w22 | 3 | -0.196685 | -30.629 |
| w23 | 2 | -0.056025 | -13.483 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.051853 | 0.891 |
| w27 | 6 | -0.042971 | -18.765 |
| w28 | 5 | -0.166696 | -9.357 |
| w29 | 2 | -0.146123 | -5.331 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.01903 | 2.711 |
| w32 | 24 | 0.030367 | 27.194 |

- LTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | -0.104242 | 0.0 |
| w8 | 3 | -0.048407 | 9.948 |
| w9 | 8 | -0.019067 | 31.19 |
| w10 | 2 | -0.025947 | -19.459 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | 0.034453 | 11.188 |
| w13 | 6 | -0.147637 | -32.139 |
| w14 | 9 | -0.022083 | -25.417 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.091701 | -9.138 |
| w18 | 6 | -0.193097 | -4.652 |
| w19 | 10 | -0.025552 | 18.709 |
| w20 | 8 | 0.032553 | 54.104 |
| w21 | 6 | -0.013392 | -25.346 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.020242 | 0.107 |
| w24 | 8 | -0.119715 | -20.628 |
| w25 | 2 | -0.006394 | -0.802 |
| w26 | 9 | -0.011977 | 6.86 |
| w27 | 7 | 0.023469 | -29.244 |
| w28 | 4 | -0.031507 | -3.275 |
| w29 | 7 | -0.109127 | -16.176 |
| w30 | 4 | -0.000567 | 2.609 |
| w31 | 13 | -0.067913 | 42.32 |
| w32 | 20 | -0.107303 | -11.486 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | -0.166967 | -22.469 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.06775 | -2.196 |
| w18 | 3 | -0.17808 | -1.725 |
| w19 | 3 | -0.138061 | -7.169 |
| w20 | 9 | -0.057814 | 0.629 |
| w21 | 6 | -0.003185 | 1.252 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.300968 | -9.72 |
| w24 | 5 | -0.073545 | -10.478 |
| w25 | 15 | 0.008724 | 6.971 |
| w26 | 2 | -0.06528 | -21.609 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.111843 | -3.064 |
| w32 | 5 | -0.007465 | -3.737 |

- AVAXUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 5 | -0.094309 | -1.021 |
| w29 | 7 | -0.034442 | -18.726 |
| w30 | 5 | 0.013738 | 8.152 |
| w31 | 10 | -0.072192 | 30.842 |
| w32 | 16 | None | 19.622 |

- TRXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.059011 | -0.73 |
| w31 | 2 | -0.200131 | -6.511 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21791 coin-days, 8782 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 51 of 330 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 156 | 36.0 | 49.4 | 0 | - |
| choppy | 23.2 % | 200 | 21.5 | 25.2 | 152 | -0.067 % |
| falling | 41.4 % | 153 | 49.0 | 59.0 | 8630 | 0.004 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 316 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 160 | 64.0 | 61.1 | 4793 | -0.007 % |
| agitated | 36.8 % | 147 | 45.0 | 54.5 | 2389 | -0.090 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 1600 | 0.172 % |

**Regime**: false changes 56 of 577 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 88 | 19.5 | 28.7 | 0 | - |
| rising agitated | 17.7 % | 95 | 30.0 | 40.7 | 0 | - |
| choppy calm | 10.8 % | 108 | 19.0 | 21.9 | 87 | -0.175 % |
| choppy agitated | 7.7 % | 86 | 19.0 | 19.5 | 55 | -0.020 % |
| falling calm | 22.5 % | 111 | 28.0 | 44.1 | 4706 | -0.004 % |
| falling agitated | 11.3 % | 80 | 29.0 | 30.9 | 2334 | -0.092 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 1600 | 0.172 % |
