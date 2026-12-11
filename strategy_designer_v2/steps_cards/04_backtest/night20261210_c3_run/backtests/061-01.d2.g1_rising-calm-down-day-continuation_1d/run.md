# Backtest of 061-01.d2.g1_rising-calm-down-day-continuation_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/061-01.d2.g1_rising-calm-down-day-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | -0.003162 | -16.546 |
| w2 | 25 | 0.095351 | -43.303 |
| w3 | 45 | 0.036213 | -56.848 |
| w4 | 2 | 0.16196 | 24.349 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.120986 | 5.014 |
| w11 | 7 | -0.09251 | -28.157 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.043152 | 16.059 |
| w14 | 18 | -0.134372 | -39.076 |
| w15 | 46 | 0.097589 | -66.082 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | 0.099472 | 17.35 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 29 | 0.128024 | -5.969 |
| w23 | 38 | -0.071512 | 9.641 |
| w24 | 14 | -0.128932 | -13.951 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.008885 | -6.27 |
| w28 | 13 | 0.099678 | 9.704 |
| w29 | 30 | -0.016331 | -17.712 |
| w30 | 19 | 0.076612 | 8.248 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | -0.040859 | 13.747 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.073818 | 10.26 |
| w23 | 10 | -0.09424 | 47.747 |
| w24 | 12 | -0.070645 | -41.215 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.043215 | 2.409 |
| w30 | 15 | 0.024754 | 10.947 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | 0.058517 | -16.728 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.062742 | 26.362 |
| w14 | 25 | -0.301134 | -50.103 |
| w15 | 15 | -0.103077 | -11.956 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.051639 | 4.664 |
| w20 | 2 | 0.098493 | -0.755 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | -0.00806 | 4.487 |
| w23 | 9 | -0.082089 | -1.999 |
| w24 | 17 | -0.101499 | -3.126 |
| w25 | 1 | 0.144092 | 25.037 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.080715 | 25.176 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.087626 | -27.712 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | -0.187769 | -10.612 |
| w25 | 2 | -0.113366 | -0.943 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.005761 | 2.663 |
| w30 | 14 | -0.019109 | 4.336 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.037936 | 14.32 |
| w24 | 2 | -0.282025 | -14.258 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.09664 | 8.204 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | -0.038633 | 7.62 |
| w18 | 3 | 0.181972 | 12.298 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.107344 | 11.68 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.08912 | 1.287 |
| w25 | 1 | 0.158269 | 7.105 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.013441 | -0.032 |
| w30 | 20 | 0.072785 | 8.488 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.121291 | 29.825 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.046968 | 3.562 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | 0.052588 | -11.155 |
| w23 | 38 | 0.078456 | 0.122 |
| w24 | 28 | -0.070616 | -67.644 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.064529 | 22.484 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.015617 | 5.222 |
| w30 | 13 | -0.034923 | 1.121 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.091429 | 17.807 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | 0.022701 | 2.047 |
| w11 | 24 | -0.036539 | -12.851 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.14543 | -4.41 |
| w14 | 3 | 0.001374 | 9.101 |
| w15 | 1 | 0.348555 | 13.709 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | 0.136465 | 12.946 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.180268 | -29.959 |
| w25 | 1 | 0.118775 | 11.346 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.050478 | 1.532 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | -0.003743 | -21.858 |
| w30 | 21 | 0.078173 | 10.855 |
| w31 | 1 | 0.162102 | 10.721 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 9 | 0.204001 | -33.147 |
| w5 | 0 | None | 0.0 |
| w6 | 26 | -0.121269 | -65.285 |
| w7 | 7 | 0.195546 | 24.093 |
| w8 | 2 | -0.016129 | -0.89 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.080571 | 5.175 |
| w11 | 47 | -0.010222 | -41.546 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.084863 | 21.546 |
| w14 | 17 | -0.044505 | -54.496 |
| w15 | 6 | 0.048598 | -2.137 |
| w16 | 2 | -0.074436 | -18.585 |
| w17 | 0 | None | 0.0 |
| w18 | 37 | -0.091776 | -23.334 |
| w19 | 3 | 0.060569 | 17.654 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.061187 | -27.518 |
| w23 | 46 | -0.114456 | 13.475 |
| w24 | 12 | -0.192105 | -19.851 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.066168 | -1.792 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 34 | -0.127827 | -21.948 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.109436 | -1.403 |
| w23 | 25 | 0.033075 | -11.198 |
| w24 | 44 | -0.038676 | -55.84 |
| w25 | 14 | 0.094211 | 24.131 |
| w26 | 11 | 0.140674 | 15.382 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | -0.020353 | -32.221 |
| w30 | 24 | 0.021973 | 21.066 |
| w31 | 9 | 0.022037 | -6.162 |
| w32 | 41 | 0.190643 | 8.146 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 9 | 0.024204 | 2.996 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.015717 | 6.211 |
| w15 | 19 | -0.000351 | -87.385 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.05467 | -2.484 |
| w18 | 13 | -0.018245 | 23.355 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.066474 | 0.0 |
| w22 | 0 | 0.023754 | 0.0 |
| w23 | 0 | -0.156042 | 0.0 |
| w24 | 22 | -0.12597 | 3.926 |
| w25 | 3 | 0.057213 | 9.065 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.057802 | 4.49 |
| w30 | 17 | 0.049243 | 17.767 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 3724 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 3587 | -0.147 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 137 | -0.326 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 3620 | -0.138 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 104 | -0.700 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 3499 | -0.130 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 121 | -0.378 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 104 | -0.700 % |
