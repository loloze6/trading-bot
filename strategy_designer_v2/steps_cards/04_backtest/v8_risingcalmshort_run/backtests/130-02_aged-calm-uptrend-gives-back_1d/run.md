# Backtest of 130-02_aged-calm-uptrend-gives-back_1d

- Plan: `../../../../03_test_plan/v8_risingcalmshort_run/plans/130-02_aged-calm-uptrend-gives-back_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, XMRUSD, FILUSD, ADAUSD, BTCUSD, TRXUSD, NEARUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1185 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 10 | -0.069029 | -69.744 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.025359 | -2.484 |
| w18 | 6 | 0.180062 | 41.075 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.072999 | 0.0 |
| w22 | 0 | 0.078999 | 0.0 |
| w23 | 0 | -0.131344 | 0.0 |
| w24 | 0 | 0.092153 | 0.0 |
| w25 | 0 | 0.102532 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.089517 | 6.672 |
| w30 | 5 | 0.009314 | 18.776 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.095626 | 11.635 |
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

- ZECUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 6 | -0.05403 | -41.407 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.382245 | -28.334 |
| w19 | 1 | 0.107311 | 4.339 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.159341 | 15.739 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.084197 | -64.109 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.021796 | -38.315 |

- LDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 1 | 0.011736 | 15.932 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.238309 | 27.988 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.034756 | -22.965 |
| w25 | 1 | 0.127703 | 8.008 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.027571 | 1.656 |
| w30 | 4 | -0.051069 | 0.668 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 7 | -0.087987 | -50.108 |
| w15 | 7 | 0.088994 | -0.132 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 4.664 |
| w20 | 2 | 0.098493 | 10.48 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.139195 | 23.967 |
| w23 | 2 | 0.050339 | 11.19 |
| w24 | 9 | 0.084215 | -1.435 |
| w25 | 1 | 0.1145 | 13.792 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.152196 | 12.674 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.25449 | -49.633 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.138472 | 14.294 |
| w23 | 5 | 0.03399 | 24.57 |
| w24 | 8 | -0.224619 | -61.879 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.038821 | 2.734 |
| w30 | 4 | -0.036625 | 12.414 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.03355 | 0.535 |
| w11 | 6 | -0.17554 | -47.063 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.081613 | 15.28 |
| w14 | 6 | -0.05144 | -37.114 |
| w15 | 16 | 0.095426 | -72.572 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | 0.157457 | 40.727 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.144171 | -31.47 |
| w23 | 12 | -0.021762 | -0.945 |
| w24 | 4 | -0.045036 | -10.411 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.111603 | -5.575 |
| w28 | 8 | -0.01505 | -5.007 |
| w29 | 13 | 0.021101 | -15.836 |
| w30 | 8 | -0.04903 | 0.106 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | None | -55.341 |
| w25 | 9 | 0.038833 | 2.425 |
| w26 | 4 | 0.17038 | 4.668 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.008426 | -41.787 |
| w30 | 10 | 0.049776 | 19.924 |
| w31 | 5 | 0.011822 | -3.391 |
| w32 | 10 | 0.168823 | -9.21 |

- NEARUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

17899 coin-days, 2214 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 278 changes (18 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.4 % | 127 | 35.0 | 47.1 | 2055 | -0.229 % |
| choppy | 24.3 % | 172 | 21.5 | 25.3 | 159 | -0.193 % |
| falling | 42.2 % | 126 | 60.0 | 60.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 19 of 246 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.8 % | 135 | 64.0 | 63.4 | 2081 | -0.267 % |
| agitated | 34.1 % | 112 | 43.5 | 54.5 | 0 | - |
| unknown | 18.1 % | 146 | 19.0 | 22.2 | 133 | 0.414 % |

**Regime**: false changes 52 of 471 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.0 % | 67 | 22.0 | 32.2 | 1971 | -0.266 % |
| rising agitated | 16.2 % | 76 | 27.0 | 38.1 | 0 | - |
| choppy calm | 11.8 % | 92 | 19.0 | 23.0 | 110 | -0.288 % |
| choppy agitated | 8.5 % | 78 | 19.5 | 19.5 | 0 | - |
| falling calm | 24.0 % | 100 | 29.5 | 42.9 | 0 | - |
| falling agitated | 9.4 % | 59 | 23.0 | 28.6 | 0 | - |
| unknown | 18.1 % | 146 | 19.0 | 22.2 | 133 | 0.414 % |
