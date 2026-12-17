# Backtest of 133-03.b2.b1_calm-broken-low-more-coins_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b2.b1_calm-broken-low-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.020638 | 0.0 |
| w2 | 0 | -0.01392 | 0.0 |
| w3 | 0 | -0.167828 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 5 | -0.035438 | 1.272 |
| w9 | 4 | 0.112748 | 15.317 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | -0.121065 | -10.948 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.08479 | -1.266 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.10017 | -12.46 |
| w19 | 10 | -0.052346 | -2.161 |
| w20 | 3 | -0.111097 | 11.153 |
| w21 | 13 | -0.197628 | -34.584 |
| w22 | 10 | -0.082513 | -4.177 |
| w23 | 11 | -0.10009 | -30.07 |
| w24 | 6 | -0.106642 | -4.567 |
| w25 | 16 | -0.069539 | -33.195 |
| w26 | 3 | 0.084254 | 17.777 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.091146 | -1.629 |
| w30 | 8 | -0.106798 | -15.215 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.280473 | 24.145 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | 0.020139 | -2.544 |
| w19 | 4 | 0.158906 | 13.888 |
| w20 | 0 | -0.111424 | 0.0 |
| w21 | 2 | -0.372441 | -11.091 |
| w22 | 11 | -0.001254 | 3.53 |
| w23 | 0 | -0.073811 | 0.0 |
| w24 | 9 | -0.011829 | -14.316 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.0038 | -15.948 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.186131 | -19.712 |
| w30 | 11 | -0.046013 | 21.33 |
| w31 | 7 | -0.017565 | 9.208 |
| w32 | 16 | 0.002425 | -14.334 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | -0.013729 | 0.293 |
| w9 | 6 | 0.105125 | 52.352 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | 0.218157 | 13.821 |
| w13 | 3 | 0.010725 | -22.368 |
| w14 | 6 | -0.013138 | -8.854 |
| w15 | 2 | -0.083424 | -6.617 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.007831 | 13.648 |
| w19 | 14 | -0.009107 | 6.256 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.010199 | -0.271 |
| w22 | 11 | 0.015637 | -14.054 |
| w23 | 23 | 0.183645 | 0.705 |
| w24 | 16 | 0.004044 | -17.33 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.109355 | -2.225 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.044138 | 1.286 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.046384 | 2.184 |
| w21 | 5 | 0.391699 | 18.907 |
| w22 | 15 | -0.034273 | -8.258 |
| w23 | 15 | -0.068192 | 9.816 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.060239 | -44.332 |
| w30 | 1 | 0.002322 | 2.729 |
| w31 | 6 | -0.044784 | 2.055 |
| w32 | 20 | 0.033286 | -24.3 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.022905 | 28.957 |
| w22 | 2 | -0.254848 | -4.594 |
| w23 | 5 | 0.018986 | 6.435 |
| w24 | 2 | -0.026774 | -1.232 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.058392 | -0.928 |
| w27 | 5 | 0.05527 | -17.103 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.190146 | -10.24 |
| w30 | 7 | 0.095912 | 30.472 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.16322 | -13.504 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.055327 | -1.714 |
| w19 | 1 | -0.39126 | -0.025 |
| w20 | 5 | 0.202117 | 13.333 |
| w21 | 2 | -0.016312 | -3.566 |
| w22 | 9 | -0.156996 | -17.849 |
| w23 | 20 | -0.133502 | -11.699 |
| w24 | 6 | -0.009164 | -11.489 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.172858 | -16.21 |
| w30 | 0 | 0.021781 | 0.0 |
| w31 | 1 | 0.189416 | 11.684 |
| w32 | 12 | -0.038996 | -1.524 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.091575 | -2.929 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.000155 | 8.218 |
| w12 | 8 | 0.120639 | 14.087 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.045663 | -10.548 |
| w19 | 2 | 0.16985 | 46.591 |
| w20 | 2 | 0.268333 | 26.869 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.059363 | -27.025 |
| w23 | 21 | -0.148022 | -3.279 |
| w24 | 12 | 0.076705 | -8.058 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.14118 | -2.552 |
| w31 | 4 | -0.154172 | 2.957 |
| w32 | 5 | 0.256184 | 17.011 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 10 | -0.037567 | -4.752 |
| w11 | 8 | -0.10218 | -57.386 |
| w12 | 3 | 0.001029 | 0.036 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.080358 | -5.345 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.072658 | 10.743 |
| w19 | 10 | -0.067825 | 11.313 |
| w21 | 0 | -0.085467 | 0.0 |
| w22 | 0 | -0.017815 | 0.0 |
| w23 | 0 | -0.00719 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.047067 | 15.471 |
| w26 | 5 | -0.098017 | -33.208 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.134503 | -10.982 |
| w30 | 23 | 0.027439 | 32.053 |
| w31 | 0 | 0.090321 | 0.0 |
| w32 | 24 | -0.005743 | -14.353 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.111526 | -8.358 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | 0.024995 | 17.999 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.023673 | -0.236 |
| w22 | 1 | 0.17347 | 0.936 |
| w23 | 31 | -0.055479 | 26.64 |
| w24 | 0 | 0.023272 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.08641 | -16.576 |
| w30 | 5 | 0.214295 | 25.09 |
| w31 | 0 | 0.079276 | 0.0 |
| w32 | 5 | 0.008532 | 19.635 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.038825 | 6.418 |
| w21 | 1 | 0.391553 | 6.506 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.066133 | 0.0 |
| w24 | 12 | 0.045602 | -33.125 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.045451 | -6.168 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.081328 | -1.257 |
| w30 | 8 | -0.104028 | 17.13 |
| w31 | 0 | 0.000943 | 0.0 |
| w32 | 7 | 0.03692 | 12.497 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | 0.054426 | -27.043 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.052286 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | 0.074317 | 0.0 |
| w30 | 4 | -0.025239 | -9.912 |
| w31 | 1 | 0.049259 | 6.015 |
| w32 | 4 | 0.152669 | 18.564 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 20 | -0.215489 | 6.594 |
| w24 | 18 | 0.065902 | -26.838 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.026169 | 2.266 |
| w27 | 2 | -0.031971 | -1.069 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.127803 | -24.219 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.048853 | -11.582 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 3654 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 377 | -0.167 % |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 924 | -0.012 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 2353 | -0.034 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 3579 | -0.044 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 75 | 0.056 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 377 | -0.167 % |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 892 | -0.018 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 2310 | -0.034 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 75 | 0.056 % |
