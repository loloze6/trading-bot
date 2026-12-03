# Backtest of 040-02.b1_calm-downtrend-falls-continue-all-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/040-02.b1_calm-downtrend-falls-continue-all-coins_1d.md`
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
| w8 | 43 | -0.001974 | -0.543 |
| w9 | 43 | 0.070954 | 41.081 |
| w10 | 6 | -0.034503 | -3.365 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | -0.365986 | -39.506 |
| w13 | 11 | -0.046364 | -5.96 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 42 | 0.007823 | 0.904 |
| w20 | 5 | 0.146486 | 16.59 |
| w21 | 27 | 0.082916 | 14.636 |
| w22 | 0 | 0.006236 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.109335 | 3.616 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.23313 | -12.158 |
| w31 | 7 | 0.110947 | 21.404 |
| w32 | 21 | -0.14058 | -9.38 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.162059 | -1.174 |
| w19 | 52 | 0.134796 | 31.65 |
| w20 | 2 | 0.159787 | 4.193 |
| w21 | 54 | -0.027297 | 10.203 |
| w22 | 12 | -0.333345 | -23.357 |
| w23 | 18 | 0.002968 | -1.227 |
| w24 | 15 | 0.072733 | -5.897 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.037113 | 7.784 |
| w27 | 13 | 0.008139 | -21.071 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.095944 | -9.739 |
| w30 | 20 | 0.008212 | 5.858 |
| w31 | 22 | -0.097814 | -8.027 |
| w32 | 49 | 0.192779 | 53.039 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 37 | -0.03597 | 1.202 |
| w13 | 4 | -0.091368 | -6.797 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.068864 | -4.455 |
| w19 | 20 | 0.124414 | 12.51 |
| w20 | 0 | None | 0.0 |
| w21 | 30 | -0.011236 | -5.704 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.09514 | -9.873 |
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
| w24 | 9 | 0.040913 | -2.846 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 24 | -0.011858 | 0.085 |
| w31 | 29 | -0.020752 | 2.766 |
| w32 | 36 | 0.061745 | -9.668 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 25 | 0.043458 | -21.634 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.06571 | 8.662 |
| w27 | 26 | 0.030835 | -9.417 |
| w28 | 0 | None | 0.0 |
| w29 | 47 | -0.14879 | -28.458 |
| w30 | 11 | 0.078586 | 22.863 |
| w31 | 6 | -0.173597 | -6.512 |
| w32 | 42 | -0.069734 | -25.637 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | -0.016224 | -1.963 |
| w22 | 4 | 0.017446 | -0.824 |
| w23 | 32 | -0.084446 | -14.665 |
| w24 | 23 | 0.052094 | -7.634 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.107148 | -9.049 |
| w30 | 18 | -0.061707 | -0.975 |
| w31 | 48 | -0.076202 | -8.615 |
| w32 | 55 | 0.020594 | 5.726 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 24 | 0.049999 | -13.711 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.099108 | 13.527 |
| w27 | 26 | 0.014244 | -9.225 |
| w28 | 2 | -0.121696 | -2.46 |
| w29 | 27 | -0.106585 | -24.453 |
| w30 | 47 | 0.018158 | 2.457 |
| w31 | 45 | -0.122821 | -2.912 |
| w32 | 60 | 0.110768 | 16.618 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | -0.076514 | -9.136 |
| w14 | 5 | 0.001308 | -0.98 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 48 | 0.040893 | 26.079 |
| w21 | 0 | -0.130031 | 0.0 |
| w22 | 0 | -0.285596 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.046468 | -6.643 |
| w26 | 6 | 0.042221 | -4.233 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.075467 | -8.158 |
| w30 | 20 | -0.025812 | 1.848 |
| w31 | 5 | 0.252994 | 26.958 |
| w32 | 46 | 0.051264 | 5.027 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 22 | -0.050277 | -12.051 |
| w22 | 23 | 0.038645 | 4.909 |
| w23 | 54 | 0.08058 | 28.331 |
| w24 | 28 | 0.070239 | -14.385 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.072216 | 9.527 |
| w27 | 26 | 0.077104 | -8.392 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.108676 | -10.04 |
| w30 | 32 | -0.002008 | 4.546 |
| w31 | 44 | -0.045235 | -5.896 |
| w32 | 18 | -0.011545 | -0.038 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 9 | 0.070991 | 3.349 |
| w27 | 20 | -0.003128 | -6.491 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.116674 | -2.798 |
| w30 | 0 | None | 0.0 |
| w31 | 44 | -0.071777 | -8.841 |
| w32 | 2 | -0.059003 | -2.21 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.065381 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 50 | -0.0273 | 14.012 |
| w9 | 45 | 0.07532 | 30.781 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 47 | 0.07839 | 14.419 |
| w13 | 12 | -0.075626 | -14.087 |
| w14 | 8 | 0.049284 | 3.11 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.001124 | -1.395 |
| w19 | 50 | 0.084046 | 23.32 |
| w20 | 8 | 0.064636 | 19.067 |
| w21 | 34 | -0.094553 | -23.807 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.208562 | -13.883 |
| w25 | 10 | 0.001596 | -2.001 |
| w26 | 12 | 0.26833 | 24.887 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.124862 | -11.234 |
| w30 | 0 | None | 0.0 |
| w31 | 39 | -0.187939 | -14.393 |
| w32 | 47 | 0.041106 | 18.816 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | 0.054043 | 6.824 |
| w20 | 33 | 0.08214 | 5.694 |
| w21 | 19 | -0.051012 | -14.407 |
| w22 | 3 | -0.025794 | -2.162 |
| w23 | 47 | 0.019695 | 11.898 |
| w24 | 24 | 0.049763 | -13.035 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.083173 | 19.75 |
| w27 | 11 | 0.036804 | -0.808 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.158931 | -13.386 |
| w30 | 1 | 0.500668 | 15.07 |
| w31 | 40 | 0.076556 | 3.928 |
| w32 | 42 | -0.117788 | -27.892 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3484 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 5 | -0.611 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3479 | 0.020 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3456 | 0.019 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 28 | -0.022 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 5 | -0.611 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3451 | 0.020 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 28 | -0.022 % |
