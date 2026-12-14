# Backtest of 126-01_calm-uptrend-thin-week-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/126-01_calm-uptrend-thin-week-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 15 | -0.037804 | -9.063 |
| w2 | 4 | 0.019113 | -0.735 |
| w3 | 25 | -0.04643 | -20.248 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.005301 | -0.956 |
| w11 | 4 | -0.065093 | -4.974 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.09914 | 9.942 |
| w14 | 17 | 0.016888 | -5.943 |
| w15 | 22 | 0.093097 | -5.386 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.023763 | -0.258 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | 0.093697 | -7.319 |
| w23 | 40 | 0.092289 | 19.699 |
| w24 | 7 | -0.168452 | -13.206 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.084068 | -0.133 |
| w28 | 10 | 0.075338 | 8.887 |
| w29 | 26 | -0.119201 | -14.724 |
| w30 | 16 | -0.038081 | -1.093 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.001356 | 8.914 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.010366 | -3.139 |
| w23 | 19 | -0.018003 | 1.694 |
| w24 | 6 | -0.076014 | -12.534 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.043429 | 0.168 |
| w30 | 9 | -0.115613 | -8.372 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | -0.030361 | -7.546 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.100055 | 1.523 |
| w14 | 12 | -0.001375 | -7.743 |
| w15 | 14 | 0.14181 | 9.179 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | 0.050948 | 0.0 |
| w20 | 0 | 0.098493 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.052348 | 3.019 |
| w23 | 11 | 0.004161 | 1.3 |
| w24 | 22 | 0.022559 | -5.925 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.114535 | 14.931 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.305799 | -22.156 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | 0.054703 | -2.924 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.048156 | 1.279 |
| w30 | 11 | 0.014314 | 7.096 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.161615 | -8.55 |
| w24 | 0 | -0.282025 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.021043 | 1.453 |
| w18 | 4 | 0.064473 | 3.199 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.104462 | 8.725 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.033579 | -6.338 |
| w25 | 1 | 0.126834 | 9.935 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.017335 | 0.303 |
| w30 | 14 | -0.186575 | -18.097 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.232047 | 16.871 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.008821 | 0.153 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | 0.104669 | 0.495 |
| w23 | 26 | -0.063012 | -7.247 |
| w24 | 16 | 0.054221 | -19.092 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.239168 | 16.368 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.035382 | 2.286 |
| w30 | 11 | -0.077344 | -2.673 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.052774 | 2.222 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 3 | 0.070482 | 2.672 |
| w11 | 17 | -0.022414 | -2.465 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.00169 | -1.43 |
| w14 | 4 | 0.013375 | 0.302 |
| w15 | 1 | 0.360578 | 28.704 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.022814 | -2.825 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.012873 | -8.732 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.156571 | -0.974 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.03412 | -4.046 |
| w30 | 15 | -0.138588 | -25.17 |
| w31 | 1 | 0.143578 | 8.326 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 3 | 0.020917 | -0.978 |
| w5 | 0 | None | 0.0 |
| w6 | 10 | -0.07608 | -13.312 |
| w7 | 7 | -0.240297 | -17.465 |
| w8 | 3 | 0.071655 | 1.305 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.08162 | 2.559 |
| w11 | 38 | 0.036642 | -2.728 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.035153 | -2.181 |
| w14 | 15 | -0.107522 | -17.009 |
| w15 | 3 | -0.015406 | 3.205 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 26 | -0.024671 | -5.801 |
| w19 | 4 | 0.090457 | 8.359 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | 0.110894 | 0.792 |
| w23 | 41 | -0.021563 | 0.409 |
| w24 | 11 | -0.100028 | -11.92 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.025232 | -0.276 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | 0.127178 | 11.637 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.223372 | 18.558 |
| w23 | 19 | -0.038715 | -5.461 |
| w24 | 38 | 0.016699 | -23.356 |
| w25 | 3 | 0.258259 | 2.042 |
| w26 | 5 | 0.177799 | 18.192 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | 0.014493 | -16.908 |
| w30 | 20 | 0.147577 | 16.555 |
| w31 | 15 | 0.03159 | 0.771 |
| w32 | 33 | -0.050147 | -8.11 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.081723 | -6.353 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | 0.036907 | 1.325 |
| w15 | 15 | 0.063371 | 18.755 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.080096 | -1.201 |
| w18 | 10 | 0.188182 | 17.017 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.005712 | 0.0 |
| w22 | 0 | 0.064212 | 0.0 |
| w23 | 0 | -0.278813 | 0.0 |
| w24 | 15 | -0.019601 | -7.016 |
| w25 | 0 | 0.165499 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.030768 | 0.494 |
| w30 | 14 | -0.084405 | -4.699 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 2130 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 2119 | -0.042 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 11 | -0.162 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 2126 | -0.044 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 4 | 0.808 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 2116 | -0.043 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 10 | -0.298 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 4 | 0.808 % |
