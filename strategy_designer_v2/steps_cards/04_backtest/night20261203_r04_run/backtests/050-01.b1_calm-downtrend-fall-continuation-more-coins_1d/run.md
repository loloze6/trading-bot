# Backtest of 050-01.b1_calm-downtrend-fall-continuation-more-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/050-01.b1_calm-downtrend-fall-continuation-more-coins_1d.md`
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
| w8 | 32 | 0.024884 | 6.229 |
| w9 | 36 | 0.099849 | 73.137 |
| w10 | 4 | -0.069217 | -3.753 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | -0.333851 | -37.326 |
| w13 | 9 | -0.056356 | -8.732 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 36 | -0.029897 | 6.34 |
| w20 | 7 | 0.140984 | 25.049 |
| w21 | 25 | -0.022252 | 0.256 |
| w22 | 2 | 0.015418 | -0.563 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.074793 | -10.671 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.235579 | -9.549 |
| w31 | 4 | 0.056225 | 14.588 |
| w32 | 13 | -0.111112 | -7.608 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.190932 | -4.712 |
| w19 | 59 | -0.03229 | 7.33 |
| w20 | 4 | 0.006902 | -1.733 |
| w21 | 51 | -0.049495 | 10.074 |
| w22 | 3 | -0.180731 | -6.564 |
| w23 | 11 | 0.006028 | -0.355 |
| w24 | 16 | 0.074358 | -4.578 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.001565 | 2.297 |
| w27 | 16 | -0.052316 | -22.576 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.049826 | -5.026 |
| w30 | 17 | -0.025526 | 5.463 |
| w31 | 17 | 0.021907 | 3.251 |
| w32 | 36 | 0.18255 | 55.934 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 30 | -0.014686 | -2.199 |
| w13 | 0 | -0.081401 | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.029569 | -3.525 |
| w19 | 15 | 0.030124 | 6.686 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | -0.01082 | -2.182 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.143734 | -4.076 |
| w24 | 10 | -0.077801 | -8.849 |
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
| w24 | 12 | -0.076223 | -16.057 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.071267 | -2.974 |
| w31 | 33 | 0.009221 | 4.647 |
| w32 | 24 | 0.135053 | 6.533 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 26 | 0.011692 | -12.57 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.02532 | 0.589 |
| w27 | 28 | -0.112548 | -25.059 |
| w28 | 0 | None | 0.0 |
| w29 | 45 | -0.024533 | -8.129 |
| w30 | 11 | 0.036791 | 11.707 |
| w31 | 5 | -0.201366 | -2.93 |
| w32 | 40 | -0.047376 | -18.187 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.004631 | -6.306 |
| w22 | 5 | -0.080559 | -1.909 |
| w23 | 25 | -0.062802 | -11.502 |
| w24 | 16 | 0.056161 | -1.503 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.046081 | -4.437 |
| w30 | 19 | -0.069099 | -1.899 |
| w31 | 42 | -0.016408 | -2.642 |
| w32 | 51 | 0.054449 | -5.254 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.038505 | -13.978 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.060776 | 5.584 |
| w27 | 24 | -0.053716 | -14.89 |
| w28 | 4 | -0.140839 | -4.854 |
| w29 | 28 | -0.109116 | -18.331 |
| w30 | 46 | 0.032266 | 27.529 |
| w31 | 39 | -0.028633 | -4.113 |
| w32 | 58 | 0.073479 | 21.945 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | -0.134763 | -6.586 |
| w14 | 7 | -0.008725 | -4.391 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 38 | 0.067751 | 25.282 |
| w21 | 0 | -0.087058 | 0.0 |
| w22 | 0 | -0.02357 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.079832 | -6.933 |
| w26 | 5 | -0.047816 | -6.188 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.120502 | -10.521 |
| w30 | 17 | -0.035876 | 5.216 |
| w31 | 5 | 0.338095 | 49.095 |
| w32 | 40 | 0.097237 | -2.621 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 25 | -0.159478 | -18.878 |
| w22 | 16 | -0.051898 | -3.864 |
| w23 | 47 | 0.003467 | 30.981 |
| w24 | 25 | 0.0508 | -14.76 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.004242 | 0.51 |
| w27 | 28 | -0.015047 | -22.711 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.116085 | -9.246 |
| w30 | 28 | -0.023407 | 5.659 |
| w31 | 43 | -0.042129 | -4.566 |
| w32 | 19 | -0.042025 | -8.537 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 6 | 0.005935 | -3.622 |
| w27 | 19 | -0.142836 | -29.711 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.152108 | -5.373 |
| w30 | 0 | None | 0.0 |
| w31 | 32 | 0.118133 | 20.135 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.116342 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 42 | 0.003555 | 19.875 |
| w9 | 42 | 0.11637 | 54.858 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 35 | 0.035798 | 8.151 |
| w13 | 5 | -0.044898 | -4.46 |
| w14 | 11 | -0.003038 | -3.905 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.045602 | -2.193 |
| w19 | 46 | -0.019935 | 13.715 |
| w20 | 7 | 0.051929 | 11.447 |
| w21 | 23 | 0.015867 | -6.81 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.096188 | -5.439 |
| w25 | 10 | -0.05695 | -6.698 |
| w26 | 11 | 0.133647 | 7.687 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.084434 | -4.996 |
| w30 | 0 | None | 0.0 |
| w31 | 31 | 0.008383 | 6.416 |
| w32 | 46 | 0.137599 | 20.504 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | 0.112408 | 13.707 |
| w20 | 39 | 0.039444 | 4.25 |
| w21 | 22 | -0.069147 | -9.449 |
| w22 | 5 | -0.057114 | -2.825 |
| w23 | 50 | 0.04667 | 23.997 |
| w24 | 23 | 0.003573 | -15.514 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.029376 | 4.726 |
| w27 | 9 | 0.018351 | -0.45 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.127451 | -9.699 |
| w30 | 1 | 0.500668 | 13.678 |
| w31 | 34 | 0.117029 | 7.615 |
| w32 | 33 | 0.006941 | 0.07 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3452 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 8 | -0.611 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3444 | 0.042 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3425 | 0.037 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 27 | 0.382 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 8 | -0.611 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3417 | 0.039 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 27 | 0.382 % |
