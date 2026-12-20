# Backtest of 136-01.d1_agitated-choppy-fall-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/136-01.d1_agitated-choppy-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.099003 | -25.337 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.023367 | -1.066 |
| w16 | 23 | -0.058326 | 14.109 |
| w17 | 9 | 0.050148 | 4.906 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.007888 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.018467 | 2.814 |
| w25 | 14 | -0.153356 | -16.832 |
| w26 | 1 | -0.053232 | -3.61 |
| w27 | 35 | -0.056722 | -2.395 |
| w28 | 10 | 0.179342 | 11.432 |
| w29 | 4 | -0.060427 | -4.743 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.025938 | 0.731 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.136034 | -11.259 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.155478 | 6.745 |
| w28 | 12 | -0.046273 | -0.476 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.005859 | -7.772 |
| w12 | 0 | None | 0.0 |
| w13 | 19 | -0.116404 | -10.343 |
| w14 | 15 | 0.135277 | 23.569 |
| w15 | 29 | 0.118147 | 37.951 |
| w16 | 0 | None | 0.0 |
| w17 | 21 | 0.104633 | 15.972 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 37 | 0.079861 | 5.1 |
| w26 | 11 | -0.008191 | -8.311 |
| w27 | 18 | -0.042822 | 5.36 |
| w28 | 10 | 0.012653 | 2.32 |
| w29 | 14 | 0.024015 | 24.472 |
| w30 | 0 | None | 0.0 |
| w31 | 26 | -0.050183 | -10.794 |
| w32 | 15 | 0.178308 | 22.575 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.006927 | 14.76 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | -0.030988 | -5.052 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.07373 | 3.533 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.078372 | -1.301 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.133875 | -15.677 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.045183 | 2.711 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | 0.062464 | 7.772 |
| w22 | 12 | 0.042203 | 4.626 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 28 | -0.107924 | -29.565 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 30 | 0.0217 | 7.44 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.000251 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.054946 | 1.279 |
| w26 | 16 | 0.008598 | 3.421 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.060055 | 11.857 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | -0.002011 | -10.154 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.049472 | -1.63 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.12997 | 22.964 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 31 | -0.038418 | 15.176 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.105163 | 20.435 |
| w11 | 6 | 0.022296 | 0.63 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 20 | 0.05911 | 24.096 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.028998 | 5.034 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 14 | -0.15916 | -24.49 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.003985 | -2.347 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | 0.093792 | 2.951 |
| w29 | 11 | -0.021215 | -4.949 |
| w30 | 1 | -0.00385 | -1.854 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.121673 | 0.145 |
| w26 | 19 | -0.08111 | -0.58 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | 0.116241 | 25.193 |
| w29 | 10 | -0.003994 | 14.905 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 8 | -0.033132 | 1.021 |
| w15 | 9 | 0.034196 | 22.375 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.041542 | 18.619 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.040632 | -0.021 |
| w26 | 4 | -0.008987 | 0.34 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | 0.051552 | 32.606 |
| w29 | 13 | -0.081463 | -5.164 |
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
| w7 | 27 | 0.219121 | 24.446 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.081365 | 5.099 |
| w13 | 1 | None | -0.028 |
| w14 | 5 | -0.166281 | -1.857 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.141034 | 8.083 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.076972 | 2.491 |
| w27 | 18 | -0.026843 | -4.428 |
| w28 | 12 | 0.167261 | 10.432 |
| w29 | 1 | -0.047562 | -1.792 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27029 coin-days, 1164 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 67 of 414 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.1 % | 188 | 38.0 | 49.1 | 6 | -0.052 % |
| choppy | 23.3 % | 252 | 22.0 | 25.0 | 1146 | 0.272 % |
| falling | 42.6 % | 196 | 47.5 | 58.7 | 12 | -0.733 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 36 of 388 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 210 | 65.5 | 62.7 | 0 | - |
| agitated | 33.2 % | 170 | 41.0 | 52.9 | 1156 | 0.260 % |
| unknown | 18.0 % | 230 | 19.0 | 21.2 | 8 | 0.270 % |

**Regime**: false changes 77 of 717 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.3 % | 104 | 20.0 | 29.4 | 0 | - |
| rising agitated | 17.2 % | 112 | 30.0 | 41.5 | 6 | -0.052 % |
| choppy calm | 11.9 % | 152 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.9 % | 94 | 19.0 | 19.9 | 1138 | 0.272 % |
| falling calm | 25.4 % | 163 | 28.0 | 42.2 | 0 | - |
| falling agitated | 9.1 % | 84 | 23.5 | 29.4 | 12 | -0.733 % |
| unknown | 18.0 % | 230 | 19.0 | 21.2 | 8 | 0.270 % |
