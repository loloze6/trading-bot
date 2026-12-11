# Backtest of 098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.00147 | -2.682 |
| w2 | 10 | -0.181485 | -23.079 |
| w3 | 19 | 0.058932 | -11.413 |
| w4 | 2 | -0.215853 | 0.971 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | None | -0.028 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.098982 | 9.593 |
| w14 | 13 | 0.039978 | -16.001 |
| w15 | 22 | 0.01082 | -21.966 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.009449 | 7.282 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.012442 | -1.188 |
| w23 | 10 | -0.07436 | -8.066 |
| w24 | 3 | -0.128026 | -1.851 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.164728 | 8.032 |
| w28 | 6 | -0.301683 | -7.652 |
| w29 | 11 | 0.009648 | -2.633 |
| w30 | 6 | -0.139231 | -10.59 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.01769 | -2.516 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.106478 | 5.337 |
| w23 | 8 | -0.024274 | -2.641 |
| w24 | 8 | 0.047523 | 1.168 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.048176 | 0.453 |
| w30 | 10 | -0.130021 | -10.712 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.005491 | -3.488 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.186981 | 13.091 |
| w14 | 20 | 0.015782 | -5.028 |
| w15 | 6 | 0.052607 | -2.164 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.24557 | 16.737 |
| w23 | 4 | -0.014026 | -3.05 |
| w24 | 10 | 0.184591 | 14.459 |
| w25 | 1 | 0.017154 | 10.093 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.014473 | -0.435 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.054875 | 3.344 |
| w25 | 1 | 0.025209 | -2.131 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.084301 | -3.693 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.11823 | -4.446 |
| w24 | 0 | None | 0.0 |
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
| w17 | 3 | 0.008906 | 2.122 |
| w18 | 3 | 0.01339 | 7.725 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.027673 | 1.361 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.19648 | 2.986 |
| w25 | 1 | 0.02157 | 7.34 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.059658 | 0.251 |
| w30 | 10 | -0.085317 | 1.394 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.208058 | 12.909 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.025249 | 1.702 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.036126 | 1.718 |
| w23 | 1 | 0.038066 | 1.849 |
| w24 | 13 | 0.062373 | -11.198 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.160251 | 13.511 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.126626 | 3.856 |
| w30 | 5 | -0.114401 | -5.079 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.029787 | -1.517 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | None | -0.066 |
| w11 | 8 | 0.081962 | -0.486 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.088339 | 5.208 |
| w14 | 3 | 0.10551 | 1.826 |
| w15 | 1 | 0.181294 | 13.602 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.062314 | 9.361 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.051605 | -4.771 |
| w25 | 1 | 0.057994 | 6.558 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.123405 | 1.293 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.049553 | -6.56 |
| w30 | 9 | 0.01407 | -3.286 |
| w31 | 1 | 0.034074 | 6.039 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 1 | 0.036548 | -1.048 |
| w5 | 0 | None | 0.0 |
| w6 | 14 | -0.168728 | -31.349 |
| w7 | 7 | 0.01684 | 6.717 |
| w8 | 1 | 0.097736 | 0.789 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | None | -0.027 |
| w11 | 26 | 0.035273 | -6.644 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.077925 | 6.575 |
| w14 | 12 | 0.112307 | -10.706 |
| w15 | 1 | 0.07454 | 0.087 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 32 | 0.025348 | 3.524 |
| w19 | 2 | -0.015507 | 0.019 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.093417 | 8.439 |
| w23 | 7 | -0.10913 | -5.876 |
| w24 | 6 | -0.034469 | -10.19 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.046303 | 10.305 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 22 | -0.111683 | -4.852 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.1068 | -5.985 |
| w23 | 21 | 0.066827 | -1.707 |
| w24 | 30 | 0.156824 | 19.223 |
| w25 | 2 | 0.074934 | 22.247 |
| w26 | 8 | -0.011157 | 6.898 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.006883 | -18.179 |
| w30 | 8 | 0.019712 | 0.015 |
| w31 | 4 | -0.01534 | -1.587 |
| w32 | 32 | 0.074817 | -12.325 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.076062 | 2.522 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | 0.023351 | -2.06 |
| w15 | 8 | 0.050355 | 10.739 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | 0.046962 | 13.194 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.067907 | 0.0 |
| w22 | 0 | 0.075996 | 0.0 |
| w23 | 0 | -0.025104 | 0.0 |
| w24 | 9 | 0.112052 | 12.25 |
| w25 | 1 | 0.017001 | 6.102 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.117681 | -6.638 |
| w30 | 5 | -0.031109 | 1.232 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 1056 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 1053 | 0.052 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 3 | -1.245 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 1051 | 0.039 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 5 | 1.932 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 1048 | 0.043 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 3 | -1.245 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 5 | 1.932 % |
