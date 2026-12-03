# Backtest of 096-03_close-near-holders-cost_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/096-03_close-near-holders-cost_1d.md`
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
| w8 | 11 | 0.005449 | 6.149 |
| w9 | 13 | 0.036184 | 58.622 |
| w10 | 2 | -0.156422 | -42.225 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.272325 | -31.553 |
| w13 | 9 | -0.04632 | -23.097 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 22 | 0.074087 | 22.972 |
| w20 | 2 | 0.139227 | 10.604 |
| w21 | 15 | 0.076209 | 20.631 |
| w22 | 6 | -0.148253 | -30.789 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.049785 | -14.069 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.146947 | -16.742 |
| w31 | 4 | 0.152925 | 36.918 |
| w32 | 11 | -0.089718 | -20.621 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.107808 | -12.228 |
| w19 | 18 | 0.128127 | 31.78 |
| w20 | 1 | 0.126534 | 8.824 |
| w21 | 18 | 0.127764 | 42.472 |
| w22 | 14 | -0.161721 | -36.629 |
| w23 | 5 | -0.1221 | -8.807 |
| w24 | 7 | 0.008893 | -32.601 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.076562 | 7.711 |
| w27 | 12 | 0.007763 | -36.196 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.127494 | -17.478 |
| w30 | 3 | 0.108154 | 14.435 |
| w31 | 3 | 0.035203 | 7.012 |
| w32 | 19 | -0.11383 | -1.088 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | -0.021372 | 10.361 |
| w13 | 5 | -0.132243 | -20.932 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.138394 | -8.67 |
| w19 | 1 | -0.054658 | -2.473 |
| w20 | 0 | None | 0.0 |
| w21 | 15 | 0.028506 | 2.62 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.300219 | -25.571 |
| w24 | 12 | -0.040341 | -16.33 |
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
| w24 | 10 | 0.013787 | -6.67 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.073559 | 19.799 |
| w31 | 3 | 0.068955 | 13.065 |
| w32 | 12 | -0.008204 | -19.671 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | 0.057032 | -22.459 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.047633 | 7.371 |
| w27 | 10 | -0.020985 | -15.991 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.073507 | 18.83 |
| w30 | 11 | 0.040561 | 22.769 |
| w31 | 1 | -0.011813 | 0.208 |
| w32 | 16 | 0.140005 | 26.251 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | -0.11192 | -46.643 |
| w22 | 1 | -0.064268 | -3.602 |
| w23 | 10 | -0.136205 | -6.14 |
| w24 | 8 | -0.031249 | -17.376 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.143437 | -27.541 |
| w30 | 1 | 0.05103 | 5.818 |
| w31 | 8 | -0.03689 | -1.196 |
| w32 | 20 | -0.009565 | 14.846 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 10 | 0.016627 | -17.56 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.061203 | 14.222 |
| w27 | 16 | -0.0184 | -23.025 |
| w28 | 2 | -0.115091 | -1.403 |
| w29 | 13 | 0.018911 | 6.691 |
| w30 | 5 | -0.042998 | 8.99 |
| w31 | 7 | -0.002673 | 5.663 |
| w32 | 17 | 0.172325 | 29.034 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | -0.055939 | -21.752 |
| w14 | 11 | -0.046278 | -18.023 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.099387 | 13.655 |
| w21 | 0 | -0.201457 | 0.0 |
| w22 | 0 | -0.153669 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.097515 | -20.904 |
| w26 | 8 | -0.178036 | -17.616 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.028309 | -14.385 |
| w30 | 6 | 0.054503 | 9.327 |
| w31 | 2 | 0.315043 | 23.669 |
| w32 | 12 | -0.141523 | -27.767 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | -0.178194 | -30.85 |
| w22 | 8 | 0.112877 | 6.407 |
| w23 | 2 | 0.252236 | 12.213 |
| w24 | 12 | 0.058192 | -34.212 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.030727 | 3.083 |
| w27 | 10 | 0.090979 | -16.682 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.222438 | -29.686 |
| w30 | 5 | 0.105695 | 14.344 |
| w31 | 4 | -0.150286 | -7.094 |
| w32 | 9 | -0.072494 | -4.112 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 4 | 0.068956 | 4.698 |
| w27 | 15 | 0.039617 | -11.008 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.073073 | -11.78 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.010857 | 3.72 |
| w32 | 2 | -0.123847 | -28.204 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.015891 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.080036 | -9.161 |
| w8 | 3 | -0.011743 | 13.189 |
| w9 | 5 | -0.013957 | 17.352 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.138307 | 43.037 |
| w13 | 7 | -0.099667 | -30.098 |
| w14 | 8 | -0.108364 | -26.108 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.036511 | -3.269 |
| w19 | 9 | 0.20666 | 17.168 |
| w20 | 2 | 0.070161 | 6.746 |
| w21 | 15 | -0.009201 | -20.87 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.087644 | -15.959 |
| w25 | 6 | 0.013741 | -1.488 |
| w26 | 7 | 0.061469 | 7.447 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.054884 | -15.04 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.006828 | 10.768 |
| w32 | 17 | -0.155644 | -15.868 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | -0.04839 | -1.853 |
| w20 | 2 | 0.116658 | 8.183 |
| w21 | 17 | -0.023792 | -8.05 |
| w22 | 10 | -0.160205 | -22.241 |
| w23 | 11 | 0.077844 | 23.051 |
| w24 | 7 | -0.057065 | -21.726 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.072039 | 11.349 |
| w27 | 3 | 0.018201 | 0.098 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.091099 | -12.955 |
| w30 | 1 | 0.500668 | 8.567 |
| w31 | 9 | 0.005547 | -1.539 |
| w32 | 12 | -0.146175 | -18.347 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 5916 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 128 | -0.533 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 5788 | -0.065 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 5878 | -0.074 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 38 | -0.193 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 124 | -0.522 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 5754 | -0.064 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 38 | -0.193 % |
