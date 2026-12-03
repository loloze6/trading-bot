# Backtest of 050-01.b1.b1_large-calm-downtrend-falls-continue_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/050-01.b1.b1_large-calm-downtrend-falls-continue_1d.md`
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
| w8 | 17 | 0.027438 | 7.606 |
| w9 | 11 | 0.113719 | 71.93 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.564068 | -40.81 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | -0.135928 | -12.19 |
| w20 | 3 | 0.125063 | 29.632 |
| w21 | 3 | 0.066872 | 17.674 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.008771 | -9.135 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.208255 | -10.16 |
| w31 | 4 | 0.053895 | 17.211 |
| w32 | 4 | -0.120907 | -38.655 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.256364 | -6.463 |
| w19 | 26 | -0.050405 | 2.817 |
| w20 | 4 | 0.022189 | -1.485 |
| w21 | 12 | -0.060729 | 1.197 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.082733 | 3.863 |
| w24 | 5 | 0.048085 | 0.724 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.001655 | -0.849 |
| w27 | 4 | 0.01258 | -2.249 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.022742 | 0.732 |
| w30 | 9 | 0.039564 | 9.622 |
| w31 | 3 | -0.001925 | 2.091 |
| w32 | 14 | 0.158189 | 61.011 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 8 | -0.012569 | 3.157 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.094618 | 5.735 |
| w19 | 4 | 0.09199 | 6.819 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.06244 | 8.817 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.163024 | -7.577 |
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
| w24 | 4 | -0.084868 | -9.346 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.036317 | -4.208 |
| w31 | 11 | 0.056963 | 20.288 |
| w32 | 6 | 0.13833 | 21.594 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.007149 | -7.022 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.022775 | 0.401 |
| w27 | 11 | -0.067567 | -22.629 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.071099 | -4.582 |
| w30 | 2 | 0.001341 | 0.88 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.10583 | -32.829 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | -0.056762 | 4.711 |
| w24 | 2 | 0.048927 | 2.619 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.025538 | -2.051 |
| w30 | 2 | -0.023139 | 0.508 |
| w31 | 9 | 0.015611 | 6.29 |
| w32 | 16 | 0.080734 | 35.613 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.027981 | -14.87 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.056099 | 5.026 |
| w27 | 13 | -0.093673 | -11.726 |
| w28 | 4 | -0.140839 | -9.336 |
| w29 | 9 | -0.137955 | -16.808 |
| w30 | 11 | 0.03664 | 30.091 |
| w31 | 6 | -0.027988 | -0.508 |
| w32 | 26 | 0.033045 | 7.625 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.012772 | -1.931 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | 0.04271 | 15.009 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.027221 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.055778 | -10.349 |
| w26 | 4 | -0.093989 | -17.404 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.171768 | -8.425 |
| w30 | 5 | -0.021993 | -3.503 |
| w31 | 2 | 0.294129 | 37.879 |
| w32 | 14 | 0.054248 | 0.834 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.148646 | -30.769 |
| w22 | 3 | 0.019762 | -2.821 |
| w23 | 12 | 0.042295 | 16.649 |
| w24 | 3 | -0.007567 | 2.6 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.007563 | -1.08 |
| w27 | 12 | -0.016831 | -22.206 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.221261 | -7.27 |
| w30 | 12 | -0.048931 | -6.057 |
| w31 | 12 | 0.005132 | -16.63 |
| w32 | 9 | -0.034841 | -13.42 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | -0.008173 | -3.893 |
| w27 | 10 | -0.218739 | -40.391 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.073236 | 7.178 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.060359 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 14 | 0.021141 | 19.055 |
| w9 | 18 | 0.141439 | 56.484 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 9 | 0.005668 | -1.768 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | -0.077319 | -1.484 |
| w20 | 1 | 0.015824 | 5.822 |
| w21 | 2 | -0.042863 | -1.833 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.099794 | -2.459 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.19537 | -4.269 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.038599 | 3.61 |
| w32 | 18 | 0.115455 | 15.667 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.075489 | 10.381 |
| w20 | 11 | -0.037804 | 30.065 |
| w21 | 2 | -0.070794 | -3.175 |
| w22 | 0 | None | 0.0 |
| w23 | 16 | 0.105445 | 28.999 |
| w24 | 8 | -0.028059 | -24.555 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.013517 | -1.524 |
| w27 | 7 | -0.00956 | -1.613 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.237865 | -5.872 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | 0.064428 | 14.235 |
| w32 | 10 | 0.021346 | 4.959 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 1566 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 11 | -2.572 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 1555 | 0.137 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 1535 | 0.113 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 31 | 0.334 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 11 | -2.572 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 1524 | 0.133 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 31 | 0.334 % |
