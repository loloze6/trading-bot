# Backtest of 105-01_fresh-low-agitated-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r09_run/plans/105-01_fresh-low-agitated-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | 0.099801 | 12.206 |
| w8 | 2 | 0.122276 | 0.756 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | -0.01713 | 7.393 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.077605 | 4.93 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 17 | 0.163702 | 24.043 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | -0.005444 | -11.317 |
| w21 | 1 | 0.104597 | 11.001 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.028059 | 6.313 |
| w28 | 2 | 0.133889 | 7.131 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 22 | 0.182835 | 20.34 |
| w32 | 2 | 0.10159 | -1.028 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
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

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.049612 | 4.711 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.10035 | 19.027 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.126937 | 8.388 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 20 | -0.000571 | -3.632 |
| w26 | 8 | 0.063653 | 5.905 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.110919 | 20.795 |
| w32 | 12 | -0.009766 | 3.423 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.077282 | 20.62 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.005094 | -5.655 |
| w29 | 2 | 0.095994 | 0.776 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.030022 | -2.158 |
| w32 | 0 | 0.010713 | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.05536 | -28.364 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | 0.076581 | -3.739 |
| w29 | 1 | -0.098023 | -1.337 |
| w30 | 9 | 0.002948 | 9.701 |
| w31 | 7 | -0.162923 | -25.123 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.167706 | 19.795 |
| w27 | 6 | -0.042435 | 8.133 |
| w28 | 10 | 0.123557 | 5.858 |
| w29 | 2 | -0.14515 | -4.936 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.011981 | -4.696 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.009497 | -7.492 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.088206 | 3.416 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.065803 | -23.354 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | 0.091267 | 4.868 |
| w29 | 7 | 0.033126 | 2.846 |
| w30 | 8 | 0.017248 | -10.614 |
| w31 | 2 | 0.218235 | 6.16 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | 0.045058 | 18.133 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.04168 | 3.139 |
| w14 | 12 | -0.013945 | 5.217 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.139734 | 28.785 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | 0.081797 | -0.621 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.01706 | -4.436 |
| w24 | 9 | -0.052414 | -2.186 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.049959 | -1.381 |
| w27 | 9 | -0.066461 | -3.064 |
| w28 | 8 | 0.001357 | -2.121 |
| w29 | 2 | 0.012207 | 0.657 |
| w30 | 11 | 0.057155 | 1.719 |
| w31 | 2 | 0.06126 | 0.751 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.093071 | -12.295 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.069422 | -1.937 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.034014 | -13.053 |
| w31 | 14 | 0.03201 | -4.993 |
| w32 | 2 | 0.139482 | 4.453 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 13 | 0.054259 | 6.43 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.098589 | 26.741 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | 0.100553 | -8.201 |
| w21 | 16 | 0.042517 | 0.948 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.001066 | -0.185 |
| w27 | 8 | -0.003889 | 4.439 |
| w28 | 9 | 0.098941 | 8.628 |
| w29 | 2 | 0.074762 | 0.823 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | 0.046687 | -0.347 |
| w32 | 13 | 0.183329 | 35.441 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.071283 | -11.488 |
| w22 | 6 | 0.163735 | 12.761 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.07533 | -22.619 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.068221 | 1.327 |
| w29 | 5 | -0.146546 | -7.414 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22644 coin-days, 2388 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 42 of 322 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.3 % | 146 | 39.0 | 53.2 | 0 | - |
| choppy | 22.6 % | 197 | 23.0 | 25.9 | 4 | 1.127 % |
| falling | 43.1 % | 165 | 60.0 | 59.2 | 2384 | 0.071 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 319 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 168 | 67.0 | 63.6 | 0 | - |
| agitated | 35.0 % | 151 | 41.0 | 52.5 | 2376 | 0.073 % |
| unknown | 17.8 % | 186 | 19.0 | 21.7 | 12 | -0.152 % |

**Regime**: false changes 53 of 585 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 84 | 20.0 | 29.5 | 0 | - |
| rising agitated | 17.5 % | 93 | 27.0 | 42.7 | 0 | - |
| choppy calm | 11.6 % | 120 | 19.0 | 22.0 | 0 | - |
| choppy agitated | 6.7 % | 79 | 19.0 | 19.3 | 4 | 1.127 % |
| falling calm | 24.6 % | 129 | 31.0 | 43.2 | 0 | - |
| falling agitated | 10.7 % | 80 | 30.5 | 30.2 | 2372 | 0.072 % |
| unknown | 17.8 % | 186 | 19.0 | 21.7 | 12 | -0.152 % |
