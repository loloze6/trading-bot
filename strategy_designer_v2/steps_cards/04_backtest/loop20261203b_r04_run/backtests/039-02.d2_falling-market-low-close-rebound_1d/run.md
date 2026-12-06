# Backtest of 039-02.d2_falling-market-low-close-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r04_run/plans/039-02.d2_falling-market-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 45 | 0.078678 | 8.038 |
| w14 | 38 | 0.150675 | 23.217 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | -0.055565 | -8.14 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 36 | 0.060127 | 7.573 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 61 | 0.004473 | -0.69 |
| w32 | 4 | 0.020143 | 0.72 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 31 | -0.048734 | -9.476 |
| w22 | 28 | -0.111554 | -21.938 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 41 | 0.010047 | -8.15 |
| w27 | 0 | None | 0.0 |
| w28 | 34 | 0.08023 | 6.15 |
| w29 | 27 | -0.051172 | -11.02 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 12 | 0.082494 | 6.052 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 42 | 0.007039 | -2.721 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 36 | -0.023558 | -4.455 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.017906 | -5.023 |
| w26 | 19 | -0.039963 | -9.027 |
| w27 | 0 | None | 0.0 |
| w28 | 62 | -0.08527 | -19.695 |
| w29 | 9 | -0.080506 | -6.012 |
| w30 | 0 | None | 0.0 |
| w31 | 30 | -0.060424 | -7.81 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 18 | 0.055861 | 4.595 |
| w27 | 9 | 0.078945 | 3.893 |
| w28 | 70 | 0.104487 | 14.143 |
| w29 | 31 | -0.214691 | -30.743 |
| w30 | 58 | -0.058412 | -21.074 |
| w31 | 6 | -0.201086 | -9.772 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.036039 | -5.434 |
| w27 | 0 | None | 0.0 |
| w28 | 34 | 0.068805 | 2.583 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 30 | -0.092318 | -13.625 |
| w27 | 21 | 0.043744 | 1.726 |
| w28 | 36 | 0.002387 | -1.855 |
| w29 | 6 | -0.143601 | -7.833 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.058643 | 2.818 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | -0.029153 | -5.228 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 47 | 0.039598 | 4.139 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 62 | 0.049506 | 4.958 |
| w26 | 27 | 0.184058 | 18.527 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 36 | 0.048075 | 8.12 |
| w32 | 40 | 0.021408 | -1.199 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 35 | 0.09739 | 5.685 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 35 | -0.022224 | -6.446 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 86 | -0.028747 | -23.135 |
| w21 | 46 | 0.013127 | -5.48 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.015946 | -0.149 |
| w27 | 26 | -0.000869 | -6.261 |
| w28 | 31 | 0.09634 | 8.918 |
| w29 | 7 | -0.002879 | -2.623 |
| w30 | 0 | None | 0.0 |
| w31 | 43 | -0.01308 | -11.658 |
| w32 | 52 | -0.10094 | -43.361 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.018325 | -0.571 |
| w27 | 0 | None | 0.0 |
| w28 | 64 | 0.068344 | 1.94 |
| w29 | 0 | None | 0.0 |
| w30 | 58 | -0.138484 | -30.852 |
| w31 | 47 | 0.011585 | -5.744 |
| w32 | 5 | 0.03883 | 0.495 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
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

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 71 | -0.063854 | -16.437 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 30 | 0.076547 | 6.219 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.010617 | 0.161 |
| w29 | 9 | 0.008248 | -0.161 |
| w30 | 5 | -0.027237 | -2.294 |
| w31 | 7 | -0.133921 | -8.855 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 40 | 0.036245 | 1.749 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 35 | 0.09904 | 10.777 |
| w14 | 39 | 0.142166 | 18.782 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 54 | -0.032485 | -6.186 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 58 | -0.069048 | -15.234 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | -0.006624 | -1.06 |
| w24 | 22 | 0.112978 | 6.622 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.108706 | -6.717 |
| w27 | 28 | -0.051277 | -16.125 |
| w28 | 31 | 0.05678 | 4.526 |
| w29 | 8 | 0.109869 | 7.831 |
| w30 | 31 | -0.004173 | -2.397 |
| w31 | 7 | -0.041624 | -1.509 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22645 coin-days, 2397 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 365 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.3 % | 163 | 32.0 | 43.5 | 0 | - |
| choppy | 25.8 % | 221 | 22.0 | 26.4 | 0 | - |
| falling | 42.9 % | 167 | 50.0 | 58.2 | 2397 | -0.100 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 341 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 173 | 64.0 | 60.7 | 0 | - |
| agitated | 35.0 % | 154 | 40.0 | 51.5 | 2397 | -0.100 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |

**Regime**: false changes 63 of 631 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 90 | 18.5 | 24.5 | 0 | - |
| rising agitated | 15.9 % | 100 | 27.0 | 35.9 | 0 | - |
| choppy calm | 12.2 % | 131 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.4 % | 89 | 20.0 | 21.3 | 0 | - |
| falling calm | 24.4 % | 127 | 29.0 | 43.5 | 0 | - |
| falling agitated | 10.7 % | 80 | 31.0 | 30.4 | 2397 | -0.100 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |
