# Backtest of 064-01.g2.c1_early-phase-volume-growth-fades_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c1_early-phase-volume-growth-fades_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1030 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.150615 | 22.094 |
| w16 | 8 | -0.098685 | -3.402 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.068419 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.089648 | 3.926 |
| w26 | 1 | 0.05474 | -0.009 |
| w27 | 8 | 0.063211 | -3.824 |
| w28 | 1 | -0.054716 | -1.804 |
| w29 | 5 | 0.098218 | 7.99 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | 0.095125 | 7.503 |
| w15 | 8 | -0.001654 | 2.46 |
| w16 | 8 | -0.060898 | -17.659 |
| w17 | 1 | -0.006797 | 0.208 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.076898 | 3.625 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.043462 | -0.083 |
| w28 | 4 | -0.011708 | -4.05 |
| w29 | 6 | 0.070697 | -0.563 |
| w30 | 2 | 0.142787 | 4.129 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.041546 | -10.271 |
| w14 | 8 | -0.053245 | -0.719 |
| w15 | 4 | -0.102183 | -5.915 |
| w16 | 9 | 0.062618 | 0.092 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.221991 | 25.496 |
| w26 | 8 | -0.154532 | -22.096 |
| w27 | 5 | 0.065558 | -5.756 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.047789 | -21.866 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.059231 | -7.909 |

- CRVUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.117101 | 18.665 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.003577 | -1.591 |
| w28 | 4 | -0.120298 | -1.663 |
| w29 | 8 | 0.024957 | 2.584 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 1 | -0.067913 | -4.933 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.04549 | 0.0 |
| w28 | 4 | -0.011439 | -4.357 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.052961 | 0.529 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | -0.084667 | -17.3 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.007207 | -5.882 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | 0.018354 | 5.446 |
| w23 | 1 | 0.028477 | 3.537 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.250627 | -18.769 |
| w26 | 6 | -0.126375 | -5.406 |
| w27 | 18 | -0.035616 | -63.888 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.006576 | 1.341 |
| w15 | 9 | 0.05607 | 0.31 |
| w16 | 7 | 0.08365 | 2.024 |
| w17 | 3 | -0.216802 | -4.756 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.108281 | 6.28 |
| w27 | 2 | 0.000673 | -1.376 |
| w28 | 7 | -0.009848 | -1.464 |
| w29 | 7 | -0.019558 | -1.576 |
| w30 | 11 | -0.021074 | -6.929 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.016357 | 0.0 |

- INJUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.072088 | -3.339 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 10 | -0.041493 | -5.428 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | 0.125219 | 8.806 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 6 | 0.150169 | 12.84 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | -0.004251 | -1.916 |
| w15 | 0 | None | 0.0 |
| w16 | 7 | 0.116308 | 8.12 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | 0.116041 | 3.239 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.009218 | 2.036 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.042435 | -3.521 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.088182 | 2.897 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1030 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.069587 | 0.979 |
| w25 | 4 | 0.153683 | 9.325 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.171798 | 12.008 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22399 coin-days, 1089 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 348 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.6 % | 166 | 35.5 | 49.4 | 1067 | -0.112 % |
| choppy | 23.7 % | 213 | 21.0 | 24.9 | 22 | -0.657 % |
| falling | 39.7 % | 153 | 50.0 | 58.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 316 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.5 % | 164 | 64.5 | 63.5 | 0 | - |
| agitated | 35.6 % | 145 | 45.0 | 55.0 | 1081 | -0.128 % |
| unknown | 17.8 % | 191 | 19.0 | 20.9 | 8 | 0.521 % |

**Regime**: false changes 63 of 597 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.0 % | 96 | 22.0 | 32.6 | 0 | - |
| rising agitated | 16.8 % | 97 | 28.0 | 38.7 | 1059 | -0.117 % |
| choppy calm | 10.8 % | 114 | 19.0 | 21.3 | 0 | - |
| choppy agitated | 8.5 % | 94 | 20.0 | 20.2 | 22 | -0.657 % |
| falling calm | 21.7 % | 113 | 28.0 | 43.0 | 0 | - |
| falling agitated | 10.4 % | 76 | 27.0 | 30.6 | 0 | - |
| unknown | 17.8 % | 191 | 19.0 | 20.9 | 8 | 0.521 % |
