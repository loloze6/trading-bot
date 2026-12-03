# Backtest of 098-03_scaled-rise-two-day-giveback_1d

- Plan: `../../../../03_test_plan/night20261203_r03_run/plans/098-03_scaled-rise-two-day-giveback_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 60 | -0.083994 | -38.971 |
| w4 | 6 | 0.057052 | 3.408 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.010299 | 1.223 |
| w11 | 12 | -0.127091 | -29.551 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.116557 | 14.401 |
| w14 | 29 | 0.032567 | -23.286 |
| w15 | 67 | 0.000179 | -32.345 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | 0.078843 | 19.154 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 40 | 0.002776 | -13.455 |
| w23 | 46 | 0.081311 | 9.157 |
| w24 | 23 | -0.009453 | -12.403 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.066382 | -5.624 |
| w28 | 20 | 0.026254 | 5.518 |
| w29 | 35 | 0.04963 | -2.234 |
| w30 | 22 | -0.070742 | 3.824 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 11 | 0.084081 | -2.42 |
| w23 | 32 | 0.132393 | 13.193 |
| w24 | 69 | 0.029679 | -45.975 |
| w25 | 13 | 0.079318 | 20.378 |
| w26 | 15 | -0.04662 | -4.584 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 43 | -0.013388 | -25.663 |
| w30 | 26 | 0.017021 | 8.928 |
| w31 | 12 | 0.053321 | -2.048 |
| w32 | 66 | -0.150832 | -25.404 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.177432 | 13.126 |
| w14 | 38 | 0.13448 | -16.908 |
| w15 | 18 | 0.237653 | 11.306 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | 0.125954 | 8.181 |
| w23 | 12 | 0.090194 | 0.365 |
| w24 | 27 | 0.086928 | -4.433 |
| w25 | 1 | 0.017154 | 17.971 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.151337 | 6.038 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.281644 | -27.508 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | 0.037619 | 2.355 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.125754 | 4.046 |
| w30 | 11 | -0.030388 | 2.422 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.115587 | -1.297 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.05288 | 3.052 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | 0.156554 | -0.018 |
| w25 | 1 | 0.02157 | 6.272 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.050053 | -0.089 |
| w30 | 18 | -0.073209 | 2.574 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | 0.021119 | 0.051 |
| w25 | 6 | -0.067339 | -17.103 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.008088 | -11.142 |
| w30 | 16 | 0.071773 | 15.082 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.050327 | 2.397 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.088868 | 4.01 |
| w30 | 12 | -0.031395 | 0.08 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.123459 | 2.239 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 28 | 5.5e-05 | 13.96 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.087726 | 5.337 |
| w23 | 16 | 0.051929 | 5.575 |
| w24 | 17 | -0.242602 | -30.907 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.070672 | 0.767 |
| w30 | 20 | -0.010335 | 7.565 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.097736 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.031255 | 1.021 |
| w11 | 51 | -0.011456 | -21.6 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.122383 | 13.763 |
| w14 | 33 | -0.087549 | -40.717 |
| w15 | 8 | 0.088539 | 13.052 |
| w16 | 2 | -0.394338 | -21.804 |
| w17 | 0 | None | 0.0 |
| w18 | 56 | 0.009234 | 3.726 |
| w19 | 3 | 0.016951 | 1.23 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 37 | -0.003719 | -17.215 |
| w23 | 44 | 0.13113 | 12.208 |
| w24 | 14 | 0.013452 | -0.484 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.00499 | 2.095 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 25 | -0.068782 | -29.446 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.333666 | -25.095 |
| w19 | 2 | 0.087403 | 3.251 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.053789 | 2.261 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.029834 | -22.88 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.032537 | -28.39 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | 0.081512 | 3.446 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.161951 | 11.422 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22404 coin-days, 1996 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 346 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.0 % | 154 | 36.5 | 51.0 | 1991 | -0.136 % |
| choppy | 23.2 % | 214 | 21.0 | 24.3 | 5 | 0.041 % |
| falling | 41.7 % | 162 | 56.0 | 57.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 325 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.5 % | 165 | 64.0 | 63.1 | 1986 | -0.138 % |
| agitated | 34.8 % | 145 | 45.0 | 53.8 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 10 | 0.373 % |

**Regime**: false changes 71 of 604 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.2 % | 88 | 22.5 | 33.6 | 1981 | -0.138 % |
| rising agitated | 15.8 % | 90 | 27.0 | 39.4 | 0 | - |
| choppy calm | 11.1 % | 114 | 19.0 | 21.8 | 5 | 0.041 % |
| choppy agitated | 7.9 % | 92 | 19.0 | 19.3 | 0 | - |
| falling calm | 22.2 % | 120 | 28.5 | 41.4 | 0 | - |
| falling agitated | 11.0 % | 85 | 22.0 | 29.1 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 10 | 0.373 % |
