# Backtest of 103-01.b1.e2_stretch-age-twenty-day-rebound_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/103-01.b1.e2_stretch-age-twenty-day-rebound_1d.md`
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
| w10 | 1 | -0.02736 | 12.575 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.030582 | 9.183 |
| w14 | 4 | -0.0473 | 4.084 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.085581 | 27.259 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.105323 | 1.414 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.021681 | -4.508 |
| w24 | 1 | -0.015811 | 1.472 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.049196 | 2.577 |
| w27 | 1 | -0.065898 | -1.195 |
| w28 | 5 | 0.017041 | -0.489 |
| w29 | 2 | 0.110144 | 9.017 |
| w30 | 5 | -0.00739 | -6.156 |
| w31 | 3 | 0.04667 | -14.969 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | -0.022659 | -17.214 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.06596 | 24.771 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | 0.114335 | -8.283 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.096983 | 16.316 |
| w26 | 2 | 0.070341 | 27.529 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.098911 | 2.461 |
| w29 | 2 | 0.10523 | 11.987 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | 0.190064 | 32.03 |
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
| w28 | 2 | -0.042012 | -21.842 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.145499 | 26.2 |
| w27 | 1 | -0.042957 | 12.134 |
| w28 | 6 | 0.051736 | -2.338 |
| w29 | 5 | -0.081872 | 16.535 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.087659 | -25.83 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.084232 | 7.585 |
| w29 | 1 | -0.052686 | -8.156 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.032499 | -5.357 |
| w29 | 2 | 0.16619 | 27.835 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.057512 | -3.677 |
| w32 | 2 | 0.010713 | -1.053 |

- ADAUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.008289 | -9.506 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.033169 | 3.45 |
| w29 | 3 | 0.137723 | 11.716 |
| w30 | 5 | -0.099324 | -6.603 |
| w31 | 2 | 0.115276 | 2.431 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | -0.045747 | -31.463 |
| w27 | 2 | -0.13694 | -1.493 |
| w28 | 3 | 0.139011 | 3.085 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.117028 | 20.237 |
| w8 | 2 | 0.08612 | -6.334 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.054531 | 7.489 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.076362 | 17.516 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.113153 | 26.455 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.116886 | -9.464 |
| w21 | 2 | 0.104597 | -10.706 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.046154 | 5.291 |
| w28 | 4 | 0.179922 | 12.605 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.120099 | 18.789 |
| w32 | 3 | 0.045727 | -1.851 |

- XRPUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 1320 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.104413 | 31.069 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.046408 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.052708 | -2.075 |
| w32 | 2 | 0.035669 | -1.901 |


## The regime (common/regime.md, A regime's measures)

17039 coin-days, 1912 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 43 of 267 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.4 % | 121 | 34.0 | 41.4 | 0 | - |
| choppy | 23.6 % | 159 | 22.0 | 25.3 | 103 | 0.013 % |
| falling | 47.0 % | 127 | 61.0 | 63.1 | 1809 | 0.145 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 239 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.9 % | 130 | 69.5 | 64.1 | 0 | - |
| agitated | 33.7 % | 105 | 40.0 | 54.7 | 1732 | 0.183 % |
| unknown | 17.4 % | 144 | 19.0 | 20.6 | 180 | -0.298 % |

**Regime**: false changes 48 of 446 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 64 | 19.0 | 26.3 | 0 | - |
| rising agitated | 15.5 % | 67 | 28.0 | 39.3 | 0 | - |
| choppy calm | 11.0 % | 88 | 19.0 | 21.3 | 0 | - |
| choppy agitated | 8.2 % | 63 | 22.0 | 22.2 | 94 | -0.088 % |
| falling calm | 28.1 % | 100 | 30.0 | 47.8 | 0 | - |
| falling agitated | 10.0 % | 60 | 27.0 | 28.5 | 1638 | 0.199 % |
| unknown | 17.4 % | 144 | 19.0 | 20.6 | 180 | -0.298 % |
