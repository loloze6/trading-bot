# Backtest of 076-02_choppy-agitated-low-close-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r01_run/plans/076-02_choppy-agitated-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.055104 | -0.942 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.024455 | 1.108 |
| w16 | 18 | 0.004401 | 7.752 |
| w17 | 8 | -0.020181 | -1.661 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.003289 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.002876 | 2.999 |
| w25 | 9 | -0.011408 | -2.133 |
| w26 | 4 | -0.035358 | -1.049 |
| w27 | 26 | -0.096147 | -1.596 |
| w28 | 11 | 0.143594 | 10.427 |
| w29 | 1 | -0.062518 | -2.952 |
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
| w13 | 12 | 0.123409 | 9.07 |
| w14 | 5 | -0.096382 | -1.382 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | 1e-06 | 2.804 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | 0.02379 | -5.841 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.097875 | 5.422 |
| w29 | 17 | -0.16281 | -6.615 |
| w30 | 9 | 0.007565 | -1.105 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 12 | 0.178528 | 11.974 |
| w14 | 13 | 0.063263 | 5.408 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 26 | 0.148353 | 17.465 |
| w18 | 1 | 0.008212 | 0.016 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | -0.090072 | -8.078 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.171269 | 3.635 |
| w26 | 3 | 0.205139 | 11.84 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.000771 | -3.734 |
| w30 | 6 | 0.008837 | 1.597 |
| w31 | 24 | 0.099845 | 11.071 |
| w32 | 10 | 0.136089 | 16.652 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.123386 | -12.59 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.032296 | -0.403 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.106389 | -12.511 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | 0.09478 | 5.808 |
| w22 | 9 | 0.081723 | 5.561 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | -0.018465 | -8.089 |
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
| w25 | 10 | -0.024991 | -3.288 |
| w26 | 7 | -0.025834 | -2.952 |
| w27 | 0 | None | 0.0 |
| w28 | 20 | 0.032339 | 1.661 |
| w29 | 12 | -0.091735 | -6.871 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 16 | 0.069538 | 9.99 |
| w14 | 9 | 0.131693 | 13.94 |
| w15 | 23 | 0.179816 | 17.85 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | -0.008958 | -2.489 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | 0.046267 | 1.13 |
| w26 | 11 | 0.00207 | 2.015 |
| w27 | 19 | -0.006663 | 3.244 |
| w28 | 11 | -0.043786 | -5.274 |
| w29 | 8 | 0.022029 | 1.097 |
| w30 | 0 | None | 0.0 |
| w31 | 28 | -0.030229 | -7.327 |
| w32 | 7 | 0.154202 | 11.286 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 24 | 0.239572 | 22.569 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.067057 | 1.18 |
| w13 | 1 | None | -0.016 |
| w14 | 7 | -0.223973 | -4.077 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.012133 | -1.025 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.079696 | -6.179 |
| w27 | 14 | -0.099495 | -5.037 |
| w28 | 13 | 0.187999 | 16.016 |
| w29 | 3 | -0.040487 | -1.179 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.022958 | -0.028 |
| w26 | 11 | -0.050929 | -2.733 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.119185 | 7.714 |
| w29 | 10 | 0.009084 | 1.472 |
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
| w25 | 6 | -0.09587 | -6.505 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.110204 | 2.039 |
| w28 | 13 | -0.111872 | -11.884 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 28 | 0.049099 | 21.135 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.159186 | 12.158 |
| w11 | 3 | 0.044607 | 2.221 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 15 | 0.083267 | 13.259 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | -0.047055 | -4.245 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 14 | -0.152475 | -10.821 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.039252 | -2.847 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.018451 | 0.531 |
| w29 | 10 | -0.012711 | -0.688 |
| w30 | 3 | -0.044692 | -1.373 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25808 coin-days, 944 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 409 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.5 % | 180 | 35.5 | 48.0 | 0 | - |
| choppy | 24.4 % | 252 | 21.0 | 25.0 | 944 | 0.174 % |
| falling | 42.1 % | 189 | 48.0 | 57.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 385 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.9 % | 195 | 64.0 | 60.7 | 0 | - |
| agitated | 35.4 % | 171 | 42.0 | 53.5 | 944 | 0.174 % |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 0 | - |

**Regime**: false changes 86 of 713 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.2 % | 103 | 19.0 | 28.0 | 0 | - |
| rising agitated | 16.6 % | 107 | 28.0 | 40.0 | 0 | - |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 8.3 % | 103 | 20.0 | 20.7 | 944 | 0.174 % |
| falling calm | 23.0 % | 145 | 28.0 | 41.0 | 0 | - |
| falling agitated | 10.5 % | 96 | 23.5 | 28.4 | 0 | - |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 0 | - |
