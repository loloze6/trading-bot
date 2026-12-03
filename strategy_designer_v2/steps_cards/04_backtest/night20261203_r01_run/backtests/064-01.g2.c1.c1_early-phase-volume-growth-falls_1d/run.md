# Backtest of 064-01.g2.c1.c1_early-phase-volume-growth-falls_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c1_early-phase-volume-growth-falls_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1034 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.150615 | 22.094 |
| w16 | 12 | -0.087638 | 8.089 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.058396 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.089648 | 1.071 |
| w26 | 1 | 0.05474 | -0.009 |
| w27 | 9 | 0.06658 | -3.199 |
| w28 | 5 | 0.101026 | 5.371 |
| w29 | 7 | 0.085121 | 7.071 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | -0.035078 | 4.853 |
| w15 | 10 | 0.006718 | 7.14 |
| w16 | 11 | -0.130458 | -21.821 |
| w17 | 1 | -0.006797 | 0.208 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.178626 | 47.121 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.043462 | -0.083 |
| w28 | 7 | 0.014458 | -3.472 |
| w29 | 8 | 0.070697 | -6.637 |
| w30 | 2 | 0.142787 | 3.378 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 9 | -0.101637 | -18.74 |
| w14 | 7 | -0.053245 | 3.093 |
| w15 | 3 | -0.102183 | 5.477 |
| w16 | 15 | 0.021906 | -7.497 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.221991 | 15.302 |
| w26 | 9 | -0.118918 | -22.421 |
| w27 | 12 | 0.08219 | 8.229 |
| w28 | 3 | -0.079177 | -1.005 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.043913 | -22.505 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.059231 | -11.088 |

- CRVUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.039132 | 6.776 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.003577 | -1.7 |
| w28 | 5 | -0.039465 | -3.485 |
| w29 | 8 | 0.000282 | -5.773 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 3 | -0.139837 | -5.266 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.04549 | 0.0 |
| w28 | 4 | -0.011804 | -5.39 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | -0.052961 | 5.561 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | -0.081425 | -16.717 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.036538 | -7.471 |
| w28 | 2 | 0.055448 | 1.66 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 6 | 0.024267 | 6.445 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.250627 | -19.958 |
| w26 | 5 | -0.126375 | -6.342 |
| w27 | 20 | -0.03773 | -58.922 |
| w28 | 5 | -0.216179 | 0.496 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.006576 | 0.614 |
| w15 | 20 | 0.102883 | 6.42 |
| w16 | 11 | 0.073578 | 0.936 |
| w17 | 3 | -0.216802 | -3.335 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.017375 | 3.258 |
| w27 | 2 | 0.000673 | -1.397 |
| w28 | 8 | 0.026264 | 5.837 |
| w29 | 11 | 0.015772 | 1.369 |
| w30 | 18 | 0.037121 | 1.44 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.016357 | 0.0 |

- INJUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.095417 | -5.015 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 14 | -0.027727 | -1.148 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.125219 | 8.648 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.161133 | 9.883 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.076789 | -1.201 |
| w15 | 0 | None | 0.0 |
| w16 | 15 | 0.081269 | -0.157 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 26 | 0.084351 | -16.03 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.009218 | 1.829 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.069013 | 5.755 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.083957 | 2.715 |
| w28 | 3 | 0.002577 | 1.011 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1034 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.069587 | 0.979 |
| w25 | 11 | 0.082481 | 10.782 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.171846 | 12.382 |
| w28 | 3 | 0.059714 | 1.181 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22279 coin-days, 1856 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 344 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.6 % | 164 | 36.0 | 49.8 | 1758 | -0.042 % |
| choppy | 23.5 % | 211 | 21.0 | 24.8 | 98 | -0.121 % |
| falling | 39.8 % | 152 | 52.5 | 58.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 314 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 163 | 64.0 | 63.5 | 0 | - |
| agitated | 35.7 % | 144 | 45.5 | 55.2 | 1811 | -0.055 % |
| unknown | 17.8 % | 190 | 19.0 | 20.9 | 45 | 0.341 % |

**Regime**: false changes 63 of 591 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.0 % | 95 | 22.0 | 32.7 | 0 | - |
| rising agitated | 16.8 % | 96 | 29.0 | 38.9 | 1716 | -0.051 % |
| choppy calm | 10.7 % | 112 | 19.0 | 21.3 | 0 | - |
| choppy agitated | 8.5 % | 93 | 20.0 | 20.4 | 95 | -0.129 % |
| falling calm | 21.8 % | 112 | 29.5 | 43.3 | 0 | - |
| falling agitated | 10.4 % | 76 | 27.0 | 30.6 | 0 | - |
| unknown | 17.8 % | 190 | 19.0 | 20.9 | 45 | 0.341 % |
