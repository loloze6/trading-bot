# Backtest of 076-02.b1_wide-day-low-close-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r01_run/plans/076-02.b1_wide-day-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.225386 | 17.102 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.070989 | 4.021 |
| w16 | 6 | 0.117688 | 14.388 |
| w17 | 2 | 0.050819 | 2.115 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.040802 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.045827 | 3.475 |
| w25 | 1 | 0.017991 | 0.411 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.053351 | 1.145 |
| w28 | 1 | 0.228857 | 8.611 |
| w29 | 1 | 0.033845 | 1.45 |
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
| w13 | 4 | -0.004596 | 0.263 |
| w14 | 3 | 0.010071 | 0.7 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.075956 | 11.496 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.039007 | -17.851 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.08574 | 6.581 |
| w29 | 6 | -0.119013 | -6.752 |
| w30 | 7 | 0.017493 | -0.805 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.021118 | 0.965 |
| w14 | 2 | 0.230173 | 6.192 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.267495 | 47.171 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | -0.059227 | -6.974 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.323054 | 26.884 |
| w26 | 3 | 0.245951 | 17.005 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.027246 | -7.286 |
| w30 | 5 | 0.105095 | 10.892 |
| w31 | 10 | 0.135398 | 12.743 |
| w32 | 6 | 0.110798 | 19.06 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.075417 | -10.039 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.037988 | 0.348 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.087527 | -8.376 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.072696 | 2.903 |
| w22 | 8 | 0.080042 | 8.366 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.150316 | -19.574 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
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
| w25 | 4 | 0.053305 | 2.501 |
| w26 | 2 | 0.007968 | -0.23 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.083694 | 6.497 |
| w29 | 5 | 0.027785 | 2.07 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.075314 | 7.702 |
| w14 | 3 | -0.041508 | -1.101 |
| w15 | 14 | 0.104199 | 15.578 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.203823 | 16.023 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.164992 | 18.472 |
| w26 | 6 | 0.014154 | 2.622 |
| w27 | 12 | -0.037735 | -1.893 |
| w28 | 6 | 0.029448 | -0.043 |
| w29 | 5 | 0.090463 | 7.701 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | -0.031217 | -6.887 |
| w32 | 2 | 0.153621 | 8.093 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 9 | 0.182531 | 16.682 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.054438 | 1.971 |
| w13 | 1 | None | -0.028 |
| w14 | 5 | 0.066501 | 2.975 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.00843 | 0.279 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.004538 | 0.521 |
| w27 | 10 | -0.12886 | -8.303 |
| w28 | 5 | 0.196512 | 16.137 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.123276 | 5.458 |
| w26 | 5 | -0.120259 | -9.02 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.072641 | 4.22 |
| w29 | 3 | -0.001195 | 1.141 |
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
| w25 | 2 | -0.135061 | -10.579 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.070286 | -2.794 |
| w28 | 3 | -0.114378 | -9.509 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 15 | 0.067915 | 25.685 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.050643 | 2.356 |
| w11 | 1 | 0.015551 | 0.621 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 11 | 0.015298 | 6.991 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.210747 | 11.087 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.226494 | -19.485 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.001398 | -2.254 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.033122 | 0.986 |
| w29 | 5 | -0.029265 | -2.729 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25808 coin-days, 404 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 409 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.5 % | 180 | 35.5 | 48.0 | 0 | - |
| choppy | 24.4 % | 252 | 21.0 | 25.0 | 404 | 0.679 % |
| falling | 42.1 % | 189 | 48.0 | 57.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 385 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.9 % | 195 | 64.0 | 60.7 | 0 | - |
| agitated | 35.4 % | 171 | 42.0 | 53.5 | 404 | 0.679 % |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 0 | - |

**Regime**: false changes 86 of 713 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.2 % | 103 | 19.0 | 28.0 | 0 | - |
| rising agitated | 16.6 % | 107 | 28.0 | 40.0 | 0 | - |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 8.3 % | 103 | 20.0 | 20.7 | 404 | 0.679 % |
| falling calm | 23.0 % | 145 | 28.0 | 41.0 | 0 | - |
| falling agitated | 10.5 % | 96 | 23.5 | 28.4 | 0 | - |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 0 | - |
