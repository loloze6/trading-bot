# Backtest of 103-03.b1_aged-agitation-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/103-03.b1_aged-agitation-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.046672 | 7.642 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.028138 | 2.011 |
| w14 | 4 | -0.03888 | 3.744 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.096702 | 35.109 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.105143 | 1.309 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.019719 | -3.581 |
| w24 | 5 | -0.017197 | 1.318 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.001733 | -0.447 |
| w27 | 3 | -0.072904 | -2.116 |
| w28 | 1 | 0.010868 | -1.874 |
| w29 | 1 | 0.110144 | 12.728 |
| w30 | 3 | 0.000812 | -2.427 |
| w31 | 2 | 0.044007 | 0.597 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 4 | -0.04134 | -7.003 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.062924 | 22.22 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.122503 | 3.321 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.050782 | 1.303 |
| w26 | 1 | 0.076344 | 7.635 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.091866 | 0.485 |
| w29 | 1 | 0.10523 | 13.424 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.186025 | 39.747 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.028824 | -8.803 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.131658 | 14.768 |
| w27 | 1 | -0.042988 | 7.988 |
| w28 | 4 | 0.075541 | 2.138 |
| w29 | 2 | -0.107073 | -3.356 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.08427 | -19.997 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.073942 | 7.466 |
| w29 | 1 | -0.054656 | -7.406 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.020802 | -7.915 |
| w29 | 1 | 0.16619 | 21.103 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | -0.036231 | 0.0 |
| w32 | 0 | 0.010713 | 0.0 |

- ADAUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.016914 | -6.179 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | 0.034076 | 4.129 |
| w29 | 2 | 0.137723 | 18.984 |
| w30 | 1 | -0.087944 | -1.174 |
| w31 | 1 | 0.100131 | 1.553 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 4 | 0.016388 | -12.39 |
| w27 | 3 | -0.138601 | -1.006 |
| w28 | 1 | 0.1287 | 9.538 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.117163 | 18.763 |
| w8 | 1 | 0.086475 | 3.993 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.014639 | 1.515 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.101852 | 5.413 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.109119 | 25.062 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.079493 | -3.391 |
| w21 | 1 | 0.110235 | 3.682 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.033656 | 1.105 |
| w28 | 1 | 0.158139 | 3.76 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.115277 | 9.349 |
| w32 | 2 | 0.044487 | 4.958 |

- XRPUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 1320 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.056539 | 13.893 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.046576 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.048495 | -1.203 |
| w32 | 1 | 0.036006 | 2.522 |


## The regime (common/regime.md, A regime's measures)

17039 coin-days, 1610 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 43 of 267 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.4 % | 121 | 34.0 | 41.4 | 0 | - |
| choppy | 23.6 % | 159 | 22.0 | 25.3 | 2 | 0.254 % |
| falling | 47.0 % | 127 | 61.0 | 63.1 | 1608 | 0.153 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 239 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.9 % | 130 | 69.5 | 64.1 | 0 | - |
| agitated | 33.7 % | 105 | 40.0 | 54.7 | 1592 | 0.156 % |
| unknown | 17.4 % | 144 | 19.0 | 20.6 | 18 | -0.072 % |

**Regime**: false changes 48 of 446 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 64 | 19.0 | 26.3 | 0 | - |
| rising agitated | 15.5 % | 67 | 28.0 | 39.3 | 0 | - |
| choppy calm | 11.0 % | 88 | 19.0 | 21.3 | 0 | - |
| choppy agitated | 8.2 % | 63 | 22.0 | 22.2 | 2 | 0.254 % |
| falling calm | 28.1 % | 100 | 30.0 | 47.8 | 0 | - |
| falling agitated | 10.0 % | 60 | 27.0 | 28.5 | 1590 | 0.156 % |
| unknown | 17.4 % | 144 | 19.0 | 20.6 | 18 | -0.072 % |
