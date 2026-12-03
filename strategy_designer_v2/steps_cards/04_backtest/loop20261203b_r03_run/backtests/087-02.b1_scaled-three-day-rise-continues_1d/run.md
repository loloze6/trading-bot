# Backtest of 087-02.b1_scaled-three-day-rise-continues_1d

- Plan: `../../../../03_test_plan/loop20261203b_r03_run/plans/087-02.b1_scaled-three-day-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.005981 | -2.495 |
| w16 | 25 | 0.059007 | 69.36 |
| w17 | 11 | -0.102147 | -10.37 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.049708 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.019697 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.290251 | -1.713 |
| w28 | 25 | -0.114597 | -16.67 |
| w29 | 5 | -0.061069 | -4.321 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | -0.033641 | -2.928 |
| w23 | 7 | 0.036393 | 3.685 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.086706 | -2.427 |
| w26 | 2 | 0.005498 | -0.984 |
| w27 | 25 | 0.132291 | 63.44 |
| w28 | 40 | -0.136449 | -10.342 |
| w29 | 6 | 0.071138 | 9.174 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.13573 | -2.537 |
| w15 | 23 | -0.113609 | -2.449 |
| w16 | 36 | -0.056968 | 39.261 |
| w17 | 3 | -0.03175 | -2.667 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.018552 | -0.318 |
| w27 | 3 | -0.003462 | -0.444 |
| w28 | 29 | -0.216005 | -19.899 |
| w29 | 18 | -0.099998 | -26.274 |
| w30 | 25 | -0.062968 | 5.931 |
| w31 | 6 | 0.298602 | 48.548 |
| w32 | 3 | -0.026057 | 4.107 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.007296 | -0.309 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.077662 | -8.625 |
| w25 | 25 | 0.118645 | 47.964 |
| w26 | 11 | 0.01409 | -5.478 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.086918 | -0.373 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.038053 | 0.245 |
| w22 | 4 | -0.081823 | 3.427 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | -0.021148 | 7.132 |
| w26 | 10 | -0.048057 | -0.825 |
| w27 | 6 | -0.195751 | -1.272 |
| w28 | 11 | 0.121486 | 9.57 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.077369 | -6.017 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.060627 | -3.367 |
| w28 | 9 | -0.14009 | -18.587 |
| w29 | 10 | -0.005441 | -1.832 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 23 | 0.098201 | -1.329 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.063424 | 1.147 |
| w28 | 13 | 0.04743 | 8.741 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.01817 | -4.48 |
| w26 | 0 | None | 0.0 |
| w27 | 41 | -0.10454 | 2.391 |
| w28 | 13 | -0.171396 | -14.522 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 24 | 0.137068 | 19.388 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.019823 | 0.689 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 24 | 0.007601 | -18.319 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.13781 | -3.705 |
| w28 | 10 | -0.043551 | -7.877 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | -0.019985 | 0.393 |
| w15 | 23 | 0.00296 | 25.809 |
| w16 | 33 | -0.062183 | 32.998 |
| w17 | 22 | 0.014308 | 2.64 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 34 | 0.160472 | 65.968 |
| w26 | 14 | 0.12752 | 9.386 |
| w27 | 0 | -0.026574 | 0.0 |
| w28 | 12 | -0.056538 | -18.947 |
| w29 | 5 | -0.056557 | 5.576 |
| w30 | 1 | -0.208409 | -2.362 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

19604 coin-days, 1397 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 45 of 301 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 132 | 35.5 | 47.9 | 1393 | 0.206 % |
| choppy | 23.7 % | 183 | 21.0 | 25.4 | 4 | 0.488 % |
| falling | 44.0 % | 147 | 61.0 | 58.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 282 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 147 | 67.0 | 65.0 | 0 | - |
| agitated | 32.8 % | 127 | 41.0 | 50.6 | 1382 | 0.189 % |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 15 | 1.796 % |

**Regime**: false changes 61 of 534 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.2 % | 80 | 22.0 | 30.0 | 0 | - |
| rising agitated | 14.5 % | 75 | 27.0 | 37.9 | 1378 | 0.189 % |
| choppy calm | 12.3 % | 109 | 19.0 | 22.1 | 0 | - |
| choppy agitated | 7.4 % | 73 | 19.0 | 19.8 | 4 | 0.488 % |
| falling calm | 24.2 % | 117 | 30.0 | 40.6 | 0 | - |
| falling agitated | 10.9 % | 72 | 22.5 | 29.7 | 0 | - |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 15 | 1.796 % |
