# Backtest of 103-01.e1_aged-agitated-decline-ten-day-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r09_run/plans/103-01.e1_aged-agitated-decline-ten-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 8 | -0.043261 | 8.861 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.081707 | 19.847 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.109302 | 27.113 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.11529 | -9.95 |
| w21 | 1 | 0.104597 | 11.001 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.057733 | 10.782 |
| w28 | 11 | 0.200697 | 13.012 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.1202 | 18.907 |
| w32 | 2 | 0.045727 | 6.437 |

- TRXUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.123379 | 20.042 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.025659 | -0.66 |
| w26 | 1 | 0.06528 | 23.451 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.093493 | 27.067 |
| w32 | 8 | 0.018163 | 14.788 |

- AAVEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 4 | -0.057512 | 0.37 |
| w32 | 2 | 0.010713 | -0.214 |

- FILUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 2 | -0.157366 | -36.533 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 8 | 0.049973 | -2.945 |
| w29 | 5 | -0.073215 | 19.488 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 3 | -0.007404 | -28.822 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.054806 | -5.399 |
| w29 | 1 | 0.04717 | 7.029 |
| w30 | 8 | 0.0009 | -13.622 |
| w31 | 3 | 0.203225 | 20.949 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | -0.026576 | 12.779 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.029138 | 9.877 |
| w14 | 4 | -0.0473 | 4.084 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.095841 | 34.716 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.118139 | 6.031 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.016499 | -6.684 |
| w24 | 1 | -0.015811 | 1.472 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.054125 | 2.758 |
| w27 | 1 | -0.065898 | -1.195 |
| w28 | 7 | 0.017287 | -0.438 |
| w29 | 2 | 0.110144 | 12.233 |
| w30 | 10 | -0.004779 | -6.669 |
| w31 | 3 | 0.04667 | -2.801 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 8 | -0.060953 | -27.476 |
| w31 | 11 | 0.034971 | -6.223 |
| w32 | 1 | 0.151933 | 15.776 |

- BCHUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.00269 | -5.41 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.000573 | -0.794 |
| w27 | 1 | -0.040047 | 0.753 |
| w28 | 7 | 0.094676 | 14.692 |
| w29 | 2 | 0.138746 | 10.311 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.017919 | -7.454 |
| w32 | 14 | 0.118071 | 27.493 |

- ALGOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1822 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 1 | -0.052686 | -8.156 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

12295 coin-days, 1637 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 24 of 179 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.2 % | 81 | 36.0 | 47.4 | 0 | - |
| choppy | 22.9 % | 108 | 21.0 | 26.0 | 23 | 0.183 % |
| falling | 45.9 % | 91 | 61.0 | 62.0 | 1614 | 0.152 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 19 of 193 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.6 % | 98 | 61.0 | 60.9 | 0 | - |
| agitated | 31.1 % | 84 | 39.5 | 45.6 | 1589 | 0.140 % |
| unknown | 20.3 % | 112 | 19.0 | 22.3 | 48 | 0.576 % |

**Regime**: false changes 31 of 334 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.6 % | 54 | 20.0 | 30.9 | 0 | - |
| rising agitated | 12.7 % | 40 | 28.0 | 39.1 | 0 | - |
| choppy calm | 12.4 % | 68 | 19.0 | 22.4 | 0 | - |
| choppy agitated | 5.5 % | 40 | 16.5 | 16.8 | 23 | 0.183 % |
| falling calm | 22.6 % | 69 | 28.0 | 40.3 | 0 | - |
| falling agitated | 13.0 % | 52 | 31.0 | 30.6 | 1566 | 0.139 % |
| unknown | 20.3 % | 112 | 19.0 | 22.3 | 48 | 0.576 % |
