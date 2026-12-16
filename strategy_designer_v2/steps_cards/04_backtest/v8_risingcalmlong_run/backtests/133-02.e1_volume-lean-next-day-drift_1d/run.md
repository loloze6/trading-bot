# Backtest of 133-02.e1_volume-lean-next-day-drift_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-02.e1_volume-lean-next-day-drift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 2 | -0.06261 | -1.051 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 1 | 0.064734 | -0.009 |
| w15 | 14 | 0.179397 | 53.485 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.050211 | 2.469 |
| w18 | 5 | -0.14227 | -9.415 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.007056 | 0.0 |
| w23 | 0 | 0.086095 | 0.0 |
| w24 | 3 | 0.005269 | 0.014 |
| w25 | 2 | -0.114529 | -3.845 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.108411 | -4.284 |
| w30 | 15 | 0.035655 | -6.207 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.146564 | -4.222 |
| w16 | 4 | -0.087347 | -5.136 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.033853 | 1.375 |
| w19 | 3 | -0.104741 | -2.219 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.149468 | -6.616 |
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

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 19 | -0.029697 | -6.345 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 15 | 0.117379 | 39.297 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.168265 | 4.677 |
| w19 | 3 | -0.08506 | -3.808 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.133016 | 50.999 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.092885 | 41.149 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.151001 | -13.986 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.0467 | 1.533 |
| w30 | 4 | -0.096021 | -3.553 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.269085 | 2.875 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.103237 | -3.213 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.004822 | -0.101 |
| w18 | 5 | -0.175234 | -7.948 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.05869 | -2.132 |
| w25 | 2 | -0.1185 | -10.306 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.009578 | 0.142 |
| w30 | 6 | -0.040166 | -1.597 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | 0.219986 | 134.094 |
| w5 | 0 | None | 0.0 |
| w6 | 25 | 0.052131 | 18.574 |
| w7 | 0 | -0.041138 | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.153168 | -2.695 |
| w11 | 21 | 0.050883 | 11.249 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.121683 | -6.574 |
| w14 | 19 | 0.212725 | 58.232 |
| w15 | 9 | 0.024846 | 1.831 |
| w16 | 2 | 0.352674 | 29.242 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | 0.092768 | 6.049 |
| w19 | 3 | -0.013326 | -0.363 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.019098 | 12.329 |
| w23 | 30 | 0.028995 | -0.65 |
| w24 | 7 | -0.056491 | -0.647 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.111322 | 3.768 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | 0.026811 | 2.702 |
| w2 | 22 | -0.017275 | 0.739 |
| w3 | 33 | 0.067294 | 57.443 |
| w4 | 3 | -0.210223 | -12.137 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.05476 | 1.966 |
| w11 | 10 | 0.066787 | 16.363 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.053492 | -1.313 |
| w14 | 15 | -0.057301 | -3.722 |
| w15 | 18 | 0.021097 | 25.012 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.092453 | -4.076 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | 0.040146 | 17.059 |
| w23 | 41 | -0.084928 | -19.152 |
| w24 | 21 | -0.075316 | 4.403 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.017322 | 5.691 |
| w28 | 6 | 0.090277 | 2.832 |
| w29 | 11 | -0.033394 | -2.893 |
| w30 | 17 | -0.0135 | -5.906 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | -0.058209 | -1.786 |
| w11 | 22 | 0.075768 | 5.041 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.026251 | -0.367 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.149616 | -6.046 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.038159 | -0.859 |
| w25 | 0 | -0.118775 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.030441 | 2.529 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.030765 | 2.183 |
| w30 | 21 | -0.129846 | -21.688 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | 0.057071 | 0.688 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.115969 | -4.255 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.030418 | -2.599 |
| w30 | 13 | -0.086865 | -9.21 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | 0.07638 | 17.461 |
| w25 | 2 | 0.189558 | 12.739 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.046088 | -1.993 |
| w30 | 3 | 0.040438 | 0.4 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | -0.094198 | -0.672 |
| w23 | 24 | -0.033406 | -6.976 |
| w24 | 28 | 0.236323 | 134.314 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.064042 | -7.258 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.135973 | -1.084 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.068302 | -6.414 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 1536 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 1536 | 0.303 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 0 | - |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 1536 | 0.303 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 0 | - |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 1536 | 0.303 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 0 | - |
