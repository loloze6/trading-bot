# Backtest of 136-01.g1.b1_choppy-agitated-fall-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/136-01.g1.b1_choppy-agitated-fall-rebound_1d.md`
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
| w13 | 6 | -0.076609 | -23.126 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.025152 | -0.231 |
| w16 | 24 | -0.056533 | 13.399 |
| w17 | 11 | 0.05052 | 4.875 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.000735 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | -0.015007 | 3.124 |
| w25 | 16 | -0.155993 | -16.723 |
| w26 | 5 | -0.037903 | -2.64 |
| w27 | 41 | -0.064481 | -3.891 |
| w28 | 14 | 0.172853 | 11.644 |
| w29 | 3 | -0.051819 | -3.88 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.023245 | 1.121 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.123025 | -11.298 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.156859 | 6.45 |
| w28 | 9 | -0.048953 | -0.821 |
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
| w11 | 3 | 0.006383 | -7.772 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | -0.082226 | -5.461 |
| w14 | 15 | 0.129093 | 23.441 |
| w15 | 33 | 0.129598 | 36.981 |
| w16 | 0 | None | 0.0 |
| w17 | 23 | 0.12823 | 14.557 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 35 | 0.083268 | 4.52 |
| w26 | 16 | -0.010814 | -8.286 |
| w27 | 19 | -0.040175 | 4.382 |
| w28 | 11 | 0.012032 | 2.342 |
| w29 | 16 | 0.017952 | 23.041 |
| w30 | 0 | None | 0.0 |
| w31 | 27 | -0.041511 | -8.398 |
| w32 | 15 | 0.178894 | 22.162 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.01525 | 14.696 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | -0.0169 | -4.078 |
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
| w26 | 14 | 0.065529 | -4.214 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.14157 | -14.944 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.046873 | 2.746 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 15 | 0.061977 | 7.23 |
| w22 | 14 | 0.057642 | 7.252 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | -0.093533 | -26.796 |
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
| w20 | 29 | 0.020719 | 6.267 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.000251 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.063732 | 0.927 |
| w26 | 18 | 0.011865 | 4.429 |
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
| w26 | 8 | 0.060203 | 11.821 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.005557 | -10.455 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.048869 | -1.253 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.128999 | 20.859 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 35 | -0.038513 | 15.406 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.123564 | 20.052 |
| w11 | 6 | 0.016851 | -0.213 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 21 | 0.055723 | 22.701 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.052502 | 7.401 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 17 | -0.162192 | -23.715 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.008599 | -2.846 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | 0.085105 | 2.36 |
| w29 | 14 | -0.018254 | -4.181 |
| w30 | 5 | -0.006967 | -1.515 |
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
| w25 | 15 | 0.11811 | -0.07 |
| w26 | 20 | -0.076715 | -0.969 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | 0.130569 | 25.945 |
| w29 | 12 | -0.000228 | 13.126 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 8 | -0.032488 | 1.103 |
| w15 | 11 | 0.051204 | 24.279 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.044766 | 19.743 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | 0.043594 | -0.976 |
| w26 | 4 | -0.015525 | -0.387 |
| w27 | 0 | None | 0.0 |
| w28 | 35 | 0.053317 | 31.317 |
| w29 | 13 | -0.091465 | -5.48 |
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
| w7 | 29 | 0.219061 | 22.065 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.079622 | 4.386 |
| w13 | 1 | None | -0.021 |
| w14 | 5 | -0.180298 | -2.285 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 20 | 0.149095 | 8.905 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.050708 | 3.957 |
| w27 | 21 | -0.029632 | -3.646 |
| w28 | 16 | 0.161913 | 9.618 |
| w29 | 3 | -0.039502 | -1.528 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27029 coin-days, 1238 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 67 of 414 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.1 % | 188 | 38.0 | 49.1 | 6 | -0.080 % |
| choppy | 23.3 % | 252 | 22.0 | 25.0 | 1221 | 0.256 % |
| falling | 42.6 % | 196 | 47.5 | 58.7 | 11 | -0.684 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 36 of 388 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 210 | 65.5 | 62.7 | 0 | - |
| agitated | 33.2 % | 170 | 41.0 | 52.9 | 1230 | 0.247 % |
| unknown | 18.0 % | 230 | 19.0 | 21.2 | 8 | 0.084 % |

**Regime**: false changes 77 of 717 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.3 % | 104 | 20.0 | 29.4 | 0 | - |
| rising agitated | 17.2 % | 112 | 30.0 | 41.5 | 6 | -0.080 % |
| choppy calm | 11.9 % | 152 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.9 % | 94 | 19.0 | 19.9 | 1213 | 0.257 % |
| falling calm | 25.4 % | 163 | 28.0 | 42.2 | 0 | - |
| falling agitated | 9.1 % | 84 | 23.5 | 29.4 | 11 | -0.684 % |
| unknown | 18.0 % | 230 | 19.0 | 21.2 | 8 | 0.084 % |
