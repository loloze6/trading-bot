# Backtest of 107-02.e2.e2_quietest-calm-uptrend-rises_1d

- Plan: `../../../../03_test_plan/loop20261206_r02_run/plans/107-02.e2.e2_quietest-calm-uptrend-rises_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 5 | 0.107322 | 58.427 |
| w3 | 7 | 0.039303 | 84.841 |
| w4 | 3 | -0.133484 | -3.497 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.031459 | -0.267 |
| w11 | 3 | 0.180396 | 28.082 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.079823 | -9.86 |
| w14 | 8 | 0.061337 | 38.131 |
| w15 | 10 | -0.106806 | 95.036 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.173671 | -24.976 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.162117 | 12.107 |
| w23 | 8 | 0.013344 | -11.168 |
| w24 | 2 | 0.032496 | 17.104 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.109291 | 0.852 |
| w28 | 6 | 0.016131 | -7.278 |
| w29 | 8 | -0.014417 | 4.939 |
| w30 | 4 | 0.063412 | -1.532 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.147877 | 23.73 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.098885 | -5.018 |
| w30 | 3 | 0.019711 | -4.214 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 2 | -0.043 | -2.752 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | 0.083755 | 30.54 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.399134 | 8.208 |
| w19 | 1 | -0.10712 | -2.146 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.160405 | -8.756 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.059904 | 58.518 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.09684 | 49.984 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | -0.011161 | -3.492 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.063752 | -5.874 |
| w30 | 3 | 0.001121 | -4.54 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.117847 | 3.471 |

- FILUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.004949 | 8.092 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.089218 | -10.802 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.049873 | 9.751 |
| w25 | 1 | -0.127056 | -2.726 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.028245 | -0.939 |
| w30 | 1 | 0.039525 | -3.413 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | 0.019518 | 20.68 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.127009 | -15.87 |
| w14 | 2 | -0.00445 | 1.131 |
| w15 | 1 | -0.309487 | -15.418 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.138285 | -14.112 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.046895 | 2.752 |
| w22 | 6 | -0.147211 | -14.645 |
| w23 | 3 | -0.173468 | -6.018 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.103044 | 1.462 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.084894 | -8.236 |
| w30 | 2 | 0.000492 | -6.943 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.049935 | -1.608 |
| w30 | 2 | -0.023742 | -8.504 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | -0.009573 | -16.202 |
| w24 | 2 | 0.037472 | 6.665 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.241336 | -14.243 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.038968 | 0.199 |
| w14 | 1 | -0.096613 | -7.765 |
| w15 | 1 | -0.365549 | -16.727 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.166618 | -14.185 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.050999 | 16.653 |
| w25 | 2 | -0.124303 | -6.719 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.038015 | -2.408 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.054147 | 6.621 |
| w30 | 4 | -0.116185 | -7.153 |
| w31 | 1 | -0.139571 | -3.694 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 850 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 1 | -0.069147 | -3.12 |
| w15 | 7 | 0.099654 | 67.069 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.024754 | 1.805 |
| w18 | 5 | -0.18337 | -30.303 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.069796 | 0.0 |
| w22 | 0 | -0.080399 | 0.0 |
| w23 | 0 | 0.149954 | 0.0 |
| w24 | 3 | -0.123648 | -9.369 |
| w25 | 1 | -0.106146 | -11.172 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.094137 | -8.199 |
| w30 | 4 | -0.042281 | -20.667 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 850 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | 0.026613 | 4.554 |
| w8 | 2 | -0.060112 | -7.026 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.04366 | -1.966 |
| w11 | 4 | 0.09834 | 25.565 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.08238 | -12.995 |
| w14 | 3 | 0.134048 | 73.887 |
| w15 | 2 | -0.118424 | -8.161 |
| w16 | 2 | 0.332872 | 22.118 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.063027 | 6.261 |
| w19 | 1 | -0.093612 | -23.636 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.049859 | 18.663 |
| w23 | 12 | 0.021509 | -13.924 |
| w24 | 2 | 0.027261 | 7.3 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.004857 | -1.908 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25447 coin-days, 3206 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.7 % | 179 | 35.0 | 46.5 | 2816 | 0.119 % |
| choppy | 22.9 % | 233 | 21.0 | 25.0 | 390 | -0.042 % |
| falling | 44.4 % | 188 | 58.0 | 60.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 375 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.8 % | 189 | 63.0 | 61.6 | 2907 | 0.102 % |
| agitated | 35.8 % | 173 | 42.0 | 52.7 | 0 | - |
| unknown | 18.4 % | 222 | 19.0 | 21.1 | 299 | 0.076 % |

**Regime**: false changes 63 of 679 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.7 % | 99 | 18.0 | 27.5 | 2580 | 0.131 % |
| rising agitated | 16.3 % | 110 | 27.0 | 37.7 | 0 | - |
| choppy calm | 10.6 % | 131 | 19.0 | 20.7 | 327 | -0.126 % |
| choppy agitated | 7.8 % | 95 | 19.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 138 | 30.5 | 45.0 | 0 | - |
| falling agitated | 11.8 % | 93 | 31.0 | 32.3 | 0 | - |
| unknown | 18.4 % | 222 | 19.0 | 21.1 | 299 | 0.076 % |
