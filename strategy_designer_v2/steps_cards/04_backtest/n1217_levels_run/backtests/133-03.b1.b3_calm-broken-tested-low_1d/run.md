# Backtest of 133-03.b1.b3_calm-broken-tested-low_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b1.b3_calm-broken-tested-low_1d.md`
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
| w8 | 12 | -0.035438 | 0.553 |
| w9 | 4 | 0.112748 | 6.44 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | -0.121065 | -7.328 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.08479 | -0.826 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.10017 | -8.424 |
| w19 | 11 | -0.052346 | 3.119 |
| w20 | 4 | -0.111097 | 1.719 |
| w21 | 20 | -0.197628 | -21.502 |
| w22 | 11 | -0.082513 | -2.06 |
| w23 | 8 | -0.10009 | -17.291 |
| w24 | 6 | -0.106642 | -4.314 |
| w25 | 23 | -0.069539 | -26.555 |
| w26 | 5 | 0.084254 | 10.757 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.091146 | -2.029 |
| w30 | 6 | -0.106798 | -12.398 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.280473 | 27.107 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | 0.020139 | -2.661 |
| w19 | 4 | 0.158906 | 15.878 |
| w20 | 0 | -0.111424 | 0.0 |
| w21 | 2 | -0.372441 | -3.789 |
| w22 | 21 | -0.001254 | 1.534 |
| w23 | 0 | -0.073811 | 0.0 |
| w24 | 9 | -0.011829 | -10.869 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.0038 | -8.29 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.186131 | -17.96 |
| w30 | 18 | -0.046013 | 20.569 |
| w31 | 9 | -0.017565 | 0.538 |
| w32 | 13 | 0.002425 | -5.869 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | -0.013729 | 0.01 |
| w9 | 15 | 0.105125 | 38.692 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | 0.218157 | 14.563 |
| w13 | 2 | 0.010725 | -23.147 |
| w14 | 5 | -0.013138 | -11.18 |
| w15 | 2 | -0.083424 | -6.811 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.007831 | 1.736 |
| w19 | 18 | -0.009107 | 7.727 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.010199 | -0.371 |
| w22 | 24 | 0.015637 | -15.185 |
| w23 | 34 | 0.183645 | 14.876 |
| w24 | 19 | 0.004044 | -15.728 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.109355 | -1.779 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.044138 | 2.529 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.046384 | -0.923 |
| w21 | 4 | 0.391699 | 13.129 |
| w22 | 15 | -0.034273 | -8.158 |
| w23 | 17 | -0.068192 | 0.442 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.060239 | -17.827 |
| w30 | 1 | 0.002322 | 1.366 |
| w31 | 7 | -0.044784 | 0.022 |
| w32 | 20 | 0.033286 | 0.153 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 7 | 0.022905 | 24.931 |
| w22 | 2 | -0.254848 | -1.27 |
| w23 | 5 | 0.018986 | 1.932 |
| w24 | 2 | -0.026774 | -1.928 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.058392 | -1.295 |
| w27 | 7 | 0.05527 | -12.011 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.190146 | -7.399 |
| w30 | 17 | 0.095912 | 25.548 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.16322 | -28.107 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.055327 | -2.512 |
| w19 | 1 | -0.39126 | -0.025 |
| w20 | 5 | 0.202117 | 9.92 |
| w21 | 2 | -0.016312 | -0.418 |
| w22 | 11 | -0.156996 | -21.819 |
| w23 | 28 | -0.133502 | -17.009 |
| w24 | 16 | -0.009164 | -13.417 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.172858 | -7.407 |
| w30 | 0 | 0.021781 | 0.0 |
| w31 | 1 | 0.189416 | 6.376 |
| w32 | 13 | -0.038996 | -0.832 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.091575 | -1.227 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.000155 | 5.732 |
| w12 | 10 | 0.120639 | 11.625 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.045663 | 1.55 |
| w19 | 2 | 0.16985 | 21.185 |
| w20 | 2 | 0.268333 | 30.369 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.059363 | -22.258 |
| w23 | 26 | -0.148022 | -11.861 |
| w24 | 23 | 0.076705 | -5.247 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.14118 | -9.491 |
| w31 | 4 | -0.154172 | -3.27 |
| w32 | 8 | 0.256184 | 15.979 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 11 | -0.037567 | -6.339 |
| w11 | 8 | -0.10218 | -44.704 |
| w12 | 3 | 0.001029 | 0.114 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.080358 | -3.488 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.072658 | 11.849 |
| w19 | 13 | -0.067825 | 10.087 |
| w21 | 0 | -0.085467 | 0.0 |
| w22 | 0 | -0.017815 | 0.0 |
| w23 | 0 | -0.00719 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.047067 | 8.126 |
| w26 | 4 | -0.098017 | -18.06 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.134503 | -6.628 |
| w30 | 23 | 0.027439 | 24.676 |
| w31 | 0 | 0.090321 | 0.0 |
| w32 | 21 | -0.005743 | -12.085 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.111526 | -2.794 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 13 | 0.024995 | 9.565 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.023673 | -0.236 |
| w22 | 2 | 0.17347 | 1.943 |
| w23 | 42 | -0.055479 | 15.427 |
| w24 | 0 | 0.023272 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.08641 | -7.77 |
| w30 | 5 | 0.214295 | 35.24 |
| w31 | 0 | 0.079276 | 0.0 |
| w32 | 12 | 0.008532 | 12.521 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.038825 | 0.617 |
| w21 | 1 | 0.391553 | 5.92 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.066133 | 0.0 |
| w24 | 17 | 0.045602 | -13.431 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.045451 | -3.9 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.081328 | -1.722 |
| w30 | 13 | -0.104028 | -3.396 |
| w31 | 0 | 0.000943 | 0.0 |
| w32 | 8 | 0.03692 | 9.205 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 27 | 0.054426 | -21.007 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.052286 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | 0.074317 | 0.0 |
| w30 | 4 | -0.025239 | -5.583 |
| w31 | 2 | 0.049259 | 4.068 |
| w32 | 4 | 0.152669 | 16.239 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 19 | -0.215489 | 1.172 |
| w24 | 17 | 0.065902 | -17.274 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.026169 | 1.608 |
| w27 | 2 | -0.031971 | -0.576 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.127803 | -12.006 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.048853 | -4.755 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 2668 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 267 | -0.183 % |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 640 | 0.053 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 1761 | -0.033 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 2645 | -0.035 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 23 | 0.851 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 267 | -0.183 % |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 628 | 0.037 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 1750 | -0.038 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 23 | 0.851 % |
