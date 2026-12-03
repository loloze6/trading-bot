# Backtest of 103-01_scaled-sharp-drop-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r01_run/plans/103-01_scaled-sharp-drop-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.09698 | 2.322 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.181941 | 7.3 |
| w16 | 10 | -0.013049 | 2.803 |
| w17 | 6 | 0.052704 | 2.855 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.002143 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.038904 | 8.858 |
| w25 | 8 | -0.16 | -10.628 |
| w26 | 1 | -0.05354 | -0.398 |
| w27 | 19 | -0.068597 | 3.275 |
| w28 | 5 | 0.213903 | 9.762 |
| w29 | 3 | 0.003351 | 0.386 |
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
| w13 | 9 | 0.037451 | 2.492 |
| w14 | 4 | 0.006172 | 0.782 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.09372 | 14.503 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.015219 | -7.725 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.080087 | 4.93 |
| w29 | 10 | -0.086463 | -2.825 |
| w30 | 8 | 0.039364 | 0.854 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.078458 | 3.996 |
| w14 | 12 | 0.13151 | 8.257 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 25 | 0.247936 | 38.045 |
| w18 | 0 | 0.008212 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | -0.111698 | -13.022 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.306931 | 24.821 |
| w26 | 5 | 0.218404 | 12.736 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.047446 | 3.949 |
| w30 | 3 | 0.060042 | 3.815 |
| w31 | 21 | 0.084217 | 8.917 |
| w32 | 3 | 0.110259 | 11.934 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.093037 | -11.463 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.072641 | 3.021 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.105003 | -10.398 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | 0.036787 | 2.879 |
| w22 | 8 | 0.064397 | 5.032 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | -0.11108 | -18.253 |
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
| w25 | 6 | 0.071274 | 2.576 |
| w26 | 4 | -0.004182 | -1.148 |
| w27 | 0 | None | 0.0 |
| w28 | 21 | 0.07866 | 6.104 |
| w29 | 11 | -0.084933 | -7.885 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 15 | 0.022944 | 2.14 |
| w14 | 10 | 0.110576 | 12.382 |
| w15 | 21 | 0.097349 | 12.027 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.162892 | 11.23 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | 0.076727 | 4.95 |
| w26 | 10 | -0.005918 | 0.536 |
| w27 | 17 | -0.029248 | -0.755 |
| w28 | 8 | 0.017667 | -1.028 |
| w29 | 12 | 0.068828 | 5.986 |
| w30 | 0 | None | 0.0 |
| w31 | 19 | -0.052645 | -9.575 |
| w32 | 6 | 0.187303 | 13.629 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 21 | 0.201185 | 18.726 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.080447 | 3.424 |
| w13 | 1 | None | -0.006 |
| w14 | 5 | -0.135758 | -2.812 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.183529 | 18.364 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.033403 | -2.184 |
| w27 | 13 | -0.060256 | -1.514 |
| w28 | 10 | 0.189367 | 16.45 |
| w29 | 2 | -0.031429 | -0.847 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.139448 | 4.976 |
| w26 | 15 | -0.040771 | -2.032 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.143996 | 9.713 |
| w29 | 7 | 0.024648 | 2.187 |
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
| w25 | 7 | -0.167775 | -12.056 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.155344 | 0.894 |
| w28 | 9 | -0.069818 | -8.919 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 27 | -0.051541 | 2.067 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.15364 | 9.872 |
| w11 | 4 | 0.024428 | 1.09 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.088746 | 20.944 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.143204 | 9.123 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.195288 | -19.855 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.003957 | -1.956 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.061346 | 2.722 |
| w29 | 9 | 0.064908 | 5.04 |
| w30 | 2 | -0.003026 | -0.146 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25808 coin-days, 809 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 409 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.5 % | 180 | 35.5 | 48.0 | 0 | - |
| choppy | 24.4 % | 252 | 21.0 | 25.0 | 809 | 0.331 % |
| falling | 42.1 % | 189 | 48.0 | 57.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 385 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.9 % | 195 | 64.0 | 60.7 | 0 | - |
| agitated | 35.4 % | 171 | 42.0 | 53.5 | 809 | 0.331 % |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 0 | - |

**Regime**: false changes 86 of 713 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.2 % | 103 | 19.0 | 28.0 | 0 | - |
| rising agitated | 16.6 % | 107 | 28.0 | 40.0 | 0 | - |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 8.3 % | 103 | 20.0 | 20.7 | 809 | 0.331 % |
| falling calm | 23.0 % | 145 | 28.0 | 41.0 | 0 | - |
| falling agitated | 10.5 % | 96 | 23.5 | 28.4 | 0 | - |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 0 | - |
