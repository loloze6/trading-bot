# Backtest of 060-02_falling-calm-low-to-close-fade_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/060-02_falling-calm-low-to-close-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w7 | 0 | None | 0.0 |
| w8 | 25 | -0.039064 | -8.011 |
| w9 | 16 | -0.035589 | 6.228 |
| w10 | 4 | -0.290377 | -34.435 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.024423 | -2.343 |
| w13 | 6 | -0.040779 | -12.69 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 22 | 0.033618 | 4.913 |
| w20 | 3 | 0.117825 | 12.623 |
| w21 | 13 | 0.108886 | 18.494 |
| w22 | 3 | -0.195664 | -25.924 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.118792 | 6.654 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.191892 | -12.446 |
| w31 | 3 | 0.0953 | 10.221 |
| w32 | 15 | -0.022346 | -5.76 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | 0.110617 | 8.455 |
| w19 | 26 | -0.056001 | -10.711 |
| w20 | 2 | 0.139985 | 11.17 |
| w21 | 20 | 0.040954 | 11.624 |
| w22 | 12 | -0.077937 | -24.587 |
| w23 | 4 | 0.024382 | 1.59 |
| w24 | 16 | -0.032446 | -33.748 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.035753 | 3.236 |
| w27 | 7 | -0.098484 | -27.224 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.20642 | -27.7 |
| w30 | 12 | -0.010079 | 2.513 |
| w31 | 7 | 0.120639 | 13.995 |
| w32 | 26 | -0.167392 | -33.763 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 14 | -0.081468 | -10.881 |
| w13 | 5 | -0.07945 | -18.126 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.051322 | -6.518 |
| w19 | 11 | -0.052905 | -8.881 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.03162 | -1.837 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.266015 | -18.878 |
| w24 | 10 | -0.040179 | -11.369 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.008407 | -8.879 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | 0.056027 | 10.407 |
| w31 | 14 | 0.046003 | 9.014 |
| w32 | 21 | 0.05227 | -7.112 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | -0.006246 | -31.206 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.097264 | 11.044 |
| w27 | 18 | -0.082164 | -28.894 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | 0.005782 | -7.347 |
| w30 | 12 | 0.013057 | 2.052 |
| w31 | 2 | 0.097755 | 4.284 |
| w32 | 19 | -0.011774 | -13.74 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | -0.116075 | -31.778 |
| w22 | 2 | -0.02424 | -1.727 |
| w23 | 26 | -0.024647 | -7.046 |
| w24 | 17 | -0.052435 | -28.28 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.181495 | -30.185 |
| w30 | 3 | -0.022279 | -0.428 |
| w31 | 24 | 0.081921 | 9.864 |
| w32 | 34 | -0.043913 | -11.116 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | -0.025575 | -26.526 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.007493 | -1.513 |
| w27 | 22 | -0.115714 | -33.693 |
| w28 | 1 | 0.070087 | 3.449 |
| w29 | 16 | -0.097796 | -20.286 |
| w30 | 17 | 0.09243 | 16.386 |
| w31 | 17 | 0.052668 | 9.232 |
| w32 | 31 | -0.033092 | -18.266 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.052405 | 6.071 |
| w14 | 9 | -0.014739 | -6.744 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 25 | 0.023446 | 5.85 |
| w21 | 0 | -0.01989 | 0.0 |
| w22 | 0 | 0.073348 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.08276 | -13.757 |
| w26 | 7 | -0.10867 | -18.836 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.084884 | -13.467 |
| w30 | 7 | 0.016994 | 2.404 |
| w31 | 2 | 0.094754 | 7.457 |
| w32 | 21 | -0.290284 | -52.619 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 19 | -0.159843 | -30.768 |
| w22 | 6 | 0.120396 | 9.267 |
| w23 | 30 | 0.100622 | 24.173 |
| w24 | 26 | 0.00932 | -31.857 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.064005 | 5.939 |
| w27 | 24 | 0.018724 | -29.403 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.133382 | -21.268 |
| w30 | 11 | -0.002939 | 1.118 |
| w31 | 21 | -0.049747 | -16.015 |
| w32 | 8 | -0.117311 | -21.5 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 3 | 0.130216 | 8.873 |
| w27 | 10 | -0.057961 | -17.887 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.053438 | -6.408 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | 0.023387 | -2.473 |
| w32 | 4 | -0.052895 | -10.498 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.043892 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 23 | 0.099161 | 29.396 |
| w9 | 27 | -0.118125 | -15.055 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 21 | 0.179369 | 36.199 |
| w13 | 11 | 0.016721 | -1.793 |
| w14 | 9 | 0.081147 | 5.727 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.024888 | -2.299 |
| w19 | 33 | 0.034109 | 9.249 |
| w20 | 7 | 0.138774 | 23.96 |
| w21 | 17 | -0.019279 | -10.509 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 23 | -0.044632 | -19.994 |
| w25 | 2 | -0.00828 | -1.361 |
| w26 | 9 | 0.268151 | 26.794 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.127819 | -16.697 |
| w30 | 0 | None | 0.0 |
| w31 | 22 | 0.196354 | 43.727 |
| w32 | 32 | 0.009524 | -7.601 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | 0.019185 | 2.372 |
| w20 | 18 | -0.03869 | -9.249 |
| w21 | 12 | -0.11517 | -19.365 |
| w22 | 5 | -0.13233 | -13.885 |
| w23 | 22 | 0.068718 | 18.354 |
| w24 | 21 | -0.050452 | -36.055 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.119905 | 16.108 |
| w27 | 3 | -0.039083 | -7.035 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.157021 | -20.755 |
| w30 | 0 | None | 0.0 |
| w31 | 17 | 0.015248 | -8.863 |
| w32 | 21 | -0.001235 | -5.075 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 1627 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 0 | - |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 1627 | -0.328 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 1627 | -0.328 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 0 | - |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 1627 | -0.328 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |
