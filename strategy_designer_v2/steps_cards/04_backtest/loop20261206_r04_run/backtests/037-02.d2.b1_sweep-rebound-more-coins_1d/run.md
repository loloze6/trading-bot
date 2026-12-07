# Backtest of 037-02.d2.b1_sweep-rebound-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/037-02.d2.b1_sweep-rebound-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 16 | -0.021391 | 1.656 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | 0.036811 | 2.09 |
| w14 | 17 | 0.045078 | 7.171 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.141517 | 22.133 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 32 | -0.007611 | -8.285 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.008035 | -0.708 |
| w24 | 8 | 0.040609 | 1.576 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.030914 | 0.759 |
| w27 | 12 | -0.08577 | -6.993 |
| w28 | 12 | 0.099555 | 6.598 |
| w29 | 4 | 0.266501 | 16.099 |
| w30 | 14 | 0.069574 | 3.136 |
| w31 | 1 | -0.00635 | -0.225 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 32 | 0.166421 | 15.87 |
| w29 | 14 | -0.049621 | -5.988 |
| w30 | 22 | -0.002717 | -4.08 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.022164 | -0.072 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.041883 | 1.454 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.110739 | 11.558 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 15 | -0.013386 | -3.927 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.104346 | 5.167 |
| w26 | 8 | 0.023511 | 2.159 |
| w27 | 0 | None | 0.0 |
| w28 | 26 | 0.017568 | -6.074 |
| w29 | 1 | 0.015853 | 0.225 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | -0.09594 | -8.615 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 54 | 0.002385 | -14.142 |
| w27 | 10 | 0.075006 | 7.225 |
| w28 | 18 | 0.098248 | 5.491 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.01694 | -0.57 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 26 | 0.080286 | 3.889 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.043764 | 1.201 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | 0.089526 | 2.248 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 29 | 0.09452 | 2.132 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.015443 | 0.811 |
| w27 | 8 | 0.023452 | 5.605 |
| w28 | 19 | 0.053174 | 1.44 |
| w29 | 3 | -0.143322 | -7.88 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 18 | 0.113613 | 4.411 |
| w21 | 15 | -0.026077 | -4.544 |
| w22 | 9 | 0.032937 | 1.661 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.003041 | -7.087 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.110111 | 7.114 |
| w29 | 16 | -0.103531 | -12.838 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 51 | 0.010496 | -4.503 |
| w21 | 6 | 0.044731 | 0.744 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.115601 | -10.059 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | 0.124373 | 9.819 |
| w29 | 2 | 0.381309 | 16.227 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.033098 | -0.722 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 29 | 0.118069 | 9.735 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.007716 | -2.41 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.016984 | -0.234 |
| w29 | 4 | 0.108574 | 4.207 |
| w30 | 3 | -0.010067 | -1.11 |
| w31 | 3 | -0.036342 | -1.449 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 23 | 0.030997 | 0.048 |
| w21 | 4 | 0.141389 | 6.163 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.112296 | 3.098 |
| w26 | 54 | 0.141322 | 12.941 |
| w27 | 22 | -0.104727 | -6.1 |
| w28 | 5 | 0.126856 | 4.843 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.089782 | 6.942 |
| w8 | 1 | 0.054378 | 0.425 |
| w9 | 0 | None | 0.0 |
| w10 | 14 | 0.039387 | 2.727 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.053584 | 2.974 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 21 | 0.122135 | 10.34 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 27 | 0.076725 | -0.468 |
| w21 | 4 | 0.028125 | 0.85 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.025313 | 0.905 |
| w28 | 0 | 0.024485 | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 31 | 0.091957 | 9.736 |
| w32 | 4 | 0.02273 | 0.87 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.001252 | -0.159 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.144857 | 10.962 |
| w14 | 17 | 0.066522 | 8.614 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.067404 | 1.938 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.015617 | -0.436 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 30 | 0.008819 | -4.457 |
| w32 | 1 | 0.007528 | 0.061 |


## The regime (common/regime.md, A regime's measures)

26667 coin-days, 1177 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 399 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.7 % | 180 | 36.0 | 45.5 | 0 | - |
| choppy | 22.5 % | 239 | 21.0 | 25.2 | 0 | - |
| falling | 46.8 % | 199 | 60.0 | 62.7 | 1177 | 0.156 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 380 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 207 | 65.0 | 63.1 | 0 | - |
| agitated | 33.3 % | 165 | 41.0 | 53.8 | 1177 | 0.156 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 0 | - |

**Regime**: false changes 70 of 692 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 99 | 19.0 | 26.1 | 0 | - |
| rising agitated | 15.9 % | 106 | 30.0 | 40.0 | 0 | - |
| choppy calm | 11.1 % | 137 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 7.1 % | 91 | 20.0 | 20.9 | 0 | - |
| falling calm | 28.2 % | 164 | 31.0 | 45.9 | 0 | - |
| falling agitated | 10.2 % | 87 | 29.0 | 31.4 | 1177 | 0.156 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 0 | - |
