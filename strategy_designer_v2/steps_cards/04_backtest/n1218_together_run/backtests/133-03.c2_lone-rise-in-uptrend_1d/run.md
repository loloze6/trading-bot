# Backtest of 133-03.c2_lone-rise-in-uptrend_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-03.c2_lone-rise-in-uptrend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.071697 | 0.0 |
| w2 | 10 | 0.03881 | -6.07 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | 0.033446 | 7.953 |
| w5 | 15 | -0.1226 | 16.212 |
| w6 | 18 | 0.329689 | 90.072 |
| w7 | 8 | 0.089008 | 0.055 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.099807 | 3.466 |
| w11 | 9 | 0.069138 | 12.966 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.011178 | -5.087 |
| w14 | 1 | None | -0.042 |
| w15 | 5 | 0.167474 | 2.727 |
| w16 | 12 | -0.143613 | -2.787 |
| w17 | 2 | 0.044293 | -16.365 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.013104 | 1.034 |
| w22 | 10 | -0.079296 | -6.927 |
| w23 | 4 | 0.029055 | -7.525 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.173225 | -10.031 |
| w26 | 2 | 0.050952 | 0.793 |
| w27 | 2 | -0.290347 | -3.873 |
| w28 | 7 | -0.156595 | 1.159 |
| w29 | 1 | -0.181717 | -3.562 |
| w30 | 5 | -0.453744 | -16.259 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 16 | -0.084947 | 39.044 |
| w17 | 4 | -0.059891 | -1.377 |
| w18 | 9 | 0.136249 | -6.693 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.100645 | -1.941 |
| w23 | 24 | 0.091482 | -13.284 |
| w24 | 17 | -0.040048 | 33.738 |
| w25 | 17 | -0.101249 | 16.713 |
| w26 | 6 | -0.033055 | -17.115 |
| w27 | 18 | 0.002308 | 38.586 |
| w28 | 17 | -0.102542 | -0.954 |
| w29 | 24 | -0.15105 | 15.401 |
| w30 | 3 | -0.2044 | -10.173 |
| w31 | 4 | 0.04579 | 0.44 |
| w32 | 23 | -0.100519 | -11.18 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 19 | -0.012533 | 54.936 |
| w7 | 7 | -0.076639 | -8.494 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.037562 | -3.584 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.080579 | -12.547 |
| w14 | 12 | -0.269322 | 11.427 |
| w15 | 16 | 0.007609 | 16.821 |
| w16 | 21 | -0.035324 | 5.383 |
| w17 | 7 | -0.05454 | -20.258 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.035408 | -0.486 |
| w23 | 8 | -0.01192 | -4.991 |
| w24 | 8 | 0.000884 | -3.99 |
| w25 | 1 | -0.144092 | -5.46 |
| w26 | 8 | -0.156147 | -5.653 |
| w27 | 10 | -0.022974 | -3.616 |
| w28 | 20 | 0.012197 | 16.019 |
| w29 | 12 | -0.018184 | 5.124 |
| w30 | 14 | -0.037975 | 7.779 |
| w31 | 4 | 0.11556 | 0.119 |
| w32 | 5 | 0.156327 | 21.882 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | -0.043951 | 0.928 |
| w23 | 3 | -0.076984 | -7.492 |
| w24 | 3 | -0.007696 | -0.39 |
| w25 | 12 | 0.048583 | -5.332 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.010392 | -0.14 |
| w28 | 6 | 0.004621 | -5.758 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.148204 | -0.252 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.055477 | -5.583 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.000434 | -1.137 |
| w23 | 3 | -0.055854 | -22.145 |
| w24 | 4 | -0.142009 | 2.586 |
| w25 | 15 | -0.024556 | 10.763 |
| w26 | 6 | 0.007226 | 3.898 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.175465 | -2.083 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.301198 | -2.16 |
| w16 | 18 | 0.047018 | 59.161 |
| w17 | 6 | 0.072224 | -1.607 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.068303 | -0.744 |
| w22 | 6 | 0.170793 | -3.529 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.062968 | 14.807 |
| w25 | 9 | -0.165147 | -18.431 |
| w26 | 3 | -0.005123 | 0.026 |
| w27 | 4 | -0.08156 | 2.415 |
| w28 | 3 | -0.009879 | -5.025 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.14183 | -4.548 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.062761 | 7.779 |
| w23 | 22 | 0.001038 | -14.53 |
| w24 | 13 | 0.260672 | 144.631 |
| w25 | 9 | -0.159181 | -18.919 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.170936 | -2.266 |
| w30 | 2 | 0.042553 | 1.542 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.046432 | -9.655 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.058164 | -7.02 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.019136 | 13.644 |
| w25 | 8 | 0.057996 | 4.739 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.067671 | -5.242 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.016802 | 2.805 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | -0.27583 | -5.068 |
| w18 | 8 | 0.083479 | 6.959 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.120853 | -0.761 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.034329 | -6.904 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.067448 | -0.393 |
| w28 | 2 | -0.053183 | -3.139 |
| w29 | 5 | -0.119918 | -0.378 |
| w30 | 1 | -0.040296 | -1.822 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | None | -0.106 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.028559 | -3.534 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.078949 | 0.295 |
| w25 | 13 | -0.061301 | 0.104 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.004403 | 1.365 |
| w28 | 7 | 0.034719 | -1.424 |
| w29 | 6 | -0.023157 | -7.542 |
| w30 | 3 | -0.112803 | -2.834 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.096083 | 13.731 |
| w25 | 9 | -0.086701 | 10.207 |
| w26 | 5 | 0.05689 | -0.842 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.051331 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.000468 | 11.692 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | None | -0.02 |
| w11 | 12 | -0.12546 | 1.085 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.056428 | -5.457 |
| w14 | 1 | None | -0.045 |
| w15 | 2 | -0.276412 | 0.635 |
| w16 | 19 | -0.152766 | -4.92 |
| w17 | 1 | -0.213926 | -7.399 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.087938 | -12.36 |
| w23 | 10 | -0.16237 | -4.971 |
| w24 | 10 | -0.034451 | 6.239 |
| w25 | 9 | -0.108091 | -0.348 |
| w26 | 5 | -0.009263 | -3.251 |
| w27 | 1 | -0.038651 | -0.159 |
| w28 | 4 | -0.136545 | -7.26 |
| w29 | 7 | -0.060932 | 0.69 |
| w30 | 10 | 0.147715 | 7.374 |
| w31 | 4 | -0.090754 | -12.485 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25689 coin-days, 4682 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 392 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.8 % | 174 | 35.0 | 46.9 | 4462 | 0.055 % |
| choppy | 23.9 % | 236 | 23.0 | 26.1 | 220 | -0.025 % |
| falling | 44.3 % | 193 | 58.0 | 58.9 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 356 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 185 | 64.0 | 61.5 | 1423 | 0.023 % |
| agitated | 29.6 % | 157 | 40.0 | 48.4 | 1952 | 0.025 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 1307 | 0.123 % |

**Regime**: false changes 58 of 644 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 101 | 18.0 | 25.1 | 1351 | 0.034 % |
| rising agitated | 13.3 % | 90 | 28.0 | 37.8 | 1896 | 0.016 % |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 72 | -0.193 % |
| choppy agitated | 5.6 % | 80 | 18.0 | 17.9 | 56 | 0.302 % |
| falling calm | 22.7 % | 134 | 29.5 | 43.5 | 0 | - |
| falling agitated | 10.7 % | 85 | 29.0 | 32.4 | 0 | - |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 1307 | 0.123 % |
