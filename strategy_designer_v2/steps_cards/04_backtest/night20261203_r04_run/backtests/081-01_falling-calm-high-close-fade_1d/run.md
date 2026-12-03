# Backtest of 081-01_falling-calm-high-close-fade_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/081-01_falling-calm-high-close-fade_1d.md`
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
| w8 | 46 | 0.007766 | 0.921 |
| w9 | 48 | -0.003322 | 13.395 |
| w10 | 14 | -0.252721 | -38.558 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.014706 | -1.592 |
| w13 | 15 | -0.017914 | -9.489 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 49 | -0.071773 | -11.916 |
| w20 | 2 | 0.124518 | 7.402 |
| w21 | 24 | -0.033839 | -3.159 |
| w22 | 9 | -0.150529 | -22.648 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.079325 | 0.223 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.07522 | -3.624 |
| w31 | 5 | 0.10267 | 8.812 |
| w32 | 22 | -0.073345 | -12.863 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.01778 | -0.193 |
| w19 | 41 | -0.070328 | -7.714 |
| w20 | 3 | 0.167051 | 9.365 |
| w21 | 51 | -0.038044 | 0.622 |
| w22 | 19 | -0.132499 | -22.974 |
| w23 | 14 | -0.004113 | -0.153 |
| w24 | 19 | 0.005564 | -23.26 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.02255 | 2.827 |
| w27 | 10 | -0.050321 | -17.977 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.209375 | -22.722 |
| w30 | 15 | 0.031942 | 7.435 |
| w31 | 15 | 0.08466 | 8.732 |
| w32 | 38 | -0.233868 | -29.208 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 29 | -0.017089 | 0.951 |
| w13 | 10 | -0.067478 | -12.895 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.07492 | -6.947 |
| w19 | 21 | -0.097704 | -15.514 |
| w20 | 0 | None | 0.0 |
| w21 | 37 | -0.0129 | -6.785 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.269591 | -15.207 |
| w24 | 19 | -0.019188 | -11.894 |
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
| w24 | 12 | 0.052742 | -2.815 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.084827 | 12.212 |
| w31 | 21 | 0.019174 | 3.523 |
| w32 | 29 | 0.034571 | -5.371 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 29 | 0.011999 | -26.931 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.025707 | -2.659 |
| w27 | 35 | -0.046644 | -24.61 |
| w28 | 0 | None | 0.0 |
| w29 | 43 | 0.048727 | 0.106 |
| w30 | 22 | 0.010779 | 0.935 |
| w31 | 4 | 0.069569 | 3.718 |
| w32 | 26 | 0.112419 | 12.834 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | -0.06448 | -16.377 |
| w22 | 4 | -0.090971 | -5.354 |
| w23 | 39 | -0.067681 | -9.053 |
| w24 | 27 | -0.026525 | -23.168 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.175902 | -19.576 |
| w30 | 11 | 0.021525 | 3.657 |
| w31 | 49 | -0.05223 | -10.054 |
| w32 | 55 | -0.063937 | -10.764 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 26 | 0.011387 | -20.93 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.003004 | -0.872 |
| w27 | 32 | -0.047028 | -20.057 |
| w28 | 1 | 0.070087 | 1.622 |
| w29 | 25 | -0.018151 | -7.292 |
| w30 | 38 | -0.103695 | -10.658 |
| w31 | 35 | 0.01805 | 3.043 |
| w32 | 43 | -0.071486 | -22.762 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | 0.031092 | 1.145 |
| w14 | 16 | 0.016398 | -3.11 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 52 | -0.091818 | -16.573 |
| w21 | 0 | 0.037424 | 0.0 |
| w22 | 0 | -0.002435 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.121387 | -16.815 |
| w26 | 9 | -0.194845 | -23.618 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.108665 | -11.825 |
| w30 | 10 | -0.006392 | 0.703 |
| w31 | 3 | 0.053485 | 2.181 |
| w32 | 33 | -0.281694 | -44.009 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 28 | -0.09411 | -16.071 |
| w22 | 26 | 0.093616 | 4.913 |
| w23 | 47 | -0.011629 | 1.154 |
| w24 | 33 | 0.018239 | -28.948 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.042175 | 2.645 |
| w27 | 32 | 0.043316 | -21.811 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.104016 | -13.279 |
| w30 | 21 | 0.081822 | 13.726 |
| w31 | 36 | -0.103013 | -17.42 |
| w32 | 14 | -0.209665 | -24.623 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | 0.139031 | 2.51 |
| w27 | 14 | -0.054942 | -12.863 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.090732 | -8.412 |
| w30 | 0 | None | 0.0 |
| w31 | 34 | -0.003563 | -3.403 |
| w32 | 5 | -0.030832 | -4.925 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.057832 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.080036 | -3.303 |
| w8 | 40 | 0.076877 | 20.725 |
| w9 | 39 | 0.003674 | 8.749 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 38 | 0.075434 | 16.309 |
| w13 | 16 | -0.00684 | -6.127 |
| w14 | 15 | 0.089427 | 6.235 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.073477 | -6.0 |
| w19 | 61 | 0.005045 | 3.699 |
| w20 | 9 | 0.120395 | 11.974 |
| w21 | 31 | 0.032181 | -2.971 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 31 | -0.02546 | -13.992 |
| w25 | 13 | 0.021208 | 0.078 |
| w26 | 10 | 0.080809 | 7.723 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.08915 | -12.3 |
| w30 | 0 | None | 0.0 |
| w31 | 44 | 0.003379 | 7.086 |
| w32 | 46 | -0.010293 | -6.339 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 8 | 0.001857 | 1.037 |
| w20 | 31 | 0.0528 | 5.756 |
| w21 | 26 | -0.036142 | -7.98 |
| w22 | 8 | -0.147845 | -13.619 |
| w23 | 45 | -0.038744 | -3.035 |
| w24 | 32 | -0.056254 | -31.081 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.041791 | 5.856 |
| w27 | 12 | -0.004436 | -4.875 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.110788 | -12.169 |
| w30 | 0 | None | 0.0 |
| w31 | 38 | 0.017861 | -8.951 |
| w32 | 33 | 0.057857 | 4.788 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 2718 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 0 | - |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 2718 | -0.218 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 2718 | -0.218 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 0 | - |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 2718 | -0.218 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |
