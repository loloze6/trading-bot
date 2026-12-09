# Backtest of 114-02.g1_rising-agitated-sharp-fall-rebound_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.g1_rising-agitated-sharp-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 47 | 0.092126 | 43.003 |
| w17 | 11 | 0.294044 | 45.929 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 27 | -0.063672 | -0.132 |
| w24 | 12 | 0.042252 | 2.779 |
| w25 | 32 | 0.039617 | 12.754 |
| w26 | 17 | 0.120804 | 6.118 |
| w27 | 2 | 0.015338 | 0.264 |
| w28 | 12 | -0.044348 | -11.535 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.019943 | -0.085 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 33 | 0.060825 | 6.117 |
| w16 | 36 | -0.06792 | 1.861 |
| w17 | 3 | 0.164598 | 10.279 |
| w18 | 31 | -0.033002 | -5.561 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.050522 | -0.802 |
| w25 | 42 | 0.074492 | -2.651 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.140959 | -13.775 |
| w28 | 13 | -0.097981 | -10.614 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.050054 | 3.937 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.111208 | 7.828 |
| w15 | 23 | 0.038499 | 10.962 |
| w16 | 38 | 0.093328 | 44.486 |
| w17 | 10 | 0.043374 | 9.42 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | 0.067587 | 14.391 |
| w27 | 4 | 0.009406 | 0.648 |
| w28 | 25 | 0.001396 | 2.427 |
| w29 | 29 | -0.030071 | -16.466 |
| w30 | 24 | -0.10778 | -9.006 |
| w31 | 13 | -0.038634 | -5.989 |
| w32 | 1 | -0.01748 | -0.451 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | -0.201141 | -29.505 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.001822 | 1.954 |
| w28 | 16 | -0.1557 | -19.846 |
| w29 | 12 | -6e-06 | -0.977 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.088312 | -7.998 |
| w23 | 3 | 0.012171 | -0.524 |
| w24 | 0 | None | 0.0 |
| w25 | 38 | -0.057465 | -19.621 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.021031 | -0.664 |
| w28 | 11 | -0.065383 | -10.409 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 40 | 0.006025 | -5.447 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.069986 | -6.068 |
| w22 | 3 | 0.111128 | 9.398 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 33 | -0.056058 | 0.159 |
| w26 | 24 | 0.035867 | -2.919 |
| w27 | 15 | -0.130802 | -7.339 |
| w28 | 21 | -0.043652 | -12.653 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.020103 | 4.056 |
| w25 | 48 | 0.101472 | 12.73 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.002315 | 0.098 |
| w28 | 10 | -0.170167 | -23.063 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 10 | 0.038612 | 10.85 |
| w5 | 40 | -0.066302 | 11.365 |
| w6 | 19 | -0.045426 | -1.042 |
| w7 | 8 | -0.041662 | -4.531 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 14 | 0.127246 | 17.755 |
| w15 | 21 | 0.032103 | 11.754 |
| w16 | 34 | 0.056569 | 40.366 |
| w17 | 30 | 0.075493 | 22.436 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 45 | -0.012497 | 0.642 |
| w26 | 28 | 0.082583 | 9.092 |
| w27 | 2 | -0.003714 | 0.027 |
| w28 | 14 | 0.010089 | -6.58 |
| w29 | 4 | -0.07539 | -4.99 |
| w30 | 3 | -0.152102 | -10.796 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 39 | 0.21418 | 66.195 |
| w15 | 4 | 0.034885 | 3.062 |
| w16 | 42 | 0.034893 | 36.706 |
| w17 | 40 | 0.087112 | 31.161 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 40 | 0.057977 | -5.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.114108 | -7.424 |
| w28 | 23 | -0.059534 | -15.611 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.045636 | -2.266 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.009766 | -0.16 |
| w23 | 2 | -0.006277 | 0.449 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.131253 | -8.861 |
| w26 | 8 | -0.129167 | -12.627 |
| w27 | 31 | -0.051681 | -4.563 |
| w28 | 53 | 0.007454 | 4.965 |
| w29 | 9 | 0.048822 | 6.7 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 30 | -0.098652 | -12.066 |
| w23 | 4 | 0.017757 | -0.874 |
| w24 | 10 | -0.039882 | -1.207 |
| w25 | 56 | 0.016814 | 4.288 |
| w26 | 17 | 0.119972 | 6.19 |
| w27 | 2 | -0.051949 | -1.792 |
| w28 | 6 | -0.029147 | -7.223 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 26 | -0.025741 | -16.673 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.065772 | 3.672 |
| w28 | 20 | -0.012204 | -10.932 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

24721 coin-days, 1881 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 47 of 356 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.7 % | 163 | 36.0 | 49.7 | 1881 | 0.143 % |
| choppy | 21.3 % | 213 | 21.0 | 24.8 | 0 | - |
| falling | 45.9 % | 183 | 64.0 | 62.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 25 of 353 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 191 | 61.0 | 62.1 | 0 | - |
| agitated | 33.4 % | 157 | 46.0 | 52.5 | 1881 | 0.143 % |
| unknown | 18.6 % | 208 | 19.0 | 22.2 | 0 | - |

**Regime**: false changes 55 of 640 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.7 % | 94 | 19.0 | 28.2 | 0 | - |
| rising agitated | 15.7 % | 98 | 31.0 | 39.6 | 1881 | 0.143 % |
| choppy calm | 11.4 % | 131 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.0 % | 81 | 19.0 | 18.2 | 0 | - |
| falling calm | 25.9 % | 149 | 30.0 | 43.0 | 0 | - |
| falling agitated | 11.7 % | 82 | 34.0 | 35.2 | 0 | - |
| unknown | 18.6 % | 208 | 19.0 | 22.2 | 0 | - |
