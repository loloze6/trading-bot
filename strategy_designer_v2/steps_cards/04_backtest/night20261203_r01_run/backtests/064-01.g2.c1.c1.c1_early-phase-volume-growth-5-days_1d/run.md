# Backtest of 064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1150 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.150615 | 22.094 |
| w16 | 12 | -0.081333 | 11.821 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.058396 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.089648 | 3.926 |
| w26 | 1 | 0.05474 | -0.009 |
| w27 | 9 | 0.06658 | -3.549 |
| w28 | 4 | 0.110583 | 6.021 |
| w29 | 8 | 0.085121 | 7.239 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | -0.035078 | 5.15 |
| w15 | 11 | 0.01832 | 16.303 |
| w16 | 11 | -0.117401 | -20.357 |
| w17 | 1 | -0.006797 | 0.208 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.167148 | 43.052 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.043462 | -0.083 |
| w28 | 7 | 0.014458 | -3.472 |
| w29 | 6 | 0.070697 | -0.563 |
| w30 | 2 | 0.142787 | 4.129 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | -0.101637 | -18.621 |
| w14 | 8 | -0.053245 | -0.719 |
| w15 | 4 | -0.102183 | -5.915 |
| w16 | 16 | 0.040111 | -4.424 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.221991 | 25.496 |
| w26 | 9 | -0.118918 | -19.053 |
| w27 | 11 | 0.08219 | -2.526 |
| w28 | 2 | -0.027582 | -0.726 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.042705 | -22.379 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.059231 | -7.909 |

- CRVUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 14 | 0.039132 | 7.149 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.003577 | -1.591 |
| w28 | 6 | -0.039656 | -3.897 |
| w29 | 8 | 0.000282 | 0.378 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.04549 | 0.0 |
| w28 | 4 | -0.011804 | -5.39 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | -0.083781 | -15.606 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.036538 | -6.06 |
| w28 | 1 | 0.011454 | -0.385 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 7 | 0.024267 | 4.056 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.250627 | -18.769 |
| w26 | 6 | -0.126375 | -5.406 |
| w27 | 21 | -0.03726 | -62.825 |
| w28 | 6 | -0.259643 | -1.961 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.006576 | 1.341 |
| w15 | 21 | 0.106452 | 6.639 |
| w16 | 11 | 0.072968 | 0.508 |
| w17 | 3 | -0.216802 | -4.756 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.01506 | 5.186 |
| w27 | 2 | 0.000673 | -1.376 |
| w28 | 9 | 0.031662 | 4.321 |
| w29 | 12 | 0.02361 | 3.089 |
| w30 | 19 | 0.053639 | 0.423 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.016357 | 0.0 |

- INJUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.095417 | -5.015 |

- BTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 16 | -0.028565 | -0.49 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | 0.125219 | 8.806 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | 0.164287 | 21.043 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.076789 | -4.254 |
| w15 | 0 | None | 0.0 |
| w16 | 16 | 0.087244 | 2.08 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 27 | 0.075216 | -1.886 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.009218 | 2.036 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.088361 | 9.688 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.083957 | 2.715 |
| w28 | 2 | 0.028958 | 1.018 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1150 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.069587 | 0.979 |
| w25 | 11 | 0.082448 | 10.8 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.171846 | 11.97 |
| w28 | 3 | 0.042559 | 0.593 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

20942 coin-days, 1695 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 54 of 325 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 37.0 % | 157 | 36.0 | 49.3 | 1665 | -0.024 % |
| choppy | 23.6 % | 199 | 21.0 | 24.8 | 30 | -0.392 % |
| falling | 39.5 % | 141 | 55.0 | 58.6 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 20 of 290 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.7 % | 152 | 64.0 | 62.9 | 0 | - |
| agitated | 36.5 % | 135 | 47.0 | 56.7 | 1686 | -0.032 % |
| unknown | 17.8 % | 175 | 19.0 | 21.3 | 9 | 0.177 % |

**Regime**: false changes 58 of 550 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.7 % | 89 | 22.0 | 32.3 | 0 | - |
| rising agitated | 17.2 % | 93 | 30.0 | 38.7 | 1656 | -0.025 % |
| choppy calm | 10.4 % | 103 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.8 % | 90 | 20.0 | 20.4 | 30 | -0.392 % |
| falling calm | 21.5 % | 102 | 29.5 | 44.2 | 0 | - |
| falling agitated | 10.6 % | 70 | 28.5 | 31.6 | 0 | - |
| unknown | 17.8 % | 175 | 19.0 | 21.3 | 9 | 0.177 % |
