# Backtest of 133-03.b2.b2_calm-broken-low-twenty-days_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b2.b2_calm-broken-low-twenty-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.027877 | 0.0 |
| w2 | 0 | 0.030165 | 0.0 |
| w3 | 0 | -0.156116 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 3 | 0.010674 | 13.412 |
| w9 | 5 | 0.0742 | 52.407 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.07367 | 9.204 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | -0.063919 | -55.759 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.03927 | -14.832 |
| w19 | 7 | -0.108408 | -11.991 |
| w20 | 2 | -0.075853 | 26.386 |
| w21 | 11 | -0.130378 | -41.041 |
| w22 | 8 | -0.083667 | -18.971 |
| w23 | 7 | -0.202971 | -33.952 |
| w24 | 13 | -0.107338 | -49.4 |
| w25 | 12 | -0.061314 | -52.23 |
| w26 | 4 | 0.116738 | 11.105 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.089441 | -37.044 |
| w30 | 1 | -0.048466 | 15.756 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.145121 | 54.003 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | 0.120574 | -1.421 |
| w19 | 4 | 0.091153 | 32.878 |
| w20 | 3 | -0.104218 | -2.539 |
| w21 | 7 | -0.271229 | -27.35 |
| w22 | 1 | 0.202211 | 21.443 |
| w23 | 2 | -0.087012 | 7.401 |
| w24 | 11 | -0.005449 | -57.224 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.008822 | -92.711 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.111798 | -29.624 |
| w30 | 8 | 0.048136 | 46.616 |
| w31 | 8 | -0.091531 | -16.228 |
| w32 | 10 | 0.021666 | -2.625 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 7 | -0.006979 | 30.326 |
| w9 | 4 | 0.015742 | 58.404 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.003518 | 2.523 |
| w13 | 4 | -0.031197 | -27.96 |
| w14 | 7 | -0.05994 | -26.263 |
| w15 | 5 | -0.128587 | -21.256 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.037476 | 25.206 |
| w19 | 6 | 0.123678 | 15.473 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.026014 | -5.462 |
| w22 | 4 | 0.028021 | -8.065 |
| w23 | 22 | 0.112871 | -1.599 |
| w24 | 8 | 0.001742 | -23.775 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.078305 | -48.774 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.264337 | 15.568 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | -0.057454 | 19.122 |
| w21 | 5 | 0.079537 | 11.603 |
| w22 | 5 | -0.046662 | -3.293 |
| w23 | 9 | 0.017944 | 60.294 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.026316 | -58.717 |
| w30 | 4 | -0.032428 | 23.983 |
| w31 | 4 | 0.030765 | 29.564 |
| w32 | 9 | 0.100158 | -53.094 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.083196 | 50.139 |
| w22 | 3 | -0.254848 | -30.676 |
| w23 | 3 | 0.055754 | 38.668 |
| w24 | 12 | -0.010747 | -57.193 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.145305 | 13.453 |
| w27 | 12 | -0.054351 | -60.564 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.01217 | -2.795 |
| w30 | 3 | 0.066411 | 33.813 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.002932 | 7.845 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.016461 | 17.326 |
| w19 | 3 | -0.39126 | -3.655 |
| w20 | 2 | 0.035791 | 26.686 |
| w21 | 4 | 0.004409 | -58.598 |
| w22 | 9 | -0.235842 | -24.639 |
| w23 | 9 | 0.021081 | 6.643 |
| w24 | 16 | 0.042177 | -38.811 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.041755 | -42.628 |
| w30 | 1 | 0.027771 | 11.427 |
| w31 | 3 | 0.135325 | 6.517 |
| w32 | 10 | -0.03172 | -24.395 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.039731 | -16.256 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.030957 | 9.572 |
| w12 | 11 | 0.207599 | 27.994 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.059477 | -14.689 |
| w19 | 2 | 0.144844 | 27.811 |
| w20 | 1 | 0.211342 | 33.147 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.076349 | -29.328 |
| w23 | 13 | -0.1196 | 3.087 |
| w24 | 8 | 0.020497 | -38.756 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.127524 | 3.967 |
| w31 | 5 | 0.037396 | 47.508 |
| w32 | 2 | 0.209467 | 20.688 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 10 | 0.126188 | -13.365 |
| w11 | 6 | -0.068008 | -47.751 |
| w12 | 7 | -0.005584 | 15.969 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | -0.085766 | -87.302 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | 0.012877 | 31.407 |
| w19 | 6 | -0.056789 | 11.743 |
| w21 | 0 | -0.049006 | 0.0 |
| w22 | 0 | -0.041327 | 0.0 |
| w23 | 0 | -0.001326 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.02951 | 6.743 |
| w26 | 8 | -0.063018 | -62.284 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.007478 | -40.925 |
| w30 | 8 | 0.054996 | 28.119 |
| w31 | 1 | 0.090321 | 26.056 |
| w32 | 18 | 0.049805 | -71.198 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | 0.126034 | -29.744 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.003192 | 13.826 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.067916 | 1.301 |
| w22 | 6 | 0.050201 | -17.257 |
| w23 | 15 | 0.049319 | 70.319 |
| w24 | 5 | 0.016491 | -44.362 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.13638 | -27.983 |
| w30 | 5 | 0.14639 | 31.907 |
| w31 | 1 | 0.07874 | 4.702 |
| w32 | 4 | -0.013035 | 16.192 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.054623 | 36.032 |
| w21 | 4 | 0.139497 | 32.975 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.033276 | 3.612 |
| w24 | 9 | 0.079632 | -68.918 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.026693 | -44.588 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.081328 | -2.703 |
| w30 | 6 | -0.057441 | 41.584 |
| w31 | 2 | 0.0287 | 0.505 |
| w32 | 11 | -0.009053 | 36.187 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | -0.079123 | -78.995 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.015797 | -22.05 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.124962 | -32.524 |
| w30 | 1 | -0.031423 | 13.001 |
| w31 | 9 | -0.062465 | -5.988 |
| w32 | 3 | 0.164372 | 3.229 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | 0.035585 | 64.388 |
| w24 | 15 | 0.13845 | -55.355 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.011434 | 2.124 |
| w27 | 2 | 0.002637 | -10.015 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.094697 | -35.385 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.149044 | -0.399 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 6129 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 548 | 0.135 % |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 1560 | -0.396 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 4021 | -0.110 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 5800 | -0.179 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 329 | 0.155 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 518 | 0.175 % |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 1461 | -0.471 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 3821 | -0.115 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 329 | 0.155 % |
