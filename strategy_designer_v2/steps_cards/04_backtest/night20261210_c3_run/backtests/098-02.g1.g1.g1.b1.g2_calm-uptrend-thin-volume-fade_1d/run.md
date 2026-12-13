# Backtest of 098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | -0.02167 | -8.629 |
| w2 | 25 | -0.027135 | -25.123 |
| w3 | 50 | 0.078298 | -25.558 |
| w4 | 2 | 0.241054 | 14.683 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.030373 | -5.711 |
| w11 | 5 | -0.150564 | -8.733 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.025208 | -2.013 |
| w14 | 30 | -0.033682 | -19.072 |
| w15 | 47 | 0.07634 | -33.588 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 26 | 0.053588 | 8.523 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 37 | 0.157572 | 1.156 |
| w23 | 60 | 0.037184 | 5.719 |
| w24 | 21 | 0.061897 | -4.315 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | 0.151433 | 10.255 |
| w28 | 8 | -0.073047 | 1.972 |
| w29 | 31 | -0.042374 | -6.4 |
| w30 | 17 | -0.063764 | -4.676 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 41 | 0.103702 | 19.816 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.086288 | 4.755 |
| w23 | 24 | -0.047965 | 5.978 |
| w24 | 12 | 0.036981 | -5.016 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.074554 | 3.955 |
| w30 | 19 | -0.10162 | -5.813 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 27 | 0.022958 | -2.525 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.111686 | 13.558 |
| w14 | 31 | -0.101418 | -23.851 |
| w15 | 15 | -0.018349 | -5.122 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.06682 | 2.689 |
| w20 | 1 | 0.098493 | 0.672 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | 0.220622 | 26.2 |
| w23 | 20 | 0.026449 | 4.211 |
| w24 | 37 | 0.057466 | 0.155 |
| w25 | 0 | 0.017154 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.063502 | 2.873 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.176554 | -21.191 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.078235 | 0.889 |
| w25 | 1 | 0.025209 | -1.45 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.055416 | 2.976 |
| w30 | 22 | -0.00561 | 1.824 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.038979 | 0.483 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.313605 | 12.88 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | 0.049961 | 6.227 |
| w18 | 4 | 0.168633 | 6.07 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.040262 | 1.735 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | 0.044007 | -2.792 |
| w25 | 1 | 0.02157 | 5.877 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.046209 | 1.111 |
| w30 | 20 | -0.036151 | -6.778 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.208729 | 21.877 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.028672 | 0.88 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 15 | 0.133632 | 9.458 |
| w23 | 49 | 0.028355 | -2.153 |
| w24 | 37 | 0.079254 | -28.743 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.13889 | 8.676 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.109489 | 4.643 |
| w30 | 14 | -0.047107 | 3.089 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | 0.114721 | 11.028 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 8 | 0.077249 | 4.361 |
| w11 | 27 | 0.057181 | 5.751 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.052566 | -9.302 |
| w14 | 6 | 0.063195 | 6.871 |
| w15 | 1 | 0.181294 | 9.298 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | 0.086387 | 5.838 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | -0.029012 | -13.998 |
| w25 | 1 | 0.079956 | 2.098 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.040458 | -0.236 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.030828 | -18.498 |
| w30 | 33 | 0.177277 | 20.398 |
| w31 | 3 | 0.151674 | 5.333 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 3 | 0.020337 | -1.058 |
| w5 | 0 | None | 0.0 |
| w6 | 31 | -0.007863 | -23.949 |
| w7 | 14 | -0.126935 | -11.676 |
| w8 | 3 | 0.067446 | 1.69 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.042481 | 2.34 |
| w11 | 58 | 0.001907 | 0.309 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.008701 | -8.018 |
| w14 | 25 | 0.031981 | -8.026 |
| w15 | 3 | 0.039324 | -1.433 |
| w16 | 2 | -0.074436 | -23.304 |
| w17 | 0 | None | 0.0 |
| w18 | 64 | 0.06474 | 10.411 |
| w19 | 3 | -0.027838 | -0.2 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | 0.167824 | 11.114 |
| w23 | 60 | -0.077696 | 3.389 |
| w24 | 18 | 0.032119 | -3.175 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.064871 | -1.378 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 39 | 0.101823 | 14.58 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.113373 | 10.837 |
| w23 | 35 | -0.00367 | -4.553 |
| w24 | 62 | 0.092148 | -23.386 |
| w25 | 17 | 0.22921 | 27.883 |
| w26 | 11 | 0.126304 | 17.007 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 44 | -0.025935 | -23.108 |
| w30 | 25 | 0.031293 | 2.932 |
| w31 | 13 | 0.032106 | -0.803 |
| w32 | 73 | -0.034005 | -2.652 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 13 | 0.024424 | 1.079 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | 0.07677 | 3.257 |
| w15 | 19 | 0.060049 | 7.049 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.023608 | -2.484 |
| w18 | 25 | 0.118606 | 26.263 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.006115 | 0.0 |
| w22 | 0 | 0.028956 | 0.0 |
| w23 | 0 | -0.07986 | 0.0 |
| w24 | 30 | 0.057549 | 4.529 |
| w25 | 1 | 0.019027 | 4.256 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.052225 | -3.054 |
| w30 | 17 | -0.057266 | 6.022 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 2546 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 2534 | 0.013 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 12 | -0.123 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 2537 | 0.014 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 9 | -0.205 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 2525 | 0.014 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 12 | -0.123 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 9 | -0.205 % |
