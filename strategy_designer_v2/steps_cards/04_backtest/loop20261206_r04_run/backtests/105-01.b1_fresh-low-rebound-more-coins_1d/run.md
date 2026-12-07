# Backtest of 105-01.b1_fresh-low-rebound-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/105-01.b1_fresh-low-rebound-more-coins_1d.md`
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

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.10439 | -8.257 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | 0.119945 | 1.589 |
| w29 | 9 | -0.01416 | -1.375 |
| w30 | 12 | -0.070013 | -20.128 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.048236 | -1.525 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.052565 | 5.457 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.09006 | 18.563 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | 0.125033 | 7.666 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.106195 | 11.466 |
| w26 | 7 | 0.083501 | 7.548 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | 0.165827 | 19.522 |
| w29 | 2 | 0.073933 | 5.924 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.076659 | 5.47 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 31 | 0.039671 | -12.921 |
| w27 | 6 | 0.00382 | 8.117 |
| w28 | 10 | 0.037294 | -4.727 |
| w29 | 2 | 0.006991 | -1.103 |
| w30 | 5 | -0.101634 | -8.212 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 16 | 0.14358 | 12.536 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.011981 | -4.696 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.009497 | -7.492 |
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
| w20 | 18 | 0.030917 | -9.934 |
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

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.074298 | 0.228 |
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

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 23 | -0.011374 | -7.197 |
| w21 | 5 | 0.002794 | -6.259 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.077282 | 20.62 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.005094 | -5.655 |
| w29 | 2 | 0.095994 | 0.776 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.030022 | -2.158 |
| w32 | 0 | 0.010713 | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 19 | 0.159541 | 13.941 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.033101 | -10.586 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.043439 | 3.112 |
| w29 | 2 | 0.037546 | 0.176 |
| w30 | 1 | -0.082158 | -6.248 |
| w31 | 2 | 0.136721 | 6.675 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.06878 | 10.026 |
| w21 | 3 | 0.044241 | 0.677 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.090857 | 8.842 |
| w26 | 38 | 0.094208 | -5.553 |
| w27 | 10 | -0.086072 | 2.062 |
| w28 | 4 | 0.108464 | 11.412 |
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

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.025466 | -2.17 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.06246 | 9.452 |
| w14 | 16 | -0.10536 | -5.748 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.084875 | 11.61 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.00827 | -0.234 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | 0.105058 | 6.098 |
| w32 | 2 | 0.022854 | 0.884 |


## The regime (common/regime.md, A regime's measures)

26667 coin-days, 2704 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 399 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.7 % | 180 | 36.0 | 45.5 | 0 | - |
| choppy | 22.5 % | 239 | 21.0 | 25.2 | 0 | - |
| falling | 46.8 % | 199 | 60.0 | 62.7 | 2704 | 0.082 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 380 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 207 | 65.0 | 63.1 | 0 | - |
| agitated | 33.3 % | 165 | 41.0 | 53.8 | 2674 | 0.085 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 30 | -0.195 % |

**Regime**: false changes 70 of 692 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 99 | 19.0 | 26.1 | 0 | - |
| rising agitated | 15.9 % | 106 | 30.0 | 40.0 | 0 | - |
| choppy calm | 11.1 % | 137 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 7.1 % | 91 | 20.0 | 20.9 | 0 | - |
| falling calm | 28.2 % | 164 | 31.0 | 45.9 | 0 | - |
| falling agitated | 10.2 % | 87 | 29.0 | 31.4 | 2674 | 0.085 % |
| unknown | 17.7 % | 227 | 19.0 | 20.8 | 30 | -0.195 % |
